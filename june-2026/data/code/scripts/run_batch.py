"""Batch-run an OMR engine over the 1,152-pair synthetic scale corpus,
score each output against ground truth, write per-pair results to JSONL.

Resumable: skips entries already present in results.jsonl by id.
Parallel: uses ProcessPoolExecutor; --workers default 4.

Output layout:
  ~/omr-eval/data/scale_runs/<engine>/results.jsonl       (per-pair scores + timing)
  ~/omr-eval/data/scale_runs/<engine>/<id>/               (raw engine output)

Usage:
  python scripts/run_batch.py --engine audiveris --limit 12
  python scripts/run_batch.py --engine legato --workers 4
  python scripts/run_batch.py --engine audiveris    # full 1152
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

# Allow `from runners import …` and `from scripts import …`
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from score_musicxml import score  # noqa: E402

SCALE_PAIRS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "scale-pairs"
DEFAULT_CORPUS = SCALE_PAIRS_ROOT / "v1-1oct-register"

# Re-bound from --corpus at runtime. Workers inherit these at fork time.
CORPUS_ROOT: Path = DEFAULT_CORPUS
MANIFEST: Path = DEFAULT_CORPUS / "manifest.jsonl"
CORPUS_TAG: str = DEFAULT_CORPUS.name
RUNS_ROOT = ROOT / "data" / "scale_runs"


def load_manifest() -> list[dict]:
    with open(MANIFEST) as f:
        return [json.loads(line) for line in f if line.strip()]


def load_results(results_path: Path, skip_errors: bool = True) -> dict[str, dict]:
    """Load existing results keyed by id (for resumability).

    By default, rows with an `error` key are NOT treated as 'done' — they get
    retried on resume. This matters for engines that hit transient failures
    (network drops, timeouts on API runners). Pass skip_errors=False to count
    errored rows as terminal.
    """
    if not results_path.exists():
        return {}
    out = {}
    with open(results_path) as f:
        for line in f:
            if line.strip():
                row = json.loads(line)
                if skip_errors and "error" in row:
                    continue
                out[row["id"]] = row
    return out


def get_runner(name: str):
    """Lazy-import to avoid importing engine deps in the parent process."""
    if name == "audiveris":
        from runners.audiveris import AudiverisRunner
        return AudiverisRunner()
    if name == "legato":
        from runners.legato import LegatoRunner
        return LegatoRunner()
    if name == "oemer":
        from runners.oemer_runner import OemerRunner
        return OemerRunner()
    if name == "homr":
        from runners.homr_runner import HomrRunner
        return HomrRunner()
    if name == "claude":
        from runners.claude_opus import ClaudeOpusRunner
        return ClaudeOpusRunner()
    raise ValueError(f"unknown engine: {name}")


def find_output_xml(engine: str, output_dir: Path) -> str | None:
    """Locate the engine's primary MusicXML output among whatever it dropped."""
    if engine == "audiveris":
        # AudiverisRunner unzips .mxl into a subdir with .xml files
        candidates = list(output_dir.glob("**/*.xml"))
        candidates = [c for c in candidates if "META-INF" not in str(c)]
        return str(candidates[0]) if candidates else None
    if engine == "legato":
        candidates = list(output_dir.glob("legato_page*.musicxml"))
        return str(candidates[0]) if candidates else None
    if engine == "claude":
        candidates = list(output_dir.glob("claude_output.musicxml"))
        return str(candidates[0]) if candidates else None
    candidates = list(output_dir.glob("**/*.musicxml"))
    return str(candidates[0]) if candidates else None


