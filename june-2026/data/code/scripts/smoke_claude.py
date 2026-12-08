"""12-pair smoke test of Claude Opus 4.7 vision on the v1 scale corpus.

Picks a stratified sample (3 scale types × 4 clefs × 1 register × 1 direction)
and scores each against ground truth. Reports per-pair results + total cost.

Usage:
  python scripts/smoke_claude.py
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from runners.claude_opus import ClaudeOpusRunner  # noqa: E402
from score_musicxml import score  # noqa: E402

CORPUS = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "scale-pairs" / "v1-1oct-register"
RUNS_ROOT = ROOT / "data" / "scale_runs" / "v1-1oct-register" / "claude"

# Mid-register per clef (close to staff, minimal ledger lines)
MID_REGISTER = {"treble": 5, "alto": 4, "tenor": 4, "bass": 3}

# Cost per 1M tokens for Opus 4.7
INPUT_COST = 5.00
OUTPUT_COST = 25.00


def pick_sample() -> list[dict]:
    """Stratified sample: 3 scale_type × 4 clef × 1 register × 1 direction = 12."""
    entries = []
    with open(CORPUS / "manifest.jsonl") as f:
        for line in f:
            entries.append(json.loads(line))

    target_ids = set()
    for st in ("major", "harmonic-minor", "melodic-minor"):
        for clef in ("treble", "alto", "tenor", "bass"):
            target_ids.add(f"{st}_C_{clef}_oct{MID_REGISTER[clef]}_asc")
    return [e for e in entries if e["id"] in target_ids]


def main() -> int:
    runner = ClaudeOpusRunner()
    sample = pick_sample()
    print(f"Running {len(sample)} pairs through Claude Opus 4.7...")
    print()

    results = []
    total_input = total_output = 0
    t0 = time.perf_counter()

    for entry in sample:
        pair_id = entry["id"]
        png_path = str(CORPUS / entry["png_path"])
        gt_path = str(CORPUS / entry["musicxml_path"])
        out_dir = RUNS_ROOT / pair_id
        out_dir.mkdir(parents=True, exist_ok=True)

        t = time.perf_counter()
        try:
            xml_files = runner.run(png_path, str(out_dir))
            runtime_ms = (time.perf_counter() - t) * 1000
        except Exception as e:
            print(f"  ERR  {pair_id}: {e}")
            results.append({"id": pair_id, "error": str(e)})
            continue

        # Read token usage from saved file
        usage_path = out_dir / "claude_usage.json"
        usage = json.loads(usage_path.read_text()) if usage_path.exists() else {}
        total_input += usage.get("input_tokens", 0)
        total_output += usage.get("output_tokens", 0)

        if not xml_files:
            print(f"  EMPTY {pair_id} (no notes returned, {runtime_ms/1000:.1f}s)")
            results.append({"id": pair_id, "error": "no notes", "runtime_ms": runtime_ms})
            continue

        s = score(xml_files[0], gt_path)
        results.append({
            "id": pair_id,
            "accuracy": s.get("accuracy", 0.0),
            "pitch_acc": s.get("pitch_acc", 0.0),
            "rhythm_acc": s.get("rhythm_acc", 0.0),
            "engine_notes": s.get("engine_notes", 0),
            "gt_notes": s.get("gt_notes", 0),
            "runtime_ms": runtime_ms,
            "input_tokens": usage.get("input_tokens", 0),
            "output_tokens": usage.get("output_tokens", 0),
        })
        print(
            f"  {pair_id:60s}  acc={s.get('accuracy', 0):.2f}  "
            f"pitch={s.get('pitch_acc', 0):.2f}  "
            f"notes={s.get('engine_notes', 0)}/{s.get('gt_notes', 0)}  "
            f"{runtime_ms/1000:.1f}s"
        )

    wall = time.perf_counter() - t0
    print()
    print("=" * 72)
    valid = [r for r in results if "accuracy" in r]
    if valid:
        avg_acc = sum(r["accuracy"] for r in valid) / len(valid)
        avg_pitch = sum(r["pitch_acc"] for r in valid) / len(valid)
        print(f"n={len(valid)}/{len(results)}  avg_acc={avg_acc:.3f}  avg_pitch={avg_pitch:.3f}")
    cost = total_input * INPUT_COST / 1_000_000 + total_output * OUTPUT_COST / 1_000_000
    print(f"Tokens: {total_input} in / {total_output} out  →  est. cost ${cost:.4f}")
    print(f"Wall time: {wall:.1f}s")

    # Save full results
    RUNS_ROOT.mkdir(parents=True, exist_ok=True)
    results_path = RUNS_ROOT / "smoke_results.jsonl"
    with open(results_path, "w") as f:
        for r in results:
            f.write(json.dumps(r) + "\n")
    print(f"Saved: {results_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
