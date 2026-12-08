"""Generate the interval-broken corpus — scales played in BROKEN (sequential) intervals.

Horizontal counterpart to interval_scale_corpus_v0.py (double-stops). Each scale degree
is followed by the note a fixed diatonic interval above it, walking up/down one octave —
the standard "broken thirds / sixths" exercise. Monophonic, so LEGATO can read it (unlike
the vertical double-stops). See SPEC.md at the corpus root.

Example — C major broken 3rds asc (16 notes):
  C4 E4  D4 F4  E4 G4  F4 A4  G4 B4  A4 C5  B4 D5  C5 E5

Usage:
  python generators/interval_broken_corpus_v0.py --sample          # ONE pair for eyeball
  python generators/interval_broken_corpus_v0.py --sample-variety  # one per interval
  python generators/interval_broken_corpus_v0.py --count
  python generators/interval_broken_corpus_v0.py --full
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import music21

CORPUS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "interval-broken-pairs" / "v0-initial"

KEYS = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
SCALE_TYPES = ["major", "harmonic-minor", "melodic-minor"]
CLEFS = ["treble", "alto", "tenor", "bass"]
DIRECTIONS = ["asc", "desc"]
INTERVALS = [("2nd", 1), ("3rd", 2), ("4th", 3), ("5th", 4), ("6th", 5), ("7th", 6), ("octave", 7)]

TONIC_OCTAVES_PER_CLEF = {"treble": [4, 5], "alto": [3, 4], "tenor": [3, 4], "bass": [2, 3]}
CLEF_FACTORY = {"treble": music21.clef.TrebleClef, "alto": music21.clef.AltoClef,
                "tenor": music21.clef.TenorClef, "bass": music21.clef.BassClef}
MAJOR_KEY_SIG_SHARPS = {"C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F#": 6,
                        "F": -1, "Bb": -2, "Eb": -3, "Ab": -4, "Db": -5}


def get_key_signature_sharps(scale_type, key):
    if scale_type == "major":
        return MAJOR_KEY_SIG_SHARPS[key]
    tonic_pc = music21.pitch.Pitch(f"{key}4").pitchClass
    rel = (tonic_pc + 3) % 12
    pc_to_major = {0: "C", 1: "Db", 2: "D", 3: "Eb", 4: "E", 5: "F",
                   6: "F#", 7: "G", 8: "Ab", 9: "A", 10: "Bb", 11: "B"}
    return MAJOR_KEY_SIG_SHARPS[pc_to_major[rel]]


def two_octave_pitches(scale_type, key, octave, ascending):
    tonic = music21.pitch.Pitch(f"{key}{octave}")
    top = music21.pitch.Pitch(f"{key}{octave + 2}")
    if scale_type == "major":
        scale = music21.scale.MajorScale(tonic)
    elif scale_type == "harmonic-minor":
        scale = music21.scale.HarmonicMinorScale(tonic)
    elif scale_type == "melodic-minor":
        scale = music21.scale.MelodicMinorScale(tonic) if ascending else music21.scale.MinorScale(tonic)
    else:
        raise ValueError(scale_type)
    p = list(scale.getPitches(tonic, top))
    assert len(p) == 15, f"expected 15, got {len(p)} for {scale_type} {key} oct{octave}"
    return p


def build_sequence(scale_type, key, octave, direction, steps):
    """16 notes: each scale degree (one octave) followed by the note `steps` above,
    flattened sequentially. Descending reverses the whole 16-note line."""
    asc = two_octave_pitches(scale_type, key, octave, ascending=True)
    seq = []
    for i in range(8):
        seq.append(asc[i])
        seq.append(asc[i + steps])
    if direction == "desc":
        seq = list(reversed(seq))
    return seq


def build_score(scale_type, key, clef_name, octave, direction, steps):
    seq = build_sequence(scale_type, key, octave, direction, steps)
    sharps = get_key_signature_sharps(scale_type, key)
    score = music21.stream.Score()
    part = music21.stream.Part()
    for mi in range(4):  # 16 quarters -> 4 measures of 4/4
        m = music21.stream.Measure(number=mi + 1)
        if mi == 0:
            m.append(CLEF_FACTORY[clef_name]())
            m.append(music21.key.KeySignature(sharps))
            m.append(music21.meter.TimeSignature("4/4"))
        for p in seq[mi * 4:(mi + 1) * 4]:
            n = music21.note.Note(p)
            n.duration = music21.duration.Duration(1.0)
            m.append(n)
        if mi == 3:
            m.rightBarline = music21.bar.Barline(type="final")
        part.append(m)
    score.append(part)
    return score, seq


def render_pair(spec, corpus_root):
    st, key, clef, octv, direction, iname, steps = (
        spec["scale_type"], spec["key"], spec["clef"], spec["tonic_octave"],
        spec["direction"], spec["interval"], spec["steps"])
    pair_id = f"{st}_{key}_{clef}_oct{octv}_{iname}broken_{direction}"
    score, seq = build_score(st, key, clef, octv, direction, steps)
    title = f"{key} {st} broken {iname}s — {clef} clef, oct{octv}, {direction}"
    score.insert(0, music21.metadata.Metadata())
    score.metadata.title = title
    score.metadata.movementName = title
    out_dir = corpus_root / iname / st / clef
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
        "id": pair_id, "scale_type": st, "key": key, "clef": clef, "tonic_octave": octv,
        "direction": direction, "interval": iname, "num_notes": 16, "time_signature": "4/4",
        "key_signature_sharps": get_key_signature_sharps(st, key),
        "starting_pitch": seq[0].nameWithOctave, "ending_pitch": seq[-1].nameWithOctave,
        "musicxml_path": str(mxl_path.relative_to(corpus_root)),
        "png_path": str(png_path.relative_to(corpus_root)),
    }


def enumerate_pairs():
    out = []
    for iname, steps in INTERVALS:
        for st in SCALE_TYPES:
            for key in KEYS:
                for clef in CLEFS:
                    for octv in TONIC_OCTAVES_PER_CLEF[clef]:
                        for direction in DIRECTIONS:
                            out.append({"scale_type": st, "key": key, "clef": clef, "tonic_octave": octv,
                                        "direction": direction, "interval": iname, "steps": steps})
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
        spec = {"scale_type": "major", "key": "C", "clef": "treble", "tonic_octave": 4,
                "direction": "asc", "interval": "3rd", "steps": 2}
        e = render_pair(spec, args.corpus_root)
        print(f"Sample: {e['id']}  ({e['starting_pitch']} → {e['ending_pitch']})")
        print(f"  PNG: {args.corpus_root / e['png_path']}")
        return 0
    if args.sample_variety:
        for iname, steps in INTERVALS:
            spec = {"scale_type": "major", "key": "C", "clef": "treble", "tonic_octave": 4,
                    "direction": "asc", "interval": iname, "steps": steps}
            e = render_pair(spec, args.corpus_root)
            print(f"{iname:8s} → {e['id']}")
        return 0
    pairs = enumerate_pairs()
    print(f"Generating {len(pairs)} pairs...")
    entries, failed = [], []
    for spec in pairs:
        try:
            entries.append(render_pair(spec, args.corpus_root))
        except Exception as ex:
            failed.append((f"{spec['scale_type']}_{spec['key']}_{spec['clef']}_{spec['interval']}", str(ex)[:120]))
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