def run_one(args: tuple[str, dict, str, str]) -> dict:
    """Worker: run engine on one pair, score against GT, return result row.

    Args is (engine_name, entry, corpus_root_str, corpus_tag) — corpus paths
    passed explicitly because workers spawn (not fork) on macOS Python 3.14
    and do not inherit module-level globals modified after import.
    """
    engine_name, entry, corpus_root_str, corpus_tag = args
    corpus_root = Path(corpus_root_str)
    pair_id = entry["id"]
    png_path = str(corpus_root / entry["png_path"])
    gt_path = str(corpus_root / entry["musicxml_path"])

    output_dir = RUNS_ROOT / corpus_tag / engine_name / pair_id
    # Wipe-and-recreate so retries are clean
    if output_dir.exists():
        shutil.rmtree(output_dir, ignore_errors=True)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Corpus-agnostic: copy all scalar manifest fields into the row so the
    # aggregator can pivot on whatever axes the corpus defines.
    row: dict = {"id": pair_id, "engine": engine_name}
    for k, v in entry.items():
        if k in ("musicxml_path", "png_path"):
            continue
        if isinstance(v, (str, int, float, bool)) or v is None:
            row[k] = v

    runner = get_runner(engine_name)
    t0 = time.perf_counter()
    try:
        xml_files = runner.run(png_path, str(output_dir))
        runtime_ms = (time.perf_counter() - t0) * 1000
        row["runtime_ms"] = round(runtime_ms, 1)
        if not xml_files:
            xml_files = []
        engine_output = find_output_xml(engine_name, output_dir)
    except Exception as e:
        row["runtime_ms"] = round((time.perf_counter() - t0) * 1000, 1)
        row["error"] = f"runner: {e}"
        row["traceback"] = traceback.format_exc()
        row["accuracy"] = 0.0
        row["ser"] = 1.0
        return row

    if engine_output is None:
        row["error"] = "no engine output produced"
        row["accuracy"] = 0.0
        row["ser"] = 1.0
        row["engine_notes"] = 0
        return row

    s = score(engine_output, gt_path)
    # Strip path fields from score's output (we keep id; paths are derivable)
    for k in ("engine_path", "gt_path"):
        s.pop(k, None)
    row.update(s)
    return row


