"""Programmatic spot-check of the 1,152-pair synthetic scale corpus.

Verifies each pair's MusicXML matches its manifest metadata:
- Parses with music21
- num_notes matches
- key_signature_sharps matches
- starting_pitch / ending_pitch match
- Pitch sequence is monotonic in the manifest's direction
- Accidentals plausible for declared scale_type (esp. harmonic/melodic minor)

Runs on a stratified sample by default (--sample), or full corpus (--all).
Reports failures, emits a small visual-sample list for the user to eyeball.

Usage:
  python scripts/spot_check_corpus.py                  # 96-pair stratified sample
  python scripts/spot_check_corpus.py --all            # all 1152
  python scripts/spot_check_corpus.py --visual-sample  # also print 12 PNG paths
                                                       # covering failure-prone spots
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import music21

SCALE_PAIRS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "scale-pairs"
DEFAULT_CORPUS = SCALE_PAIRS_ROOT / "v1-1oct-register"

# Set at runtime from --corpus argument
CORPUS_ROOT: Path = DEFAULT_CORPUS
MANIFEST: Path = DEFAULT_CORPUS / "manifest.jsonl"

# music21 Pitch.diatonicNoteNum gives a monotonic int across all pitches.
# We use it for direction monotonicity checks.


def load_manifest() -> list[dict]:
    with open(MANIFEST) as f:
        return [json.loads(line) for line in f if line.strip()]


def parse_pitch(p: str) -> music21.pitch.Pitch:
    """Parse 'C4', 'F#5', 'Bb3', etc. into a music21 Pitch."""
    return music21.pitch.Pitch(p)


def check_pair(entry: dict) -> list[str]:
    """Return a list of failure messages for this entry. Empty = pass."""
    fails: list[str] = []
    mxl_path = CORPUS_ROOT / entry["musicxml_path"]
    png_path = CORPUS_ROOT / entry["png_path"]

    if not mxl_path.exists():
        return [f"MISSING_MXL: {entry['musicxml_path']}"]
    if not png_path.exists():
        fails.append(f"MISSING_PNG: {entry['png_path']}")

    try:
        score = music21.converter.parse(str(mxl_path))
    except Exception as e:
        return [f"PARSE_ERROR: {e}"]

    # Flatten all notes (scales are single-line so this is safe)
    notes = list(score.flatten().notes)
    if not notes:
        return ["NO_NOTES"]

    # num_notes
    if len(notes) != entry["num_notes"]:
        fails.append(
            f"NUM_NOTES: manifest={entry['num_notes']} mxl={len(notes)}"
        )

    # key_signature_sharps
    keysigs = list(score.flatten().getElementsByClass("KeySignature"))
    if keysigs:
        ks = keysigs[0]
        # sharps is signed: + sharps, - flats
        if ks.sharps != entry["key_signature_sharps"]:
            fails.append(
                f"KEY_SIG: manifest={entry['key_signature_sharps']} mxl={ks.sharps}"
            )
    else:
        fails.append("NO_KEYSIG")

    # starting / ending pitch (use nameWithOctave for compare, handle enharmonics)
    expected_start = parse_pitch(entry["starting_pitch"])
    expected_end = parse_pitch(entry["ending_pitch"])
    actual_start = notes[0].pitch
    actual_end = notes[-1].pitch

    if actual_start.midi != expected_start.midi:
        fails.append(
            f"START_PITCH: manifest={entry['starting_pitch']}({expected_start.midi}) "
            f"mxl={actual_start.nameWithOctave}({actual_start.midi})"
        )
    if actual_end.midi != expected_end.midi:
        fails.append(
            f"END_PITCH: manifest={entry['ending_pitch']}({expected_end.midi}) "
            f"mxl={actual_end.nameWithOctave}({actual_end.midi})"
        )

    # Direction monotonicity (use MIDI which is strictly monotonic across enharmonics)
    midis = [n.pitch.midi for n in notes]
    if entry["direction"] == "asc":
        nonmono = sum(1 for a, b in zip(midis, midis[1:]) if b < a)
        if nonmono > 0:
            fails.append(f"DIR_ASC: {nonmono} non-monotonic steps")
    elif entry["direction"] == "desc":
        nonmono = sum(1 for a, b in zip(midis, midis[1:]) if b > a)
        if nonmono > 0:
            fails.append(f"DIR_DESC: {nonmono} non-monotonic steps")

    # Scale-specific accidental sanity for harmonic/melodic minor
    # Harmonic minor: raised 7th. Asc and desc both have raised 7.
    # Melodic minor: asc has raised 6 + raised 7; desc is natural minor (lowered 6 + 7).
    if entry["scale_type"] in ("harmonic-minor", "melodic-minor"):
        # Pitch class of the leading tone (raised 7) = tonic - 1 semitone wrap
        tonic_pc = parse_pitch(entry["key"] + "4").pitchClass
        leading_pc = (tonic_pc - 1) % 12  # raised-7 pitch class
        sixth_pc = (tonic_pc - 3) % 12     # raised-6 pitch class (asc melodic only)

        midi_classes = [m % 12 for m in midis]

        if entry["scale_type"] == "harmonic-minor":
            if leading_pc not in midi_classes:
                fails.append("HARMONIC_MINOR_NO_RAISED_7")
        elif entry["scale_type"] == "melodic-minor":
            if entry["direction"] == "asc":
                if leading_pc not in midi_classes:
                    fails.append("MELODIC_MINOR_ASC_NO_RAISED_7")
                if sixth_pc not in midi_classes:
                    fails.append("MELODIC_MINOR_ASC_NO_RAISED_6")
            else:  # desc — should be natural minor (no raised-7)
                # Check: leading_pc should NOT be a primary scale degree if pure natural
                # (Some generators use the same notes for both asc/desc — flag if so)
                if leading_pc in midi_classes:
                    fails.append("MELODIC_MINOR_DESC_HAS_RAISED_7")

    return fails


def stratified_sample(manifest: list[dict], k_per_cell: int = 1) -> list[dict]:
    """Stratify by (scale_type, clef, octave-axis, direction) and take k per cell.

    Handles both v0 (axis name `octaves`) and v1 (axis name `tonic_octave`).
    """
    octave_field = "tonic_octave" if "tonic_octave" in manifest[0] else "octaves"
    cells: dict[tuple, list[dict]] = defaultdict(list)
    for e in manifest:
        key = (e["scale_type"], e["clef"], e[octave_field], e["direction"])
        cells[key].append(e)
    out: list[dict] = []
    for entries in cells.values():
        # Deterministic: alphabetical-by-id pick
        entries.sort(key=lambda x: x["id"])
        out.extend(entries[:k_per_cell])
    return out


def visual_sample(manifest: list[dict]) -> list[dict]:
    """Hand-picked sample covering interesting cases. v1 version (axis = tonic_octave)."""
    is_v1 = "tonic_octave" in manifest[0]
    if is_v1:
        targets = [
            # All four clefs at their "highest" tonic octave (test ledger-line behavior)
            {"scale_type": "major", "key": "C", "clef": "treble", "tonic_octave": 6, "direction": "asc"},
            {"scale_type": "major", "key": "C", "clef": "alto",   "tonic_octave": 5, "direction": "asc"},
            {"scale_type": "major", "key": "C", "clef": "tenor",  "tonic_octave": 5, "direction": "asc"},
            {"scale_type": "major", "key": "C", "clef": "bass",   "tonic_octave": 4, "direction": "asc"},
            # All four clefs at their lowest tonic octave
            {"scale_type": "major", "key": "C", "clef": "treble", "tonic_octave": 4, "direction": "asc"},
            {"scale_type": "major", "key": "C", "clef": "bass",   "tonic_octave": 2, "direction": "desc"},
            # Harmonic-minor raised-7 accidentals (multiple keys)
            {"scale_type": "harmonic-minor", "key": "A", "clef": "bass", "tonic_octave": 3, "direction": "asc"},
            {"scale_type": "harmonic-minor", "key": "E", "clef": "treble", "tonic_octave": 5, "direction": "asc"},
            # Melodic-minor raised-6+7 asc + classical natural desc
            {"scale_type": "melodic-minor", "key": "A", "clef": "bass", "tonic_octave": 3, "direction": "asc"},
            {"scale_type": "melodic-minor", "key": "A", "clef": "bass", "tonic_octave": 3, "direction": "desc"},
            # A flat-heavy key and a sharp-heavy key
            {"scale_type": "major", "key": "Db", "clef": "treble", "tonic_octave": 5, "direction": "asc"},
            {"scale_type": "major", "key": "F#", "clef": "tenor", "tonic_octave": 4, "direction": "asc"},
        ]
    else:
        # v0 sample (legacy)
        targets = [
            {"scale_type": "major", "key": "C", "clef": "treble", "octaves": 4, "direction": "asc"},
            {"scale_type": "major", "key": "C", "clef": "bass", "octaves": 4, "direction": "asc"},
            {"scale_type": "harmonic-minor", "key": "A", "clef": "bass", "octaves": 2, "direction": "asc"},
            {"scale_type": "melodic-minor", "key": "A", "clef": "bass", "octaves": 2, "direction": "desc"},
        ]
    out = []
    for t in targets:
        for e in manifest:
            if all(e.get(k) == v for k, v in t.items()):
                out.append(e)
                break
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--corpus", type=Path, default=DEFAULT_CORPUS,
                    help="corpus dir containing manifest.jsonl (default v1-1oct-register)")
    ap.add_argument("--all", action="store_true", help="check every pair in the manifest")
    ap.add_argument("--sample", type=int, default=1,
                    help="pairs per stratified cell (default 1)")
    ap.add_argument("--visual-sample", action="store_true",
                    help="also print PNG paths targeting failure-prone spots")
    ap.add_argument("--verbose", action="store_true", help="show every pass too")
    args = ap.parse_args()

    # Re-bind the module-level paths from the corpus argument
    global CORPUS_ROOT, MANIFEST
    CORPUS_ROOT = args.corpus
    MANIFEST = args.corpus / "manifest.jsonl"

    manifest = load_manifest()
    print(f"Manifest: {len(manifest)} pairs")

    if args.all:
        sample = manifest
    else:
        sample = stratified_sample(manifest, k_per_cell=args.sample)
    print(f"Checking: {len(sample)} pairs\n")

    failures: list[tuple[dict, list[str]]] = []
    fail_codes: dict[str, int] = defaultdict(int)

    for entry in sample:
        fails = check_pair(entry)
        if fails:
            failures.append((entry, fails))
            for f in fails:
                code = f.split(":")[0]
                fail_codes[code] += 1
        elif args.verbose:
            print(f"  OK   {entry['id']}")

    print("=" * 72)
    print(f"Result: {len(sample) - len(failures)} pass, {len(failures)} fail")
    if failures:
        print("\nFailure-code histogram:")
        for code, n in sorted(fail_codes.items(), key=lambda kv: -kv[1]):
            print(f"  {n:4d}  {code}")
        print("\nFailures:")
        for entry, fails in failures[:30]:
            print(f"\n  {entry['id']}")
            for f in fails:
                print(f"    - {f}")
        if len(failures) > 30:
            print(f"\n  ... and {len(failures) - 30} more")
    print()

    if args.visual_sample:
        print("=" * 72)
        print("Visual sample (12 PNGs targeting failure-prone spots — eyeball these):")
        for e in visual_sample(manifest):
            print(f"  {CORPUS_ROOT / e['png_path']}")

    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
