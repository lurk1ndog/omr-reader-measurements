"""Batch dyad-aware scoring for the interval-scale corpus.

For one engine's completed run, reads each pair's saved engine output, scores it with
the dyad-aware metric (both notes + right octave + simultaneous), and writes:
  data/scale_runs/<tag>/<engine>/dyad_results.jsonl
  data/scale_runs/<tag>/<engine>/dyad_aggregate.json

Re-uses the already-saved engine outputs (no engine re-runs). Run any time after an
engine's results.jsonl is complete — works on Claude now even while others finish.

Usage:
  python scripts/score_dyads_batch.py --tag interval-scale-v0 --engine claude \
      --corpus ~/omr-evaluation/ground-truth/musicxml/interval-scale-pairs/v0-initial
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from score_dyads import score_dyads        # noqa: E402
from run_batch import find_output_xml, aggregate  # noqa: E402

RUNS_ROOT = ROOT / "data" / "scale_runs"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--engine", required=True)
    ap.add_argument("--corpus", type=Path, required=True)
    args = ap.parse_args()

    manifest = {}
    with open(args.corpus / "manifest.jsonl") as f:
        for line in f:
            if line.strip():
                e = json.loads(line)
                manifest[e["id"]] = e

    engine_dir = RUNS_ROOT / args.tag / args.engine
    rows = []
    with open(engine_dir / "dyad_results.jsonl", "w") as fout:
        for pair_id, entry in manifest.items():
            row = {"id": pair_id, "engine": args.engine}
            for k, v in entry.items():
                if k in ("musicxml_path", "png_path"):
                    continue
                if isinstance(v, (str, int, float, bool)) or v is None:
                    row[k] = v
            out_dir = engine_dir / pair_id
            eng_out = find_output_xml(args.engine, out_dir) if out_dir.exists() else None
            gt = str(args.corpus / entry["musicxml_path"])
            s = score_dyads(eng_out, gt)
            # keep aggregate-friendly scalars; drop the per_dyad list from the row
            s.pop("per_dyad", None)
            # map dyad_acc -> "accuracy" so the shared aggregator pivots on it
            if "dyad_acc" in s:
                s["accuracy"] = s["dyad_acc"]
            row.update(s)
            rows.append(row)
            fout.write(json.dumps(row) + "\n")

    agg = aggregate(rows)
    with open(engine_dir / "dyad_aggregate.json", "w") as f:
        json.dump(agg, f, indent=2)

    valid = [r for r in rows if "dyad_acc" in r]
    overall = round(sum(r["dyad_acc"] for r in valid) / len(valid), 4) if valid else None
    npitch = [r["note_pitch_acc"] for r in valid if r.get("note_pitch_acc") is not None]
    overall_np = round(sum(npitch) / len(npitch), 4) if npitch else None
    errs = sum(1 for r in rows if "error" in r and r.get("dyad_acc", 0) == 0)
    print(f"{args.engine}: n={len(rows)}  overall DYAD_acc={overall}  "
          f"note_pitch_acc={overall_np}  (errors/no-output={errs})")
    # quick by-interval dyad view
    bi = agg.get("by_interval", {})
    for k, v in bi.items():
        print(f"    {k:8s} dyad_acc={v['accuracy']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