def aggregate(rows: list[dict]) -> dict:
    """Compute per-axis means."""
    if not rows:
        return {}
    valid = [r for r in rows if "accuracy" in r and "error" not in r]
    err = [r for r in rows if "error" in r]

    def mean(rs, key):
        vals = [r[key] for r in rs if key in r and isinstance(r[key], (int, float))]
        return round(sum(vals) / len(vals), 4) if vals else None

    def by(key):
        groups: dict = {}
        for r in valid:
            groups.setdefault(r[key], []).append(r)
        return {
            k: {
                "n": len(rs),
                "accuracy": mean(rs, "accuracy"),
                "pitch_acc": mean(rs, "pitch_acc"),
                "rhythm_acc": mean(rs, "rhythm_acc"),
                "runtime_ms": mean(rs, "runtime_ms"),
            }
            for k, rs in sorted(groups.items(), key=lambda kv: str(kv[0]))
        }

    # Pivot axes: every manifest field that isn't id/engine/path/metric is an axis
    axis_blacklist = {
        "id", "engine", "musicxml_path", "png_path",
        "accuracy", "pitch_acc", "rhythm_acc", "ser", "subs", "ins", "dels",
        "engine_notes", "gt_notes", "len_ratio", "runtime_ms",
        "error", "traceback",
    }
    candidate_axes = set()
    for r in valid:
        for k in r:
            if k not in axis_blacklist:
                candidate_axes.add(k)

    result = {
        "n_total": len(rows),
        "n_valid": len(valid),
        "n_errors": len(err),
        "overall_accuracy": mean(valid, "accuracy"),
        "overall_pitch_acc": mean(valid, "pitch_acc"),
        "overall_rhythm_acc": mean(valid, "rhythm_acc"),
        "overall_runtime_ms": mean(valid, "runtime_ms"),
    }
    for axis in sorted(candidate_axes):
        result[f"by_{axis}"] = by(axis)
    return result


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--engine", required=True, choices=["audiveris", "legato", "oemer", "homr", "claude"])
    ap.add_argument("--corpus", type=Path, default=DEFAULT_CORPUS,
                    help="corpus dir containing manifest.jsonl (default v1-1oct-register)")
    ap.add_argument("--tag", type=str, default=None,
                    help="results-dir tag under data/scale_runs/ (defaults to corpus dir name; "
                         "set explicitly to avoid collisions when two corpora share a dir name)")
    ap.add_argument("--limit", type=int, help="run only the first N pairs")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--no-resume", action="store_true",
                    help="ignore existing results and re-run everything")
    ap.add_argument("--aggregate-only", action="store_true",
                    help="just recompute aggregates from existing results.jsonl")
    args = ap.parse_args()

    # Re-bind module-level corpus paths from the --corpus argument
    global CORPUS_ROOT, MANIFEST, CORPUS_TAG
    CORPUS_ROOT = args.corpus
    MANIFEST = args.corpus / "manifest.jsonl"
    CORPUS_TAG = args.tag or args.corpus.name

    # Per-corpus subdir under scale_runs so v0 and v1 runs don't collide
    results_dir = RUNS_ROOT / CORPUS_TAG / args.engine
    results_dir.mkdir(parents=True, exist_ok=True)
    results_path = results_dir / "results.jsonl"
    aggregate_path = results_dir / "aggregate.json"

    existing = {} if args.no_resume else load_results(results_path)

    if args.aggregate_only:
        rows = list(existing.values())
        agg = aggregate(rows)
        with open(aggregate_path, "w") as f:
            json.dump(agg, f, indent=2)
        print(json.dumps(agg, indent=2))
        return 0

    manifest = load_manifest()
    if args.limit:
        manifest = manifest[: args.limit]

    pending = [e for e in manifest if e["id"] not in existing]
    print(f"Engine: {args.engine}")
    print(f"Manifest entries: {len(manifest)}")
    print(f"Already done: {len(manifest) - len(pending)}")
    print(f"Pending: {len(pending)}")
    print(f"Workers: {args.workers}")
    if not pending:
        print("Nothing to do.")
        rows = list(existing.values())
        agg = aggregate(rows)
        with open(aggregate_path, "w") as f:
            json.dump(agg, f, indent=2)
        print("\nAggregate:")
        print(json.dumps(agg, indent=2))
        return 0

    # Open results.jsonl in append mode — each completed row written immediately
    # so a kill-9 doesn't lose work
    fout = open(results_path, "a")
    done_count = len(existing)
    t0 = time.perf_counter()

    try:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            futures = {
                ex.submit(run_one, (args.engine, entry, str(CORPUS_ROOT), CORPUS_TAG)): entry["id"]
                for entry in pending
            }
            for fut in as_completed(futures):
                pair_id = futures[fut]
                try:
                    row = fut.result()
                except Exception as e:
                    row = {
                        "id": pair_id, "engine": args.engine,
                        "error": f"future: {e}",
                        "traceback": traceback.format_exc(),
                        "accuracy": 0.0, "ser": 1.0,
                    }
                fout.write(json.dumps(row) + "\n")
                fout.flush()
                done_count += 1
                acc = row.get("accuracy", 0.0)
                err = row.get("error", "")
                marker = "ERR" if err else f"{acc:.2f}"
                elapsed = time.perf_counter() - t0
                rate = (done_count - len(existing)) / elapsed if elapsed > 0 else 0
                eta_s = (len(pending) - (done_count - len(existing))) / rate if rate > 0 else 0
                print(f"  [{done_count:4d}/{len(manifest)}] {pair_id:60s}  acc={marker}  "
                      f"rate={rate:.2f}/s  eta={eta_s/60:.1f}min", flush=True)
    finally:
        fout.close()

    rows = list(load_results(results_path).values())
    agg = aggregate(rows)
    with open(aggregate_path, "w") as f:
        json.dump(agg, f, indent=2)
    print("\nAggregate:")
    print(json.dumps(agg, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
