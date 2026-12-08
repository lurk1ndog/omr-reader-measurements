"""Dyad-aware scoring for the interval-scale corpus.

A double-stop dyad is read CORRECTLY only if the engine produces, at the SAME
instant, BOTH notes with correct pitch AND octave. Reading the two notes
sequentially (different offsets) is WRONG — it's not a double-stop.

How simultaneity is captured: we group an engine's notes by onset offset. A note
event is the frozenset of MIDI pitches sounding at that offset.
- A real chord, or two notes written at the same offset -> one 2-pitch event (simultaneous).
- Two notes at different offsets -> two 1-pitch events (sequential = wrong).

We then edit-distance the engine's event sequence against ground truth's, where two
events are equal iff their MIDI-pitch sets match exactly. So wrong octave (different
MIDI), a dropped note (1-pitch event vs 2), or a sequential split (two 1-pitch events
vs one 2-pitch event) all register as errors.

  dyad_acc = max(0, 1 - edit_distance(gt_events, eng_events) / len(gt_events))

Also reports note-level pitch_acc (flattened, simultaneity-blind) as a sub-metric so we
can separate "couldn't read the pitches at all" from "read them but not as a double-stop",
and a per-dyad diagnostic log classifying each GT dyad's failure mode.

Usage:
  python scripts/score_dyads.py <engine.musicxml> <ground_truth.musicxml>
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from fractions import Fraction

import music21

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from score_musicxml import edit_distance, score as note_level_score  # noqa: E402


def extract_events(path: str) -> list[frozenset[int]]:
    """Ordered list of note-events. Each event = frozenset of MIDI pitches sharing
    an onset offset. Rests ignored. Offsets quantized to 1/12 quarter."""
    score = music21.converter.parse(path)
    flat = score.flatten()
    by_offset: dict[Fraction, set[int]] = {}
    for el in flat.notes:
        off = Fraction(float(el.offset)).limit_denominator(12)
        s = by_offset.setdefault(off, set())
        if isinstance(el, music21.chord.Chord):
            for p in el.pitches:
                s.add(p.midi)
        else:
            s.add(el.pitch.midi)
    return [frozenset(by_offset[o]) for o in sorted(by_offset)]


def classify(gt_event: frozenset[int] | None, eng_event: frozenset[int] | None) -> str:
    if gt_event is None:
        return "extra-event (engine read a dyad GT doesn't have)"
    if eng_event is None:
        return "missing-event (engine produced no dyad here)"
    if gt_event == eng_event:
        return "correct"
    if len(eng_event) == 1 and len(gt_event) == 2:
        # one note read where two were expected
        if eng_event & gt_event:
            return "dropped-one-note (read 1 of the 2; the read note is correct)"
        return "dropped-one-note + wrong-pitch"
    if eng_event & gt_event:
        return "partial (one note matches, other wrong octave/pitch)"
    # check octave error: same pitch classes, wrong octaves
    if {m % 12 for m in eng_event} == {m % 12 for m in gt_event}:
        return "wrong-octave (right notes, wrong register)"
    return "wrong-pitches"


def score_dyads(engine_path: str | None, gt_path: str) -> dict:
    out: dict = {}
    try:
        gt = extract_events(gt_path)
    except Exception as e:
        return {"error": f"gt: {e}"}
    if not gt:
        return {"error": "gt: no events"}
    out["gt_dyads"] = len(gt)

    if engine_path is None or not Path(engine_path).exists():
        return {**out, "engine_dyads": 0, "dyad_acc": 0.0, "error": "no engine output"}

    try:
        eng = extract_events(engine_path)
    except Exception as e:
        return {**out, "engine_dyads": 0, "dyad_acc": 0.0, "error": f"engine: {e}"}

    out["engine_dyads"] = len(eng)
    subs, ins, dels = edit_distance(gt, eng)
    out["dyad_subs"], out["dyad_ins"], out["dyad_dels"] = subs, ins, dels
    out["dyad_acc"] = max(0.0, 1.0 - (subs + ins + dels) / len(gt))

    # how many GT dyads were read as a true 2-note simultaneous event (any pitches)
    out["n_simultaneous_read"] = sum(1 for e in eng if len(e) >= 2)
    out["n_singletons_read"] = sum(1 for e in eng if len(e) == 1)

    # positional diagnostic log (alignment by index — corpus is fixed-length 8)
    log = []
    for i in range(max(len(gt), len(eng))):
        g = gt[i] if i < len(gt) else None
        e = eng[i] if i < len(eng) else None
        log.append({
            "i": i,
            "gt": sorted(g) if g else None,
            "engine": sorted(e) if e else None,
            "verdict": classify(g, e),
        })
    out["per_dyad"] = log

    # note-level pitch sub-metric (simultaneity-blind) for comparison
    nls = note_level_score(engine_path, gt_path)
    out["note_pitch_acc"] = nls.get("pitch_acc")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("engine")
    ap.add_argument("ground_truth")
    args = ap.parse_args()
    print(json.dumps(score_dyads(args.engine, args.ground_truth), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
