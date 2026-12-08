"""Generate the polyphony corpus (#9) — two independent voices on one staff.

Two melodic lines on a single staff, rhythmically aligned (both quarter notes) so each
beat is a clean 2-note event — the dyad-aware metric then measures "did the engine read
both voices at each time-point." Independent pitch motion (contrary or parallel).
8 beats (2 measures of 4/4). See SPEC. Scored with the dyad-aware metric.

Usage: --count | --sample | --full
"""
from __future__ import annotations

import argparse, json, subprocess, sys
from pathlib import Path
import music21

CORPUS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "polyphony-pairs" / "v0-initial"
KEYS = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
CLEFS = ["treble", "alto", "tenor", "bass"]
MOTIONS = ["contrary", "parallel"]
CLEF_FACTORY = {"treble": music21.clef.TrebleClef, "alto": music21.clef.AltoClef,
                "tenor": music21.clef.TenorClef, "bass": music21.clef.BassClef}
BASE_OCT = {"treble": 4, "alto": 3, "tenor": 3, "bass": 2}
MAJOR_SHARPS = {"C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F#": 6,
                "F": -1, "Bb": -2, "Eb": -3, "Ab": -4, "Db": -5}


def octave_scale(key, octave):
    t = music21.pitch.Pitch(f"{key}{octave}")
    return list(music21.scale.MajorScale(t).getPitches(t, music21.pitch.Pitch(f"{key}{octave+1}")))  # 8


def build_voices(key, clef, motion):
    base = BASE_OCT[clef]
    upper = octave_scale(key, base + 1)        # ascending, higher register
    lower_up = octave_scale(key, base)         # ascending, lower register
    if motion == "contrary":
        lower = list(reversed(lower_up))        # descending against ascending upper
    else:  # parallel: both ascend (octave apart)
        lower = lower_up
    return upper, lower


def build_score(key, clef, motion):
    upper, lower = build_voices(key, clef, motion)
    sharps = MAJOR_SHARPS[key]
    score = music21.stream.Score(); part = music21.stream.Part()
    for mi in range(2):
        m = music21.stream.Measure(number=mi + 1)
        if mi == 0:
            m.append(CLEF_FACTORY[clef]()); m.append(music21.key.KeySignature(sharps)); m.append(music21.meter.TimeSignature("4/4"))
        v1 = music21.stream.Voice(id="1"); v2 = music21.stream.Voice(id="2")
        for p in upper[mi*4:(mi+1)*4]:
            n = music21.note.Note(p); n.duration = music21.duration.Duration(1.0); v1.append(n)
        for p in lower[mi*4:(mi+1)*4]:
            n = music21.note.Note(p); n.duration = music21.duration.Duration(1.0); v2.append(n)
        m.insert(0, v1); m.insert(0, v2)
        if mi == 1:
            m.rightBarline = music21.bar.Barline(type="final")
        part.append(m)
    score.append(part)
    return score, upper, lower


def render_pair(spec, root):
    key, clef, motion = spec["key"], spec["clef"], spec["motion"]
    pid = f"poly_{key}_{clef}_{motion}"
    score, upper, lower = build_score(key, clef, motion)
    title = f"{key} major — 2 voices ({motion}), {clef} clef"
    score.insert(0, music21.metadata.Metadata()); score.metadata.title = title; score.metadata.movementName = title
    out = root / motion / clef; out.mkdir(parents=True, exist_ok=True)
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
    return {"id": pid, "key": key, "clef": clef, "motion": motion, "voices": 2,
            "num_notes": 16, "time_signature": "4/4", "key_signature_sharps": MAJOR_SHARPS[key],
            "musicxml_path": str(mxl.relative_to(root)), "png_path": str(png.relative_to(root))}


def enumerate_pairs():
    return [{"key": k, "clef": c, "motion": m} for k in KEYS for c in CLEFS for m in MOTIONS]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--count", action="store_true"); g.add_argument("--sample", action="store_true"); g.add_argument("--full", action="store_true")
    ap.add_argument("--corpus-root", type=Path, default=CORPUS_ROOT)
    args = ap.parse_args(); args.corpus_root.mkdir(parents=True, exist_ok=True)
    if args.count:
        print(f"Total pairs: {len(enumerate_pairs())}"); return 0
    if args.sample:
        e = render_pair({"key": "C", "clef": "treble", "motion": "contrary"}, args.corpus_root)
        print(f"Sample: {e['id']}  PNG: {args.corpus_root / e['png_path']}"); return 0
    pairs = enumerate_pairs(); print(f"Generating {len(pairs)} pairs...")
    entries, failed = [], []
    for spec in pairs:
        try:
            entries.append(render_pair(spec, args.corpus_root))
        except Exception as ex:
            failed.append((f"{spec['key']}_{spec['clef']}_{spec['motion']}", str(ex)[:120]))
    with open(args.corpus_root / "manifest.jsonl", "w") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")
    print(f"Generated {len(entries)}/{len(pairs)}. Manifest written.")
    if failed:
        print(f"FAILED ({len(failed)}): {failed[:10]}")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
