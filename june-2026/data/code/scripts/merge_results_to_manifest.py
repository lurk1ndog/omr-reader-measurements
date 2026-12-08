"""Join per-engine results.jsonl rows back onto the source manifest, producing
a derived manifest_with_scores.jsonl that's the single source of truth for
benchmark numbers.

We don't mutate the source manifest at ~/omr-evaluation — that stays clean.
We write to ~/omr-eval/data/scale_runs/manifest_with_scores.jsonl.

For each pair-id, attach:
  - <engine>_accuracy, <engine>_pitch_acc, <engine>_rhythm_acc
  - <engine>_runtime_ms
  - <engine>_subs / _ins / _dels / _engine_notes
  - <engine>_error (if the engine failed on that pair)

Usage:
  python scripts/merge_results_to_manifest.py
  python scripts/merge_results_to_manifest.py --engines audiveris legato
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "scale-pairs"
RUNS_ROOT = ROOT / "data" / "scale_runs"
SCORE_KEYS = ("accuracy", "pitch_acc", "rhythm_acc", "runtime_ms",
              "subs", "ins", "dels", "engine_notes", "ser", "error")


def load_results(engine: str) -> dict[str, dict]:
    p = RUNS_ROOT / engine / "results.jsonl"
    if not p.exists():
        return {}
    out = {}
    with open(p) as f:
        for line in f:
            if line.strip():
                row = json.loads(line)
                out[row["id"]] = row
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--engines", nargs="*", default=["audiveris", "legato"])
    args = ap.parse_args()

    manifest_lines = []
    with open(CORPUS / "manifest.jsonl") as f:
        for line in f:
            if line.strip():
                manifest_lines.append(json.loads(line))

    per_engine = {e: load_results(e) for e in args.engines}
    for e, rows in per_engine.items():
        print(f"  {e}: {len(rows)} results")

    out_path = RUNS_ROOT / "manifest_with_scores.jsonl"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w") as f:
        for entry in manifest_lines:
            row = dict(entry)
            for engine, results in per_engine.items():
                r = results.get(entry["id"])
                if r is None:
                    continue
                for k in SCORE_KEYS:
                    if k in r:
                        row[f"{engine}_{k}"] = r[k]
            f.write(json.dumps(row) + "\n")
    print(f"\nWrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
