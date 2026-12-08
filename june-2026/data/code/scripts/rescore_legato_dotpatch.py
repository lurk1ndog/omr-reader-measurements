"""Re-decode saved LEGATO token streams with the patched decoder and re-score.

Context (2026-06-03): The stock LEGATO decoder dropped the standalone `dot` token,
scoring 0% on every dotted-duration class. The patch (runners/legato.py) propagates
`dot` onto the preceding note's duration. This script re-uses the ALREADY-SAVED raw
token files from the original run, so we do NOT re-run slow CPU inference — the model
output is identical, only OUR decode step changes. That isolates the decoder fix
perfectly: any score delta is attributable to the patch alone, not to inference noise.

Reads:  data/scale_runs/<tag>/legato/<id>/legato_page1_tokens.txt   (stock run's saved tokens)
Writes: data/scale_runs/<tag>/legato-dotpatch/<id>/legato_page1.musicxml  (re-decoded)
        data/scale_runs/<tag>/legato-dotpatch/results.jsonl
        data/scale_runs/<tag>/legato-dotpatch/aggregate.json

The stock run's results stay untouched, so stock vs patched sit side-by-side as two
named engine variants ("legato" vs "legato-dotpatch").

Usage:
  python scripts/rescore_legato_dotpatch.py --tag v0-initial \
      --corpus ~/omr-evaluation/ground-truth/musicxml/rhythm-pairs/v0-initial
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from runners.legato import LegatoRunner  # noqa: E402
from score_musicxml import score          # noqa: E402

RUNS_ROOT = ROOT / "data" / "scale_runs"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tag", required=True, help="run tag, e.g. v0-initial")
    ap.add_argument("--corpus", type=Path, required=True,
                    help="corpus dir containing manifest.jsonl")
    args = ap.parse_args()

    manifest = {}
    with open(args.corpus / "manifest.jsonl") as f:
        for line in f:
            if line.strip():
                e = json.loads(line)
                manifest[e["id"]] = e

    stock_dir = RUNS_ROOT / args.tag / "legato"
    out_dir = RUNS_ROOT / args.tag / "legato-dotpatch"
    out_dir.mkdir(parents=True, exist_ok=True)
    results_path = out_dir / "results.jsonl"
    aggregate_path = out_dir / "aggregate.json"

    runner = LegatoRunner()
    rows = []
    missing_tokens = 0

    with open(results_path, "w") as fout:
        for pair_id, entry in manifest.items():
            token_file = stock_dir / pair_id / "legato_page1_tokens.txt"
            row = {"id": pair_id, "engine": "legato-dotpatch"}
            for k, v in entry.items():
                if k in ("musicxml_path", "png_path"):
                    continue
                if isinstance(v, (str, int, float, bool)) or v is None:
                    row[k] = v

            if not token_file.exists():
                missing_tokens += 1
                row["error"] = "no saved tokens"
                row["accuracy"] = 0.0
                row["ser"] = 1.0
                rows.append(row)
                fout.write(json.dumps(row) + "\n")
                continue

            tokens = token_file.read_text().split()
            pair_out = out_dir / pair_id
            pair_out.mkdir(parents=True, exist_ok=True)
            xml_path = str(pair_out / "legato_page1.musicxml")
            xml_path = runner._tokens_to_musicxml(tokens, xml_path)

            gt_path = str(args.corpus / entry["musicxml_path"])
            s = score(xml_path, gt_path)
            for k in ("engine_path", "gt_path"):
                s.pop(k, None)
            row.update(s)
            rows.append(row)
            fout.write(json.dumps(row) + "\n")

    # Aggregate (reuse run_batch's aggregator for identical math)
    from run_batch import aggregate  # noqa: E402
    agg = aggregate(rows)
    with open(aggregate_path, "w") as f:
        json.dump(agg, f, indent=2)

    print(f"Re-decoded {len(rows)} pairs ({missing_tokens} missing tokens).")
    print(f"PATCHED  rhythm_acc = {agg['overall_rhythm_acc']}  "
          f"pitch_acc = {agg['overall_pitch_acc']}  n_valid = {agg['n_valid']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
