"""4-pair stress test of Claude Opus 4.7 on hard v1 cases.

Targets the axes the easy smoke didn't touch:
- F# major / tenor / oct4 / asc — 6 sharps, tenor clef
- Db major / treble / oct6 / asc — 5 flats, top of treble + ledger lines
- A harmonic-minor / alto / oct5 / asc — raised-7 in alto's high register
- A melodic-minor / bass / oct3 / desc — classical natural-minor desc test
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

STRESS_IDS = [
    "major_F#_tenor_oct4_asc",
    "major_Db_treble_oct6_asc",
    "harmonic-minor_A_alto_oct5_asc",
    "melodic-minor_A_bass_oct3_desc",
]


def main() -> int:
    runner = ClaudeOpusRunner()
    entries_by_id = {}
    with open(CORPUS / "manifest.jsonl") as f:
        for line in f:
            e = json.loads(line)
            if e["id"] in STRESS_IDS:
                entries_by_id[e["id"]] = e

    print(f"Running {len(STRESS_IDS)} stress pairs through Claude Opus 4.7...\n")
    total_input = total_output = 0
    t0 = time.perf_counter()

    for pair_id in STRESS_IDS:
        entry = entries_by_id[pair_id]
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
            continue

        usage_path = out_dir / "claude_usage.json"
        usage = json.loads(usage_path.read_text()) if usage_path.exists() else {}
        total_input += usage.get("input_tokens", 0)
        total_output += usage.get("output_tokens", 0)

        if not xml_files:
            print(f"  EMPTY {pair_id}  ({runtime_ms/1000:.1f}s)")
            continue

        s = score(xml_files[0], gt_path)
        print(
            f"  {pair_id:50s}  acc={s.get('accuracy', 0):.2f}  "
            f"pitch={s.get('pitch_acc', 0):.2f}  "
            f"notes={s.get('engine_notes', 0)}/{s.get('gt_notes', 0)}  "
            f"subs={s.get('subs', 0)} ins={s.get('ins', 0)} dels={s.get('dels', 0)}  "
            f"{runtime_ms/1000:.1f}s"
        )

        # Also print what Claude actually transcribed vs ground truth
        import music21
        gt = music21.converter.parse(gt_path)
        engine = music21.converter.parse(xml_files[0])
        gt_str = " ".join(n.pitch.nameWithOctave for n in gt.flatten().notes)
        eng_str = " ".join(n.pitch.nameWithOctave for n in engine.flatten().notes)
        print(f"    GT     : {gt_str}")
        print(f"    Claude : {eng_str}")
        print()

    wall = time.perf_counter() - t0
    cost = total_input * 5.00 / 1_000_000 + total_output * 25.00 / 1_000_000
    print("=" * 72)
    print(f"Tokens: {total_input} in / {total_output} out  →  est. cost ${cost:.4f}")
    print(f"Wall time: {wall:.1f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
