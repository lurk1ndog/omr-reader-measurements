"""Generate the mid-piece structural-change corpus (#10) — clef & key changes.

A 4-measure line that changes structure at measure 3: either a CLEF change or a KEY
change mid-piece. If an engine misses the change, the notes after it read wrong ->
pitch_acc drops. (Time-signature change is NOT included: it doesn't alter note
durations, so it's invisible to the note-level metric -- deferred to an OMR-NED pass.)

Usage: --count | --sample | --full
"""
from __future__ import annotations

import argparse, json, subprocess, sys
from pathlib import Path
import music21

CORPUS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "structchange-pairs" / "v0-initial"
KEYS = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
CLEFS = ["treble", "alto", "tenor", "bass"]
CLEF_FACTORY = {"treble": music21.clef.TrebleClef, "alto": music21.clef.AltoClef,
                "tenor": music21.clef.TenorClef, "bass": music21.clef.BassClef}
BASE_OCT = {"treble": 4, "alto": 3, "tenor": 3, "bass": 2}
MAJOR_SHARPS = {"C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F#": 6,
                "F": -1, "Bb": -2, "Eb": -3, "Ab": -4, "Db": -5}
FIFTH_UP = {"C": "G", "G": "D", "D": "A", "A": "E", "E": "B", "B": "F#", "F#": "Db",
            "Db": "Ab", "Ab": "Eb", "Eb": "Bb", "Bb": "F", "F": "C"}


def octave_scale(key, octave):
    """8-note 1-octave major scale ascending."""
    t = music21.pitch.Pitch(f"{key}{octave}")
    return list(music21.scale.MajorScale(t).getPitches(t, music21.pitch.Pitch(f"{key}{octave+1}")))


def build_score(change, a_param, b_param, key="C", clef="treble"):
    """change='clef': a_param,b_param are clef names; `key` is the (fixed) key.
       change='key' : a_param,b_param are key names; `clef` is the (fixed) clef."""
    score = music21.stream.Score(); part = music21.stream.Part()
    if change == "clef":
        from_clef, to_clef = a_param, b_param
        segA = octave_scale(key, BASE_OCT[from_clef]); segB = octave_scale(key, BASE_OCT[to_clef])
        clefs = {0: CLEF_FACTORY[from_clef](), 2: CLEF_FACTORY[to_clef]()}
        keysig = {0: MAJOR_SHARPS[key]}
    else:  # key
        from_key, to_key = a_param, b_param
        segA = octave_scale(from_key, BASE_OCT[clef]); segB = octave_scale(to_key, BASE_OCT[clef])
        clefs = {0: CLEF_FACTORY[clef]()}
        keysig = {0: MAJOR_SHARPS[from_key], 2: MAJOR_SHARPS[to_key]}
    notes = segA + segB  # 16
    for mi in range(4):
        m = music21.stream.Measure(number=mi + 1)
        if mi == 0:
            m.append(music21.meter.TimeSignature("4/4"))
        if mi in clefs:
            m.append(clefs[mi])
        if mi in keysig:
            m.append(music21.key.KeySignature(keysig[mi]))
        for p in notes[mi*4:(mi+1)*4]:
            n = music21.note.Note(p); n.duration = music21.duration.Duration(1.0); m.append(n)
        if mi == 3:
            m.rightBarline = music21.bar.Barline(type="final")
        part.append(m)
    score.append(part)
    return score, notes


def render_pair(spec, root):
    change = spec["change"]
    if change == "clef":
        key = spec.get("key", "C")
        pid = f"clefchange_{spec['from']}_to_{spec['to']}_key{key}"; sub = "clef"
        score, notes = build_score(change, spec["from"], spec["to"], key=key)
        title = f"clef change — {spec['from']} → {spec['to']} (key {key})"
    else:
        clef = spec.get("clef", "treble")
        pid = f"keychange_{spec['from']}_to_{spec['to']}_{clef}"; sub = "key"
        score, notes = build_score(change, spec["from"], spec["to"], clef=clef)
        title = f"key change — {spec['from']} → {spec['to']} ({clef})"
    score.insert(0, music21.metadata.Metadata()); score.metadata.title = title; score.metadata.movementName = title
    out = root / sub; out.mkdir(parents=True, exist_ok=True)
    mxl = out / f"{pid}.musicxml"; png = out / f"{pid}.png"
    score.write("musicxml", fp=str(mxl))
    subprocess.run(["mscore", "-o", str(png), str(mxl)], capture_output=True, text=True, timeout=60)
    if not png.exists():
        cands = sorted(out.glob(f"{png.stem}-*.png"))
        if cands:
            cands[0].rename(png)
            for c in cands[1:]:
                c.unlink()
    if not png.exists():
        raise RuntimeError(f"no PNG for {pid}")
    return {"id": pid, "change_type": change, "from": spec["from"], "to": spec["to"],
            "key": spec.get("key", "C"), "clef": spec.get("clef", "treble"),
            "num_notes": len(notes), "time_signature": "4/4",
            "starting_pitch": notes[0].nameWithOctave, "ending_pitch": notes[-1].nameWithOctave,
            "musicxml_path": str(mxl.relative_to(root)), "png_path": str(png.relative_to(root))}


def enumerate_pairs():
    out = []
    # clef changes: all ordered clef pairs × 6 keys
    for key in ["C", "G", "D", "F", "Bb", "Eb"]:
        for a in CLEFS:
            for b in CLEFS:
                if a != b:
                    out.append({"change": "clef", "from": a, "to": b, "key": key})
    # key changes: each key -> its dominant (up a 5th) × 4 clefs
    for clef in CLEFS:
        for k in KEYS:
            out.append({"change": "key", "from": k, "to": FIFTH_UP[k], "clef": clef})
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--count", action="store_true"); g.add_argument("--sample", action="store_true"); g.add_argument("--full", action="store_true")
    ap.add_argument("--corpus-root", type=Path, default=CORPUS_ROOT)
    args = ap.parse_args(); args.corpus_root.mkdir(parents=True, exist_ok=True)
    if args.count:
        ps = enumerate_pairs()
        from collections import Counter
        print(f"Total pairs: {len(ps)}  ({dict(Counter(p['change'] for p in ps))})"); return 0
    if args.sample:
        e = render_pair({"change": "clef", "from": "treble", "to": "bass"}, args.corpus_root)
        print(f"Sample: {e['id']}  PNG: {args.corpus_root / e['png_path']}"); return 0
    pairs = enumerate_pairs(); print(f"Generating {len(pairs)} pairs...")
    entries, failed = [], []
    for spec in pairs:
        try:
            entries.append(render_pair(spec, args.corpus_root))
        except Exception as ex:
            failed.append((f"{spec['change']}_{spec['from']}_{spec['to']}", str(ex)[:120]))
    with open(args.corpus_root / "manifest.jsonl", "w") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")
    print(f"Generated {len(entries)}/{len(pairs)}. Manifest written.")
    if failed:
        print(f"FAILED ({len(failed)}): {failed[:10]}")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
