"""Generate the rhythm-pairs v0 corpus (factorial design).

Cartesian product of:
- duration (10): whole, half, dotted-half, quarter, dotted-quarter, eighth,
  dotted-eighth, 16th, dotted-16th, 32nd
- time_signature (7): 4/4, 3/4, 2/4, 6/8, 9/8, 12/8, 5/4
- variant (5): pure, with-rests, with-ties-within, with-ties-across,
  with-triplets

= 350 candidate pairs. Filtered for musical validity → typically 150-200 valid.

Held constant: single pitch A3 in bass clef, no key signature, single voice,
single staff. See SPEC at the corpus root.

Usage:
  python generators/rhythm_corpus_v0.py --sample             # 1 baseline pair
  python generators/rhythm_corpus_v0.py --sample-variety     # one per variant (5 PNGs)
  python generators/rhythm_corpus_v0.py --full               # all valid pairs + manifest
  python generators/rhythm_corpus_v0.py --count              # just count valid pairs (no render)
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import music21


CORPUS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "rhythm-pairs" / "v0-initial"
PITCH = "A3"
CLEF = music21.clef.BassClef
KEY_SIG_SHARPS = 0


DURATIONS = [
    ("whole", 4.0),
    ("half", 2.0),
    ("dotted-half", 3.0),
    ("quarter", 1.0),
    ("dotted-quarter", 1.5),
    ("eighth", 0.5),
    ("dotted-eighth", 0.75),
    ("16th", 0.25),
    ("dotted-16th", 0.375),
    ("32nd", 0.125),
]

TIME_SIGNATURES = [
    ("4/4", 4.0),
    ("3/4", 3.0),
    ("2/4", 2.0),
    ("6/8", 3.0),
    ("9/8", 4.5),
    ("12/8", 6.0),
    ("5/4", 5.0),
]

VARIANTS = ["pure", "with-rests", "with-ties-within", "with-ties-across", "with-triplets"]

# Triplet types — only some durations have a standard triplet realization.
TRIPLET_VALID_DURATIONS = {"quarter", "eighth", "16th", "half"}

MAX_MEASURES_PER_PAIR = 4


# ---- Validity / layout -----------------------------------------------------

def compute_layout(duration_ql: float, ts_beats: float) -> tuple[int, int] | None:
    """Find N_measures in [1, 4] giving an integer notes-per-measure and
    a reasonable pair length (target ~6-16 notes). Returns (N, notes_per_pair).

    Requires the duration to fit within a measure cleanly — skips cases where
    a single note would span multiple measures (those require ties and are
    covered by a separate variant if at all).
    """
    dur = Fraction(duration_ql).limit_denominator(1000)
    ts = Fraction(ts_beats).limit_denominator(1000)
    notes_per_measure = ts / dur
    if notes_per_measure.denominator != 1 or notes_per_measure.numerator < 1:
        return None  # duration doesn't fit cleanly within one measure of this TS
    npm = int(notes_per_measure.numerator)
    # Pick N_measures to target ~6-12 notes total (smaller for huge npm values)
    if npm >= 12:
        N = 1
    elif npm >= 6:
        N = 2
    elif npm >= 3:
        N = 3
    else:
        N = 4
    N = min(N, MAX_MEASURES_PER_PAIR)
    return (N, N * npm)


def is_variant_valid(variant: str, duration_name: str, duration_ql: float,
                     ts_beats: float, notes_per_pair: int, n_measures: int) -> bool:
    if variant == "pure":
        return True
    if variant == "with-rests":
        return notes_per_pair >= 2
    if variant == "with-ties-within":
        # Need at least 2 notes that fit in one measure (so we can tie them within the measure)
        notes_per_measure_f = Fraction(ts_beats).limit_denominator(1000) / Fraction(duration_ql).limit_denominator(1000)
        return notes_per_measure_f.denominator == 1 and notes_per_measure_f.numerator >= 2
    if variant == "with-ties-across":
        # Need at least 2 measures
        return n_measures >= 2 and notes_per_pair >= 2
    if variant == "with-triplets":
        if duration_name not in TRIPLET_VALID_DURATIONS:
            return False
        # Triplet groups need 3 triplet-notes per 2 standard-notes,
        # so notes_per_measure must be even
        notes_per_measure_f = Fraction(ts_beats).limit_denominator(1000) / Fraction(duration_ql).limit_denominator(1000)
        if notes_per_measure_f.denominator != 1:
            return False
        return int(notes_per_measure_f.numerator) % 2 == 0 and notes_per_pair >= 3
    return False


# ---- Note / measure builders -----------------------------------------------

def make_note(ql: float) -> music21.note.Note:
    n = music21.note.Note(PITCH)
    n.duration = music21.duration.Duration(ql)
    return n


def make_rest(ql: float) -> music21.note.Rest:
    r = music21.note.Rest()
    r.duration = music21.duration.Duration(ql)
    return r


def make_triplet_note(base_ql: float) -> music21.note.Note:
    """Make a triplet note where 3 of these fit in 2 base_ql."""
    n = music21.note.Note(PITCH)
    d = music21.duration.Duration(base_ql)
    # Build a 3:2 tuplet
    base_type_map = {2.0: "half", 1.0: "quarter", 0.5: "eighth", 0.25: "16th"}
    base_type = base_type_map.get(base_ql, "quarter")
    d.appendTuplet(music21.duration.Tuplet(3, 2, base_type))
    n.duration = d
    return n


def build_pair_score(duration_name: str, duration_ql: float, ts_name: str,
                     ts_beats: float, variant: str, n_measures: int,
                     notes_per_pair: int) -> tuple[music21.stream.Score, int, int]:
    """Build the score for one (duration, ts, variant) pair. Returns
    (score, num_notes, num_rests) where the counts are the ACTUAL count in the
    rendered output (after variant transformations like rests replacing notes)."""

    score = music21.stream.Score()
    part = music21.stream.Part()
    notes_per_measure = notes_per_pair // n_measures

    actual_notes = 0
    actual_rests = 0

    if variant == "with-triplets":
        # Replace standard notes with triplets — 3 triplet-notes per 2 standard-notes' worth.
        # Each "triplet group" takes the space of 2 base notes.
        # Build directly: for each measure, fill with triplets totaling ts_beats.
        # Number of triplet groups per measure = notes_per_measure / 2 (rounded down)
        # Actually: in one measure of ts_beats, we fit ts_beats / duration_ql STANDARD notes.
        # In triplet form, that's (ts_beats / duration_ql / 2) * 3 = (3/2) × standard count.
        # Only valid if standard count per measure is even.
        if notes_per_measure % 2 != 0:
            raise ValueError(f"Triplet variant requires even notes-per-measure, got {notes_per_measure}")
        triplets_per_measure = (notes_per_measure // 2) * 3

        for mi in range(n_measures):
            m = music21.stream.Measure(number=mi + 1)
            if mi == 0:
                m.append(CLEF())
                m.append(music21.key.KeySignature(KEY_SIG_SHARPS))
                m.append(music21.meter.TimeSignature(ts_name))
            for _ in range(triplets_per_measure):
                n = make_triplet_note(duration_ql)
                m.append(n)
                actual_notes += 1
            if mi == n_measures - 1:
                m.rightBarline = music21.bar.Barline(type="final")
            part.append(m)

    elif variant == "with-rests":
        # Alternate note + rest
        # Total events = notes_per_pair. Half are notes, half are rests.
        for mi in range(n_measures):
            m = music21.stream.Measure(number=mi + 1)
            if mi == 0:
                m.append(CLEF())
                m.append(music21.key.KeySignature(KEY_SIG_SHARPS))
                m.append(music21.meter.TimeSignature(ts_name))
            for i in range(notes_per_measure):
                event_idx = mi * notes_per_measure + i
                if event_idx % 2 == 0:
                    m.append(make_note(duration_ql))
                    actual_notes += 1
                else:
                    m.append(make_rest(duration_ql))
                    actual_rests += 1
            if mi == n_measures - 1:
                m.rightBarline = music21.bar.Barline(type="final")
            part.append(m)

    elif variant == "with-ties-within":
        # Pair up notes within each measure with ties: (start, stop), (start, stop), ...
        for mi in range(n_measures):
            m = music21.stream.Measure(number=mi + 1)
            if mi == 0:
                m.append(CLEF())
                m.append(music21.key.KeySignature(KEY_SIG_SHARPS))
                m.append(music21.meter.TimeSignature(ts_name))
            for i in range(notes_per_measure):
                n = make_note(duration_ql)
                if i % 2 == 0:
                    n.tie = music21.tie.Tie("start")
                else:
                    n.tie = music21.tie.Tie("stop")
                m.append(n)
                actual_notes += 1
            if mi == n_measures - 1:
                m.rightBarline = music21.bar.Barline(type="final")
            part.append(m)

    elif variant == "with-ties-across":
        # Last note of each measure tied to first of next measure
        for mi in range(n_measures):
            m = music21.stream.Measure(number=mi + 1)
            if mi == 0:
                m.append(CLEF())
                m.append(music21.key.KeySignature(KEY_SIG_SHARPS))
                m.append(music21.meter.TimeSignature(ts_name))
            for i in range(notes_per_measure):
                n = make_note(duration_ql)
                # First note of measure (except first measure): tie stop
                if i == 0 and mi > 0:
                    n.tie = music21.tie.Tie("stop")
                # Last note of measure (except last measure): tie start
                if i == notes_per_measure - 1 and mi < n_measures - 1:
                    n.tie = music21.tie.Tie("start")
                m.append(n)
                actual_notes += 1
            if mi == n_measures - 1:
                m.rightBarline = music21.bar.Barline(type="final")
            part.append(m)

    else:  # "pure"
        for mi in range(n_measures):
            m = music21.stream.Measure(number=mi + 1)
            if mi == 0:
                m.append(CLEF())
                m.append(music21.key.KeySignature(KEY_SIG_SHARPS))
                m.append(music21.meter.TimeSignature(ts_name))
            for _ in range(notes_per_measure):
                m.append(make_note(duration_ql))
                actual_notes += 1
            if mi == n_measures - 1:
                m.rightBarline = music21.bar.Barline(type="final")
            part.append(m)

    score.append(part)
    title = f"{duration_name} {variant} ({ts_name})"
    score.insert(0, music21.metadata.Metadata())
    score.metadata.title = title
    score.metadata.movementName = title

    return score, actual_notes, actual_rests


def enumerate_valid_pairs() -> list[dict]:
    """Cartesian product → filter for validity → list of pair specs."""
    pairs = []
    for duration_name, duration_ql in DURATIONS:
        for ts_name, ts_beats in TIME_SIGNATURES:
            layout = compute_layout(duration_ql, ts_beats)
            if layout is None:
                continue
            n_measures, notes_per_pair = layout
            for variant in VARIANTS:
                if not is_variant_valid(variant, duration_name, duration_ql,
                                        ts_beats, notes_per_pair, n_measures):
                    continue
                pair_id = f"{duration_name}_{ts_name.replace('/', '_')}_{variant}"
                pairs.append({
                    "id": pair_id,
                    "duration": duration_name,
                    "duration_ql": duration_ql,
                    "time_signature": ts_name,
                    "ts_beats": ts_beats,
                    "variant": variant,
                    "n_measures": n_measures,
                    "notes_per_pair": notes_per_pair,
                })
    return pairs


def render_pair(spec: dict, corpus_root: Path) -> dict:
    """Render one pair to MXL + PNG. Returns manifest entry."""
    duration_name = spec["duration"]
    duration_ql = spec["duration_ql"]
    ts_name = spec["time_signature"]
    ts_beats = spec["ts_beats"]
    variant = spec["variant"]
    n_measures = spec["n_measures"]
    notes_per_pair = spec["notes_per_pair"]

    score, num_notes, num_rests = build_pair_score(
        duration_name, duration_ql, ts_name, ts_beats, variant, n_measures, notes_per_pair
    )

    out_dir = corpus_root / variant
    out_dir.mkdir(parents=True, exist_ok=True)
    pair_id = spec["id"]
    mxl_path = out_dir / f"{pair_id}.musicxml"
    png_path = out_dir / f"{pair_id}.png"

    score.write("musicxml", fp=str(mxl_path))

    subprocess.run(
        ["mscore", "-o", str(png_path), str(mxl_path)],
        capture_output=True, text=True, timeout=60,
    )
    if not png_path.exists():
        candidates = sorted(out_dir.glob(f"{png_path.stem}-*.png"))
        if candidates:
            candidates[0].rename(png_path)
            for c in candidates[1:]:
                c.unlink()
    if not png_path.exists():
        raise RuntimeError(f"mscore did not produce PNG for {pair_id}")

    return {
        "id": pair_id,
        "duration": duration_name,
        "duration_ql": duration_ql,
        "time_signature": ts_name,
        "ts_beats": ts_beats,
        "variant": variant,
        "pitch": PITCH,
        "clef": "bass",
        "key_signature_sharps": KEY_SIG_SHARPS,
        "num_notes": num_notes,
        "num_rests": num_rests,
        "num_measures": n_measures,
        "musicxml_path": str(mxl_path.relative_to(corpus_root)),
        "png_path": str(png_path.relative_to(corpus_root)),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--sample", action="store_true", help="render the baseline sample (quarter_4_4_pure)")
    g.add_argument("--sample-variety", action="store_true", help="render one per variant for eyeball")
    g.add_argument("--full", action="store_true", help="render all valid pairs + manifest")
    g.add_argument("--count", action="store_true", help="just count valid pairs (no render)")
    ap.add_argument("--corpus-root", type=Path, default=CORPUS_ROOT)
    args = ap.parse_args()

    args.corpus_root.mkdir(parents=True, exist_ok=True)
    valid_pairs = enumerate_valid_pairs()

    if args.count:
        # Count breakdown
        print(f"Total cartesian: {len(DURATIONS) * len(TIME_SIGNATURES) * len(VARIANTS)}")
        print(f"Valid after filtering: {len(valid_pairs)}")
        from collections import Counter
        print()
        print("By duration:")
        for k, v in sorted(Counter(p["duration"] for p in valid_pairs).items()):
            print(f"  {k:20s} {v:3d}")
        print()
        print("By time_signature:")
        for k, v in sorted(Counter(p["time_signature"] for p in valid_pairs).items()):
            print(f"  {k:20s} {v:3d}")
        print()
        print("By variant:")
        for k, v in sorted(Counter(p["variant"] for p in valid_pairs).items()):
            print(f"  {k:20s} {v:3d}")
        return 0

    if args.sample:
        spec = next(p for p in valid_pairs if p["id"] == "quarter_4_4_pure")
        entry = render_pair(spec, args.corpus_root)
        print(f"Sample: {entry['id']}")
        print(f"  PNG: {args.corpus_root / entry['png_path']}")
        return 0

    if args.sample_variety:
        # Pick one valid pair per variant
        seen = set()
        for spec in valid_pairs:
            if spec["variant"] in seen:
                continue
            entry = render_pair(spec, args.corpus_root)
            print(f"{entry['variant']:25s} → {entry['id']}")
            seen.add(spec["variant"])
            if len(seen) == len(VARIANTS):
                break
        return 0

    # Full generation
    print(f"Generating {len(valid_pairs)} pairs...")
    entries = []
    failed = []
    for spec in valid_pairs:
        try:
            entry = render_pair(spec, args.corpus_root)
            entries.append(entry)
        except Exception as e:
            failed.append((spec["id"], str(e)[:140]))

    manifest_path = args.corpus_root / "manifest.jsonl"
    with open(manifest_path, "w") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")
    print(f"Generated {len(entries)}/{len(valid_pairs)}. Manifest at {manifest_path}")
    if failed:
        print(f"\nFAILED ({len(failed)}):")
        for pid, msg in failed[:20]:
            print(f"  {pid}: {msg}")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
