"""Score-only note-level batch scorer for a completed engine run.

Reads each pair's already-saved engine output (no re-runs), scores it with the
note-level metric (score_musicxml.score), and writes:
  data/scale_runs/<tag>/<engine>/results.jsonl
  data/scale_runs/<tag>/<engine>/aggregate.json

Mirrors run_batch's scoring half, but uses existing predictions instead of
re-running inference. Used to score the Transcoda run against the same ruler
already applied to Audiveris/LEGATO.

Usage:
  python scripts/score_notes_batch.py --tag v1-1oct-register --engine transcoda \
      --corpus ~/omr-evaluation/ground-truth/musicxml/scale-pairs/v1-1oct-register
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from score_musicxml import score  # noqa: E402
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
    with open(engine_dir / "results.jsonl", "w") as fout:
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
            if eng_out is None:
                row["error"] = "no engine output produced"
                row["accuracy"] = 0.0
                row["ser"] = 1.0
                row["engine_notes"] = 0
            else:
                s = score(eng_out, gt)
                for k in ("engine_path", "gt_path"):
                    s.pop(k, None)
                row.update(s)
            rows.append(row)
            fout.write(json.dumps(row) + "\n")

    agg = aggregate(rows)
    with open(engine_dir / "aggregate.json", "w") as f:
        json.dump(agg, f, indent=2)

    scored = [r for r in rows if "accuracy" in r]
    overall = round(sum(r["accuracy"] for r in scored) / len(scored), 4) if scored else None
    noout = sum(1 for r in rows if r.get("error") == "no engine output produced")
    errs = sum(1 for r in rows if "error" in r)
    print(f"{args.engine} [{args.tag}]: n={len(rows)} mean_accuracy={overall} "
          f"(no-output={noout}, errors={errs})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
