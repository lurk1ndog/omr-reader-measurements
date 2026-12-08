"""Generate the arpeggio corpus (#5) — broken-chord patterns.

Each image is a single melodic line of one chord's tones across 1/2/3 octaves, asc or
desc. Monophonic, so LEGATO can read it. Chord tones spelled correctly via music21
named intervals. See SPEC.md at the corpus root.

Example — C major arpeggio, 2 octaves asc: C4 E4 G4 C5 E5 G5 C6

Usage:
  python generators/arpeggio_corpus_v0.py --count
  python generators/arpeggio_corpus_v0.py --sample           # C major 2-oct treble asc
  python generators/arpeggio_corpus_v0.py --sample-variety   # one per chord type + a 3-oct
  python generators/arpeggio_corpus_v0.py --full
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import music21

CORPUS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "arpeggio-pairs" / "v0-initial"

ROOTS = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
CLEFS = ["treble", "alto", "tenor", "bass"]
SPANS = [1, 2, 3]
DIRECTIONS = ["asc", "desc"]
# chord type -> ascending interval names from the root (one octave's worth of tones)
CHORD_TYPES = {
    "major":    ["P1", "M3", "P5"],
    "minor":    ["P1", "m3", "P5"],
    "dim":      ["P1", "m3", "d5"],
    "dom7":     ["P1", "M3", "P5", "m7"],
    "fullydim7": ["P1", "m3", "d5", "d7"],
}
CLEF_FACTORY = {"treble": music21.clef.TrebleClef, "alto": music21.clef.AltoClef,
                "tenor": music21.clef.TenorClef, "bass": music21.clef.BassClef}
# starting octave per clef so the 1-octave arpeggio sits on/near the staff
START_OCTAVE = {"treble": 4, "alto": 3, "tenor": 3, "bass": 2}


def build_pitches(chord_type, root, clef, span, direction):
    base = music21.pitch.Pitch(f"{root}{START_OCTAVE[clef]}")
    tones = [music21.interval.Interval(iv).transposePitch(base) for iv in CHORD_TYPES[chord_type]]
    pitches = []
    for o in range(span):
        for t in tones:
            p = t.transpose(music21.interval.Interval(12 * o))
            pitches.append(p)
    # final top root, span octaves above base
    pitches.append(base.transpose(music21.interval.Interval(12 * span)))
    if direction == "desc":
        pitches = list(reversed(pitches))
    return pitches


def build_score(chord_type, root, clef, span, direction):
    pitches = build_pitches(chord_type, root, clef, span, direction)
    score = music21.stream.Score()
    part = music21.stream.Part()
    n = len(pitches)
    # pack into 4/4 measures, all quarters
    measures = (n + 3) // 4
    idx = 0
    for mi in range(measures):
        m = music21.stream.Measure(number=mi + 1)
        if mi == 0:
            m.append(CLEF_FACTORY[clef]())
            m.append(music21.meter.TimeSignature("4/4"))
        for _ in range(4):
            if idx < n:
                note = music21.note.Note(pitches[idx])
                note.duration = music21.duration.Duration(1.0)
                m.append(note)
                idx += 1
        if mi == measures - 1:
            m.rightBarline = music21.bar.Barline(type="final")
        part.append(m)
    score.append(part)
    return score, pitches


def render_pair(spec, corpus_root):
    ct, root, clef, span, direction = (spec["chord_type"], spec["root"], spec["clef"],
                                       spec["span"], spec["direction"])
    pair_id = f"{ct}_{root}_{clef}_{span}oct_{direction}"
    score, pitches = build_score(ct, root, clef, span, direction)
    title = f"{root} {ct} arpeggio — {clef} clef, {span} oct, {direction}"
    score.insert(0, music21.metadata.Metadata())
    score.metadata.title = title
    score.metadata.movementName = title
    out_dir = corpus_root / ct / clef
    out_dir.mkdir(parents=True, exist_ok=True)
    mxl_path = out_dir / f"{pair_id}.musicxml"
    png_path = out_dir / f"{pair_id}.png"
    score.write("musicxml", fp=str(mxl_path))
    subprocess.run(["mscore", "-o", str(png_path), str(mxl_path)], capture_output=True, text=True, timeout=60)
    if not png_path.exists():
        cands = sorted(out_dir.glob(f"{png_path.stem}-*.png"))
        if cands:
            cands[0].rename(png_path)
            for c in cands[1:]:
                c.unlink()
    if not png_path.exists():
        raise RuntimeError(f"mscore produced no PNG for {pair_id}")
    return {
        "id": pair_id, "chord_type": ct, "root": root, "clef": clef, "span": span,
        "direction": direction, "num_notes": len(pitches), "time_signature": "4/4",
        "starting_pitch": pitches[0].nameWithOctave, "ending_pitch": pitches[-1].nameWithOctave,
        "musicxml_path": str(mxl_path.relative_to(corpus_root)),
        "png_path": str(png_path.relative_to(corpus_root)),
    }


def enumerate_pairs():
    out = []
    for ct in CHORD_TYPES:
        for root in ROOTS:
            for clef in CLEFS:
                for span in SPANS:
                    for direction in DIRECTIONS:
                        out.append({"chord_type": ct, "root": root, "clef": clef,
                                    "span": span, "direction": direction})
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--count", action="store_true")
    g.add_argument("--sample", action="store_true")
    g.add_argument("--sample-variety", action="store_true")
    g.add_argument("--full", action="store_true")
    ap.add_argument("--corpus-root", type=Path, default=CORPUS_ROOT)
    args = ap.parse_args()
    args.corpus_root.mkdir(parents=True, exist_ok=True)

    if args.count:
        print(f"Total pairs: {len(enumerate_pairs())}")
        return 0
    if args.sample:
        e = render_pair({"chord_type": "major", "root": "C", "clef": "treble", "span": 2, "direction": "asc"}, args.corpus_root)
        print(f"Sample: {e['id']}  ({e['starting_pitch']} → {e['ending_pitch']}, {e['num_notes']} notes)")
        print(f"  PNG: {args.corpus_root / e['png_path']}")
        return 0
    if args.sample_variety:
        for ct in CHORD_TYPES:
            e = render_pair({"chord_type": ct, "root": "C", "clef": "treble", "span": 2, "direction": "asc"}, args.corpus_root)
            print(f"{ct:10s} → {e['id']}  ({e['starting_pitch']}→{e['ending_pitch']})")
        e = render_pair({"chord_type": "major", "root": "C", "clef": "treble", "span": 3, "direction": "asc"}, args.corpus_root)
        print(f"{'major 3oct':10s} → {e['id']}  ({e['starting_pitch']}→{e['ending_pitch']}, {e['num_notes']} notes)")
        return 0
    pairs = enumerate_pairs()
    print(f"Generating {len(pairs)} pairs...")
    entries, failed = [], []
    for spec in pairs:
        try:
            entries.append(render_pair(spec, args.corpus_root))
        except Exception as ex:
            failed.append((f"{spec['chord_type']}_{spec['root']}_{spec['clef']}_{spec['span']}", str(ex)[:120]))
    with open(args.corpus_root / "manifest.jsonl", "w") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")
    print(f"Generated {len(entries)}/{len(pairs)}. Manifest written.")
    if failed:
        print(f"FAILED ({len(failed)}):")
        for pid, msg in failed[:20]:
            print(f"  {pid}: {msg}")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
