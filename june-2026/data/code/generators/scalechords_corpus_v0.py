"""Generate the scale-in-chords corpus (#4) — scale harmonized in block triads + 7ths.

The vertical parallel to #3 (double-stops): each major-scale degree sounded as a block
chord (diatonic triad, or diatonic 7th chord) walking up/down one octave. Qualities are
"as they fall" in the key (I maj, ii min, vii dim, etc.). 8 block chords = 2 measures 4/4.
Scored with the dyad-aware metric (generalizes to 3-/4-note chords). See SPEC.

Usage: --count | --sample | --full
"""
from __future__ import annotations

import argparse, json, subprocess, sys
from pathlib import Path
import music21

CORPUS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "scalechords-pairs" / "v0-initial"
KEYS = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
CLEFS = ["treble", "alto", "tenor", "bass"]
DIRECTIONS = ["asc", "desc"]
CHORD_SETS = {"triads": [0, 2, 4], "sevenths": [0, 2, 4, 6]}  # diatonic scale-step offsets
CLEF_FACTORY = {"treble": music21.clef.TrebleClef, "alto": music21.clef.AltoClef,
                "tenor": music21.clef.TenorClef, "bass": music21.clef.BassClef}
BASE_OCT = {"treble": 4, "alto": 3, "tenor": 3, "bass": 2}
MAJOR_SHARPS = {"C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F#": 6,
                "F": -1, "Bb": -2, "Eb": -3, "Ab": -4, "Db": -5}


def two_octave(key, octave):
    t = music21.pitch.Pitch(f"{key}{octave}")
    p = list(music21.scale.MajorScale(t).getPitches(t, music21.pitch.Pitch(f"{key}{octave+2}")))
    assert len(p) == 15
    return p


def build_chords(key, clef, chord_set, direction):
    asc = two_octave(key, BASE_OCT[clef])
    steps = CHORD_SETS[chord_set]
    chords = [[asc[i + s] for s in steps] for i in range(8)]
    if direction == "desc":
        chords = list(reversed(chords))
    return chords


def build_score(key, clef, chord_set, direction):
    chords = build_chords(key, clef, chord_set, direction)
    sharps = MAJOR_SHARPS[key]
    score = music21.stream.Score(); part = music21.stream.Part()
    for mi in range(2):
        m = music21.stream.Measure(number=mi + 1)
        if mi == 0:
            m.append(CLEF_FACTORY[clef]()); m.append(music21.key.KeySignature(sharps)); m.append(music21.meter.TimeSignature("4/4"))
        for ch in chords[mi*4:(mi+1)*4]:
            c = music21.chord.Chord(ch); c.duration = music21.duration.Duration(1.0); m.append(c)
        if mi == 1:
            m.rightBarline = music21.bar.Barline(type="final")
        part.append(m)
    score.append(part)
    return score, chords


def render_pair(spec, root):
    key, clef, cs, direction = spec["key"], spec["clef"], spec["chord_set"], spec["direction"]
    pid = f"{cs}_{key}_{clef}_{direction}"
    score, chords = build_score(key, clef, cs, direction)
    title = f"{key} major scale in {cs} — {clef} clef, {direction}"
    score.insert(0, music21.metadata.Metadata()); score.metadata.title = title; score.metadata.movementName = title
    out = root / cs / clef; out.mkdir(parents=True, exist_ok=True)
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
    notes_per_chord = len(CHORD_SETS[cs])
    return {"id": pid, "chord_set": cs, "key": key, "clef": clef, "direction": direction,
            "num_chords": 8, "notes_per_chord": notes_per_chord, "num_notes": 8 * notes_per_chord,
            "time_signature": "4/4", "key_signature_sharps": MAJOR_SHARPS[key],
            "musicxml_path": str(mxl.relative_to(root)), "png_path": str(png.relative_to(root))}


def enumerate_pairs():
    return [{"key": k, "clef": c, "chord_set": cs, "direction": d}
            for cs in CHORD_SETS for k in KEYS for c in CLEFS for d in DIRECTIONS]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--count", action="store_true"); g.add_argument("--sample", action="store_true"); g.add_argument("--full", action="store_true")
    ap.add_argument("--corpus-root", type=Path, default=CORPUS_ROOT)
    args = ap.parse_args(); args.corpus_root.mkdir(parents=True, exist_ok=True)
    if args.count:
        print(f"Total pairs: {len(enumerate_pairs())}"); return 0
    if args.sample:
        e = render_pair({"key": "C", "clef": "treble", "chord_set": "sevenths", "direction": "asc"}, args.corpus_root)
        print(f"Sample: {e['id']}  PNG: {args.corpus_root / e['png_path']}"); return 0
    pairs = enumerate_pairs(); print(f"Generating {len(pairs)} pairs...")
    entries, failed = [], []
    for spec in pairs:
        try:
            entries.append(render_pair(spec, args.corpus_root))
        except Exception as ex:
            failed.append((f"{spec['chord_set']}_{spec['key']}_{spec['clef']}", str(ex)[:120]))
    with open(args.corpus_root / "manifest.jsonl", "w") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")
    print(f"Generated {len(entries)}/{len(pairs)}. Manifest written.")
    if failed:
        print(f"FAILED ({len(failed)}): {failed[:10]}")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
