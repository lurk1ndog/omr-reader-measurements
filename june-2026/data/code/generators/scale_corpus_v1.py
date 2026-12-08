"""Generate the scale-pairs v1 corpus.

Design:
- 1-octave scales only (8 notes each)
- 4/4 time signature throughout (2 measures per pair, all quarter notes)
- Axes varied: scale_type (3) × key (12) × clef (4) × register (3) × direction (2)
- Total: 864 (PNG, MusicXML) pairs

--sample produces ONE pair (major_C_treble_mid_asc) to check by eye
BEFORE the full generation. Full corpus only generated with --full.

Usage:
  python generators/scale_corpus_v1.py --sample   # render one pair for eyeball
  python generators/scale_corpus_v1.py --full     # render all 864 pairs + manifest
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import music21


CORPUS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "scale-pairs" / "v1-1oct-register"

KEYS = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
SCALE_TYPES = ["major", "harmonic-minor", "melodic-minor"]
CLEFS = ["treble", "alto", "tenor", "bass"]
DIRECTIONS = ["asc", "desc"]

# `tonic_octave` is the formal axis (Scientific Pitch Notation / MIDI octave;
# C4 = middle C). The values per clef are picked so the resulting 1-octave
# scales sit on or near each clef's natural staff range — minimal ledger lines.
TONIC_OCTAVES_PER_CLEF = {
    "treble": [4, 5, 6],
    "alto":   [3, 4, 5],
    "tenor":  [3, 4, 5],
    "bass":   [2, 3, 4],
}

CLEF_FACTORY = {
    "treble": music21.clef.TrebleClef,
    "alto":   music21.clef.AltoClef,
    "tenor":  music21.clef.TenorClef,
    "bass":   music21.clef.BassClef,
}

# Number of sharps in the key signature for each tonic (major key reference).
# Negative = flats. For minor scales, music21 derives the key sig from the
# relative-major convention, but we apply this manually via KeySignature.
MAJOR_KEY_SIG_SHARPS = {
    "C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F#": 6,
    "F": -1, "Bb": -2, "Eb": -3, "Ab": -4, "Db": -5,
}


def get_key_signature_sharps(scale_type: str, key: str) -> int:
    """Return signed sharp count for the key signature on the staff.

    For minor scales we write the key signature of the RELATIVE major
    (standard practice — accidentals like raised-7 are written inline).
    Relative major of C minor = Eb (3 flats), etc.
    """
    if scale_type == "major":
        return MAJOR_KEY_SIG_SHARPS[key]
    # Minor: relative major is up a minor third (3 semitones)
    tonic_pc = music21.pitch.Pitch(f"{key}4").pitchClass
    rel_major_pc = (tonic_pc + 3) % 12
    # Map pitch class to canonical major-key name
    # Choose spelling that minimizes accidentals
    pc_to_major = {
        0: "C", 1: "Db", 2: "D", 3: "Eb", 4: "E", 5: "F",
        6: "F#", 7: "G", 8: "Ab", 9: "A", 10: "Bb", 11: "B",
    }
    rel_major_name = pc_to_major[rel_major_pc]
    return MAJOR_KEY_SIG_SHARPS[rel_major_name]


def build_scale_pitches(scale_type: str, key: str, octave: int, direction: str) -> list[music21.pitch.Pitch]:
    """Return 8 correctly-spelled music21 Pitch objects for one 1-octave scale.

    Conventions:
    - major: standard W-W-H-W-W-W-H
    - harmonic-minor: natural minor with raised 7 (asc AND desc)
    - melodic-minor: asc raises 6+7; desc reverts to natural minor (lowered 6+7) — strict classical convention
    """
    tonic = music21.pitch.Pitch(f"{key}{octave}")

    if scale_type == "major":
        scale = music21.scale.MajorScale(tonic)
        pitches_asc = scale.getPitches(tonic, music21.pitch.Pitch(f"{key}{octave + 1}"))
    elif scale_type == "harmonic-minor":
        scale = music21.scale.HarmonicMinorScale(tonic)
        pitches_asc = scale.getPitches(tonic, music21.pitch.Pitch(f"{key}{octave + 1}"))
    elif scale_type == "melodic-minor":
        # Classical convention: ascending = raised 6 + raised 7;
        # descending = natural minor (lowered 6 + 7).
        if direction == "asc":
            scale = music21.scale.MelodicMinorScale(tonic)
        else:
            scale = music21.scale.MinorScale(tonic)
        pitches_asc = scale.getPitches(tonic, music21.pitch.Pitch(f"{key}{octave + 1}"))
    else:
        raise ValueError(f"unknown scale_type: {scale_type}")

    pitches_asc = list(pitches_asc)
    assert len(pitches_asc) == 8, f"expected 8 pitches, got {len(pitches_asc)} for {scale_type} {key} octave {octave}"

    if direction == "desc":
        return list(reversed(pitches_asc))
    return pitches_asc


def make_pair_id(scale_type: str, key: str, clef: str, tonic_octave: int, direction: str) -> str:
    return f"{scale_type}_{key}_{clef}_oct{tonic_octave}_{direction}"


def build_score(scale_type: str, key: str, clef_name: str, tonic_octave: int, direction: str) -> tuple[music21.stream.Score, list[music21.pitch.Pitch]]:
    """Build a complete music21 Score for one scale pair. Returns (score, pitches)."""
    pitches = build_scale_pitches(scale_type, key, tonic_octave, direction)
    sharps = get_key_signature_sharps(scale_type, key)

    score = music21.stream.Score()
    part = music21.stream.Part()

    # Measure 1
    m1 = music21.stream.Measure(number=1)
    m1.append(CLEF_FACTORY[clef_name]())
    m1.append(music21.key.KeySignature(sharps))
    m1.append(music21.meter.TimeSignature("4/4"))
    for p in pitches[:4]:
        n = music21.note.Note(p)
        n.duration = music21.duration.Duration(1.0)  # quarter
        m1.append(n)
    part.append(m1)

    # Measure 2 — ends with a final barline (thin + thick) per standard
    # teacher-notation convention for end of exercise.
    m2 = music21.stream.Measure(number=2)
    for p in pitches[4:]:
        n = music21.note.Note(p)
        n.duration = music21.duration.Duration(1.0)  # quarter
        m2.append(n)
    m2.rightBarline = music21.bar.Barline(type="final")
    part.append(m2)

    score.append(part)
    return score, pitches


def render_pair(scale_type: str, key: str, clef_name: str, tonic_octave: int, direction: str,
                corpus_root: Path) -> dict:
    """Write MusicXML + render PNG for one pair. Return manifest entry."""
    pair_id = make_pair_id(scale_type, key, clef_name, tonic_octave, direction)
    score, pitches = build_score(scale_type, key, clef_name, tonic_octave, direction)

    # Title for human inspection of the rendered PNG
    title = f"{key} {scale_type} — {clef_name} clef, tonic octave {tonic_octave}, {direction}"
    score.insert(0, music21.metadata.Metadata())
    score.metadata.title = title
    score.metadata.movementName = title

    out_dir = corpus_root / scale_type / clef_name / f"oct{tonic_octave}"
    out_dir.mkdir(parents=True, exist_ok=True)
    mxl_path = out_dir / f"{key}-{scale_type}-oct{tonic_octave}-{direction}.musicxml"
    png_path = out_dir / f"{key}-{scale_type}-oct{tonic_octave}-{direction}.png"

    score.write("musicxml", fp=str(mxl_path))

    # Render PNG via MuseScore CLI
    result = subprocess.run(
        ["mscore", "-o", str(png_path), str(mxl_path)],
        capture_output=True, text=True, timeout=60,
    )
    # mscore appends page numbers for multi-page outputs (file-1.png).
    # Detect and rename to the canonical path.
    if not png_path.exists():
        candidates = sorted(out_dir.glob(f"{png_path.stem}-*.png"))
        if candidates:
            # Use the first page (these pairs are all single-system, single-page)
            candidates[0].rename(png_path)
            # Clean up any additional pages
            for c in candidates[1:]:
                c.unlink()

    if not png_path.exists():
        raise RuntimeError(f"mscore did not produce PNG for {pair_id}\nstdout: {result.stdout}\nstderr: {result.stderr}")

    # Manifest entry — `tonic_octave` is the formal axis name (SPN / MIDI octave)
    return {
        "id": pair_id,
        "scale_type": scale_type,
        "key": key,
        "clef": clef_name,
        "tonic_octave": tonic_octave,
        "direction": direction,
        "num_notes": 8,
        "time_signature": "4/4",
        "key_signature_sharps": get_key_signature_sharps(scale_type, key),
        "starting_pitch": pitches[0].nameWithOctave,
        "ending_pitch": pitches[-1].nameWithOctave,
        "musicxml_path": str(mxl_path.relative_to(corpus_root)),
        "png_path": str(png_path.relative_to(corpus_root)),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--sample", action="store_true",
                   help="render one pair (major_C_treble_mid_asc) for a check by eye")
    g.add_argument("--full", action="store_true",
                   help="render all 864 pairs + manifest.jsonl")
    ap.add_argument("--corpus-root", type=Path, default=CORPUS_ROOT)
    args = ap.parse_args()

    args.corpus_root.mkdir(parents=True, exist_ok=True)

    if args.sample:
        print("Rendering sample pair: major_C_treble_oct5_asc")
        entry = render_pair("major", "C", "treble", 5, "asc", args.corpus_root)
        print(f"  PNG  : {args.corpus_root / entry['png_path']}")
        print(f"  MXL  : {args.corpus_root / entry['musicxml_path']}")
        print(f"  manifest entry: {json.dumps(entry, indent=2)}")
        print()
        print("Open the PNG and confirm: 'Would a teacher recognize this as a normal C major scale exercise?'")
        return 0

    # Full generation
    manifest_path = args.corpus_root / "manifest.jsonl"
    entries = []
    n_done = 0
    n_total = sum(
        len(SCALE_TYPES) * len(KEYS) * len(TONIC_OCTAVES_PER_CLEF[c]) * len(DIRECTIONS)
        for c in CLEFS
    )
    print(f"Generating {n_total} pairs at {args.corpus_root}")

    for scale_type in SCALE_TYPES:
        for key in KEYS:
            for clef in CLEFS:
                for tonic_octave in TONIC_OCTAVES_PER_CLEF[clef]:
                    for direction in DIRECTIONS:
                        try:
                            entry = render_pair(scale_type, key, clef, tonic_octave, direction, args.corpus_root)
                            entries.append(entry)
                            n_done += 1
                            if n_done % 50 == 0:
                                print(f"  [{n_done}/{n_total}] {entry['id']}")
                        except Exception as e:
                            print(f"  FAIL {scale_type}_{key}_{clef}_oct{tonic_octave}_{direction}: {e}", file=sys.stderr)

    with open(manifest_path, "w") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")
    print(f"\nDone: {len(entries)}/{n_total} pairs written. Manifest at {manifest_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
