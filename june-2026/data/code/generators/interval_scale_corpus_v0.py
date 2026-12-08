"""Generate the interval-scale corpus — scales played in DOUBLE-STOP intervals.

Mirrors scale-pairs v1 (clef x key x scale_type x tonic_octave x direction) but
each scale degree is a VERTICAL DYAD: the degree sounded together with the note a
fixed diatonic interval above it, walking up (or down) one octave. This is the
standard double-stop scale exercise (scale in 3rds / 6ths / octaves...).

Example — C major in 3rds, ascending (8 dyads):
  [C4+E4] [D4+F4] [E4+G4] [F4+A4] [G4+B4] [A4+C5] [B4+D5] [C5+E5]

(BROKEN/sequential intervals are a separate axis, generated elsewhere.)

Interval is the NEW axis on top of the v1 scale axes. See SPEC.md at the corpus root.

Usage:
  python generators/interval_scale_corpus_v0.py --sample        # ONE pair for eyeball
  python generators/interval_scale_corpus_v0.py --sample-variety # one per interval
  python generators/interval_scale_corpus_v0.py --count
  python generators/interval_scale_corpus_v0.py --full
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import music21

CORPUS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "interval-scale-pairs" / "v0-initial"

KEYS = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
SCALE_TYPES = ["major", "harmonic-minor", "melodic-minor"]
CLEFS = ["treble", "alto", "tenor", "bass"]
DIRECTIONS = ["asc", "desc"]
# Interval = number of diatonic scale-steps between the paired notes.
INTERVALS = [("3rd", 2), ("4th", 3), ("5th", 4), ("6th", 5), ("octave", 7)]

TONIC_OCTAVES_PER_CLEF = {
    "treble": [4, 5], "alto": [3, 4], "tenor": [3, 4], "bass": [2, 3],
}
CLEF_FACTORY = {
    "treble": music21.clef.TrebleClef, "alto": music21.clef.AltoClef,
    "tenor": music21.clef.TenorClef, "bass": music21.clef.BassClef,
}
MAJOR_KEY_SIG_SHARPS = {
    "C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F#": 6,
    "F": -1, "Bb": -2, "Eb": -3, "Ab": -4, "Db": -5,
}


def get_key_signature_sharps(scale_type: str, key: str) -> int:
    if scale_type == "major":
        return MAJOR_KEY_SIG_SHARPS[key]
    tonic_pc = music21.pitch.Pitch(f"{key}4").pitchClass
    rel_major_pc = (tonic_pc + 3) % 12
    pc_to_major = {0: "C", 1: "Db", 2: "D", 3: "Eb", 4: "E", 5: "F",
                   6: "F#", 7: "G", 8: "Ab", 9: "A", 10: "Bb", 11: "B"}
    return MAJOR_KEY_SIG_SHARPS[pc_to_major[rel_major_pc]]


def two_octave_pitches(scale_type: str, key: str, octave: int, ascending: bool) -> list[music21.pitch.Pitch]:
    """15 diatonic pitches spanning two octaves from the tonic.

    Minor handling mirrors v1: harmonic-minor raises 7 both directions; melodic-minor
    raises 6+7 ascending, natural minor descending (classical convention).
    """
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
    pitches = list(scale.getPitches(tonic, top))
    assert len(pitches) == 15, f"expected 15, got {len(pitches)} for {scale_type} {key} oct{octave}"
    return pitches


def build_dyads(scale_type: str, key: str, octave: int, direction: str,
                steps: int) -> list[tuple[music21.pitch.Pitch, music21.pitch.Pitch]]:
    """8 double-stop dyads: each scale degree (tonic..tonic, one octave) paired
    with the note `steps` diatonic steps above. Descending reverses the dyad order."""
    asc = two_octave_pitches(scale_type, key, octave, ascending=True)
    dyads = [(asc[i], asc[i + steps]) for i in range(8)]
    if direction == "desc":
        dyads = list(reversed(dyads))
    return dyads


def build_score(scale_type, key, clef_name, octave, direction, steps):
    dyads = build_dyads(scale_type, key, octave, direction, steps)
    sharps = get_key_signature_sharps(scale_type, key)
    score = music21.stream.Score()
    part = music21.stream.Part()
    # 8 quarter-note dyads → 2 measures of 4/4
    for mi in range(2):
        m = music21.stream.Measure(number=mi + 1)
        if mi == 0:
            m.append(CLEF_FACTORY[clef_name]())
            m.append(music21.key.KeySignature(sharps))
            m.append(music21.meter.TimeSignature("4/4"))
        for lower, upper in dyads[mi * 4:(mi + 1) * 4]:
            c = music21.chord.Chord([lower, upper])
            c.duration = music21.duration.Duration(1.0)
            m.append(c)
        if mi == 1:
            m.rightBarline = music21.bar.Barline(type="final")
        part.append(m)
    score.append(part)
    return score, dyads


def render_pair(spec, corpus_root):
    st, key, clef, octv, direction, interval_name, steps = (
        spec["scale_type"], spec["key"], spec["clef"], spec["tonic_octave"],
        spec["direction"], spec["interval"], spec["steps"])
    pair_id = f"{st}_{key}_{clef}_oct{octv}_{interval_name}_{direction}"
    score, dyads = build_score(st, key, clef, octv, direction, steps)
    title = f"{key} {st} in {interval_name}s — {clef} clef, oct{octv}, {direction}"
    score.insert(0, music21.metadata.Metadata())
    score.metadata.title = title
    score.metadata.movementName = title

    out_dir = corpus_root / interval_name / st / clef
    out_dir.mkdir(parents=True, exist_ok=True)
    mxl_path = out_dir / f"{pair_id}.musicxml"
    png_path = out_dir / f"{pair_id}.png"
    score.write("musicxml", fp=str(mxl_path))
    subprocess.run(["mscore", "-o", str(png_path), str(mxl_path)],
                   capture_output=True, text=True, timeout=60)
    if not png_path.exists():
        cands = sorted(out_dir.glob(f"{png_path.stem}-*.png"))
        if cands:
            cands[0].rename(png_path)
            for c in cands[1:]:
                c.unlink()
    if not png_path.exists():
        raise RuntimeError(f"mscore produced no PNG for {pair_id}")
    return {
        "id": pair_id, "scale_type": st, "key": key, "clef": clef,
        "tonic_octave": octv, "direction": direction, "interval": interval_name,
        "num_dyads": 8, "num_notes": 16, "time_signature": "4/4",
        "key_signature_sharps": get_key_signature_sharps(st, key),
        "starting_dyad": f"{dyads[0][0].nameWithOctave}+{dyads[0][1].nameWithOctave}",
        "ending_dyad": f"{dyads[-1][0].nameWithOctave}+{dyads[-1][1].nameWithOctave}",
        "musicxml_path": str(mxl_path.relative_to(corpus_root)),
        "png_path": str(png_path.relative_to(corpus_root)),
    }


def enumerate_pairs():
    out = []
    for interval_name, steps in INTERVALS:
        for st in SCALE_TYPES:
            for key in KEYS:
                for clef in CLEFS:
                    for octv in TONIC_OCTAVES_PER_CLEF[clef]:
                        for direction in DIRECTIONS:
                            out.append({"scale_type": st, "key": key, "clef": clef,
                                        "tonic_octave": octv, "direction": direction,
                                        "interval": interval_name, "steps": steps})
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
        print(f"  intervals={len(INTERVALS)} scale_types={len(SCALE_TYPES)} keys={len(KEYS)} "
              f"clefs={len(CLEFS)} octaves≈2 directions={len(DIRECTIONS)}")
        return 0

    if args.sample:
        spec = {"scale_type": "major", "key": "C", "clef": "treble", "tonic_octave": 4,
                "direction": "asc", "interval": "3rd", "steps": 2}
        entry = render_pair(spec, args.corpus_root)
        print(f"Sample: {entry['id']}  ({entry['starting_dyad']} → {entry['ending_dyad']})")
        print(f"  PNG: {args.corpus_root / entry['png_path']}")
        return 0

    if args.sample_variety:
        for interval_name, steps in INTERVALS:
            spec = {"scale_type": "major", "key": "C", "clef": "treble", "tonic_octave": 4,
                    "direction": "asc", "interval": interval_name, "steps": steps}
            entry = render_pair(spec, args.corpus_root)
            print(f"{interval_name:8s} → {entry['id']}  ({entry['starting_dyad']} → {entry['ending_dyad']})")
        return 0

    pairs = enumerate_pairs()
    print(f"Generating {len(pairs)} pairs...")
    entries, failed = [], []
    for spec in pairs:
        try:
            entries.append(render_pair(spec, args.corpus_root))
        except Exception as e:
            failed.append((f"{spec['scale_type']}_{spec['key']}_{spec['clef']}_{spec['interval']}", str(e)[:120]))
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
