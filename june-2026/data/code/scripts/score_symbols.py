"""Symbol-aware scoring for the articulation / ornament / dynamic isolation corpora.

Our note-level metric (score_musicxml.py) reduces notes to (pitch, duration) and discards
articulations/ornaments/dynamics. This scorer compares THOSE symbols instead.

Approach: align the engine's notes to GT notes by position (the symbol corpora use a base
scale both engines read ~100%, so positional alignment is reliable), then for each symbol
type count GT occurrences and how many the engine reproduced at the aligned note.

Reports, per symbol type:
  gt_count, matched (engine had it on the aligned note), recall = matched/gt_count,
  spurious (engine emitted it where GT had none).

Note-attached symbols: articulations (Staccato/Accent/Tenuto/StrongAccent/Staccatissimo...) and
expressions/ornaments (Trill/Mordent/Turn/Fermata/...). Dynamics (p/f/...) and hairpins are
stream-level and compared by offset.

Usage:
  python scripts/score_symbols.py <engine.musicxml> <ground_truth.musicxml>
"""
from __future__ import annotations

import argparse, json, sys
from pathlib import Path
import music21


def note_symbols(path):
    """Ordered list (per note, by offset) of symbol-class-name sets attached to each note,
    plus a stream-level list of (offset, dynamic/wedge class)."""
    sc = music21.converter.parse(path)
    flat = sc.flatten()
    note_tags = []
    for n in flat.notes:
        tags = set()
        for a in getattr(n, "articulations", []):
            tags.add(type(a).__name__)
        for e in getattr(n, "expressions", []):
            tags.add(type(e).__name__)
        note_tags.append(tags)
    stream_tags = []
    for d in flat.getElementsByClass(music21.dynamics.Dynamic):
        stream_tags.append((round(float(d.offset), 2), f"Dynamic:{d.value}"))
    for w in flat.getElementsByClass(music21.dynamics.DynamicWedge):
        stream_tags.append((round(float(w.offset), 2), type(w).__name__))
    return note_tags, stream_tags


def score_symbols(engine_path, gt_path):
    out = {}
    try:
        gt_notes, gt_stream = note_symbols(gt_path)
    except Exception as e:
        return {"error": f"gt: {e}"}
    if engine_path is None or not Path(engine_path).exists():
        return {**out, "error": "no engine output"}
    try:
        eng_notes, eng_stream = note_symbols(engine_path)
    except Exception as e:
        return {**out, "error": f"engine: {e}"}

    out["gt_notes"] = len(gt_notes)
    out["engine_notes"] = len(eng_notes)

    # positional alignment up to the shorter length
    n = min(len(gt_notes), len(eng_notes))
    from collections import defaultdict
    gt_count = defaultdict(int); matched = defaultdict(int); spurious = defaultdict(int)
    for i in range(n):
        g, e = gt_notes[i], eng_notes[i]
        for sym in g:
            gt_count[sym] += 1
            if sym in e:
                matched[sym] += 1
        for sym in e - g:
            spurious[sym] += 1
    # GT symbols on notes the engine didn't produce at all (length shortfall) count as misses
    for i in range(n, len(gt_notes)):
        for sym in gt_notes[i]:
            gt_count[sym] += 1

    per_symbol = {}
    for sym in gt_count:
        per_symbol[sym] = {
            "gt_count": gt_count[sym],
            "matched": matched[sym],
            "recall": round(matched[sym] / gt_count[sym], 4) if gt_count[sym] else None,
            "spurious": spurious.get(sym, 0),
        }
    # stream-level (dynamics/wedges): LENIENT presence match by tag/value, ignoring
    # exact offset (these isolation images carry one element; "did the engine read a
    # dynamic of value X / a crescendo at all" is the right question, not where exactly).
    gt_tags = set(t for _, t in gt_stream); eng_tags = set(t for _, t in eng_stream)
    out["per_symbol"] = per_symbol
    out["stream_gt"] = sorted(gt_tags)
    out["stream_engine"] = sorted(eng_tags)
    out["stream_matched"] = len(gt_tags & eng_tags)
    out["stream_gt_count"] = len(gt_tags)
    # overall symbol recall across note-attached symbols
    tot_gt = sum(v["gt_count"] for v in per_symbol.values())
    tot_m = sum(v["matched"] for v in per_symbol.values())
    out["overall_symbol_recall"] = round(tot_m / tot_gt, 4) if tot_gt else None
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("engine"); ap.add_argument("ground_truth")
    args = ap.parse_args()
    print(json.dumps(score_symbols(args.engine, args.ground_truth), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
