"""Generate the chord-quality isolation corpus (#4b).

Every chord QUALITY on every root as a block chord, repeated 8x per image (2 measures
of 4/4) — repetition avoids Audiveris's minimal-single-measure no-output failure and
gives 8 reads of the same chord. Close position, no key signature (chord accidentals
inline). Scored with the dyad-aware metric. See SPEC.

Qualities: triads (major/minor/dim/aug) + 7ths (dom7/maj7/min7/halfdim7/fullydim7).
Usage: --count | --sample | --full
"""
from __future__ import annotations

import argparse, json, subprocess, sys
from pathlib import Path
import music21

CORPUS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "chordquality-pairs" / "v0-initial"
ROOTS = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
CLEFS = ["treble", "alto", "tenor", "bass"]
QUALITIES = {
    "major":    ["P1", "M3", "P5"],
    "minor":    ["P1", "m3", "P5"],
    "dim":      ["P1", "m3", "d5"],
    "aug":      ["P1", "M3", "A5"],
    "dom7":     ["P1", "M3", "P5", "m7"],
    "maj7":     ["P1", "M3", "P5", "M7"],
    "min7":     ["P1", "m3", "P5", "m7"],
    "halfdim7": ["P1", "m3", "d5", "m7"],
    "fullydim7": ["P1", "m3", "d5", "d7"],
}
CLEF_FACTORY = {"treble": music21.clef.TrebleClef, "alto": music21.clef.AltoClef,
                "tenor": music21.clef.TenorClef, "bass": music21.clef.BassClef}
BASE_OCT = {"treble": 4, "alto": 3, "tenor": 3, "bass": 2}


def build_chord_pitches(root, clef, quality):
    base = music21.pitch.Pitch(f"{root}{BASE_OCT[clef]}")
    return [music21.interval.Interval(iv).transposePitch(base) for iv in QUALITIES[quality]]


def build_score(root, clef, quality):
    tones = build_chord_pitches(root, clef, quality)
    score = music21.stream.Score(); part = music21.stream.Part()
    for mi in range(2):
        m = music21.stream.Measure(number=mi + 1)
        if mi == 0:
            m.append(CLEF_FACTORY[clef]()); m.append(music21.key.KeySignature(0)); m.append(music21.meter.TimeSignature("4/4"))
        for _ in range(4):
            c = music21.chord.Chord([music21.pitch.Pitch(p.nameWithOctave) for p in tones])
            c.duration = music21.duration.Duration(1.0); m.append(c)
        if mi == 1:
            m.rightBarline = music21.bar.Barline(type="final")
        part.append(m)
    score.append(part)
    return score, tones


def render_pair(spec, root_dir):
    root, clef, q = spec["root"], spec["clef"], spec["quality"]
    pid = f"{q}_{root}_{clef}"
    score, tones = build_score(root, clef, q)
    title = f"{root} {q} — {clef} clef (block chord ×8)"
    score.insert(0, music21.metadata.Metadata()); score.metadata.title = title; score.metadata.movementName = title
    out = root_dir / q; out.mkdir(parents=True, exist_ok=True)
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
    return {"id": pid, "quality": q, "root": root, "clef": clef,
            "n_per_chord": len(tones), "num_chords": 8, "num_notes": 8 * len(tones),
            "time_signature": "4/4", "chord_pitches": "+".join(p.nameWithOctave for p in tones),
            "musicxml_path": str(mxl.relative_to(root_dir)), "png_path": str(png.relative_to(root_dir))}


def enumerate_pairs():
    return [{"root": r, "clef": c, "quality": q} for q in QUALITIES for r in ROOTS for c in CLEFS]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--count", action="store_true"); g.add_argument("--sample", action="store_true"); g.add_argument("--full", action="store_true")
    ap.add_argument("--corpus-root", type=Path, default=CORPUS_ROOT)
    args = ap.parse_args(); args.corpus_root.mkdir(parents=True, exist_ok=True)
    if args.count:
        print(f"Total pairs: {len(enumerate_pairs())}  ({len(QUALITIES)} qualities × {len(ROOTS)} roots × {len(CLEFS)} clefs)"); return 0
    if args.sample:
        e = render_pair({"root": "C", "clef": "treble", "quality": "dom7"}, args.corpus_root)
        print(f"Sample: {e['id']}  ({e['chord_pitches']})  PNG: {args.corpus_root / e['png_path']}"); return 0
    pairs = enumerate_pairs(); print(f"Generating {len(pairs)} pairs...")
    entries, failed = [], []
    for spec in pairs:
        try:
            entries.append(render_pair(spec, args.corpus_root))
        except Exception as ex:
            failed.append((f"{spec['quality']}_{spec['root']}_{spec['clef']}", str(ex)[:120]))
    with open(args.corpus_root / "manifest.jsonl", "w") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")
    print(f"Generated {len(entries)}/{len(pairs)}. Manifest written.")
    if failed:
        print(f"FAILED ({len(failed)}): {failed[:10]}")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
