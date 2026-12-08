"""Re-score Audiveris output, repairing the `<divisions>0</divisions>` parse-fail.

Context (2026-06-03): On 15 whole/half pairs Audiveris emitted valid note recognition
(`<type>half</type>`, correct `<step>/<octave>`) but wrote `<divisions>0</divisions>`,
so music21's duration = duration/divisions math throws "division by zero" on parse.
The musical content is correct and present — only the divisions value is broken. This
is a FIDELITY bug in OUR parse path (we crash on recoverable output), exactly parallel
to the LEGATO dot-drop. NOT an Audiveris recognition error.

Fix: when divisions <= 0, recompute each note/rest `<duration>` from its `<type>`
(+ dots + time-modification) and set divisions to a sane positive value. This recovers
exactly what Audiveris recognized — it does not change the recognition.

Re-uses the already-saved .xml from the stock run (no re-running Audiveris). Writes to
a separate `audiveris-divfix/` tag so stock results stay untouched.

Usage:
  python scripts/rescore_audiveris_divfix.py --tag v0-initial \
      --corpus ~/omr-evaluation/ground-truth/musicxml/rhythm-pairs/v0-initial
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from score_musicxml import score   # noqa: E402
from run_batch import aggregate     # noqa: E402

RUNS_ROOT = ROOT / "data" / "scale_runs"
DIVISIONS = 48  # divisible by 16 (covers dotted-32nd) and by 3 (covers triplets)

TYPE_QL = {
    "breve": 8.0, "whole": 4.0, "half": 2.0, "quarter": 1.0,
    "eighth": 0.5, "16th": 0.25, "32nd": 0.125, "64th": 0.0625,
}


def type_to_ql(note_el) -> float | None:
    """Quarter-length from a note/rest's <type> (+ dots + time-modification)."""
    t = note_el.find("type")
    if t is None or t.text not in TYPE_QL:
        return None
    ql = TYPE_QL[t.text]
    dots = len(note_el.findall("dot"))
    if dots:
        ql *= (2.0 - 0.5 ** dots)
    tm = note_el.find("time-modification")
    if tm is not None:
        actual = tm.find("actual-notes")
        normal = tm.find("normal-notes")
        if actual is not None and normal is not None:
            ql *= int(normal.text) / int(actual.text)
    return ql


def repair_divisions(xml_path: str, out_path: str) -> bool:
    """If divisions<=0, rewrite durations from <type> and set divisions positive.
    Returns True if a repair was applied, False if the file was left as-is."""
    text = Path(xml_path).read_text()
    # Drop DOCTYPE so ElementTree doesn't try to resolve the MusicXML DTD.
    text = re.sub(r"<!DOCTYPE[^>]*>", "", text)
    try:
        root = ET.fromstring(text)
    except ET.ParseError:
        return False

    div_els = root.iter("divisions")
    needs_fix = any((d.text or "0").strip() in ("0", "") for d in root.iter("divisions"))
    if not needs_fix:
        return False

    for d in root.iter("divisions"):
        d.text = str(DIVISIONS)

    for note in root.iter("note"):
        ql = type_to_ql(note)
        dur = note.find("duration")
        if ql is not None and dur is not None:
            dur.text = str(int(round(ql * DIVISIONS)))

    ET.ElementTree(root).write(out_path, encoding="utf-8", xml_declaration=True)
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--corpus", type=Path, required=True)
    args = ap.parse_args()

    manifest = {}
    with open(args.corpus / "manifest.jsonl") as f:
        for line in f:
            if line.strip():
                e = json.loads(line)
                manifest[e["id"]] = e

    stock_dir = RUNS_ROOT / args.tag / "audiveris"
    out_dir = RUNS_ROOT / args.tag / "audiveris-divfix"
    out_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    repaired = 0
    with open(out_dir / "results.jsonl", "w") as fout:
        for pair_id, entry in manifest.items():
            row = {"id": pair_id, "engine": "audiveris-divfix"}
            for k, v in entry.items():
                if k in ("musicxml_path", "png_path"):
                    continue
                if isinstance(v, (str, int, float, bool)) or v is None:
                    row[k] = v

            cands = [p for p in (stock_dir / pair_id).glob("**/*.xml")
                     if "META-INF" not in str(p)]
            if not cands:
                row["error"] = "no saved audiveris xml"
                row["accuracy"] = 0.0
                row["ser"] = 1.0
                rows.append(row); fout.write(json.dumps(row) + "\n"); continue

            src = str(cands[0])
            pair_out = out_dir / pair_id
            pair_out.mkdir(parents=True, exist_ok=True)
            fixed = str(pair_out / "repaired.xml")
            if repair_divisions(src, fixed):
                repaired += 1
                score_target = fixed
            else:
                score_target = src

            gt_path = str(args.corpus / entry["musicxml_path"])
            s = score(score_target, gt_path)
            for k in ("engine_path", "gt_path"):
                s.pop(k, None)
            row.update(s)
            rows.append(row); fout.write(json.dumps(row) + "\n")

    agg = aggregate(rows)
    with open(out_dir / "aggregate.json", "w") as f:
        json.dump(agg, f, indent=2)
    print(f"Re-scored {len(rows)} pairs; repaired divisions on {repaired}.")
    print(f"DIVFIX  rhythm_acc={agg['overall_rhythm_acc']}  "
          f"pitch_acc={agg['overall_pitch_acc']}  n_valid={agg['n_valid']}  n_errors={agg['n_errors']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
