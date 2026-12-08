"""Generate the layout corpus (#8) — same notes, varied measures-per-system.

Fixed content: a 1-octave major scale up+down (16 quarters = 4 measures of 4/4) at a
clef-appropriate octave. Varied: measures_per_system in {1,2,4} (forced system breaks),
key (12), clef (4). Tests whether re-laying-out the SAME notes changes reading. See SPEC.

Usage: --count | --sample | --full
"""
from __future__ import annotations

import argparse, json, subprocess, sys
from pathlib import Path
import music21

CORPUS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "layout-pairs" / "v0-initial"
KEYS = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
CLEFS = ["treble", "alto", "tenor", "bass"]
MPS = [1, 2, 4]  # measures per system
CLEF_FACTORY = {"treble": music21.clef.TrebleClef, "alto": music21.clef.AltoClef,
                "tenor": music21.clef.TenorClef, "bass": music21.clef.BassClef}
BASE_OCT = {"treble": 4, "alto": 3, "tenor": 3, "bass": 2}
MAJOR_SHARPS = {"C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F#": 6,
                "F": -1, "Bb": -2, "Eb": -3, "Ab": -4, "Db": -5}


def content_pitches(key, clef):
    """1-octave major scale up then down = 16 notes."""
    tonic = music21.pitch.Pitch(f"{key}{BASE_OCT[clef]}")
    sc = music21.scale.MajorScale(tonic)
    up = list(sc.getPitches(tonic, music21.pitch.Pitch(f"{key}{BASE_OCT[clef]+1}")))  # 8 incl both tonics
    down = list(reversed(up))[1:]  # 7, excludes repeated top
    seq = up + down  # 15
    seq.append(tonic)  # pad to 16 (extra tonic)
    return seq


def build_score(key, clef, mps):
    pitches = content_pitches(key, clef)
    sharps = MAJOR_SHARPS[key]
    score = music21.stream.Score(); part = music21.stream.Part()
    for mi in range(4):  # 16 quarters -> 4 measures
        m = music21.stream.Measure(number=mi + 1)
        if mi == 0:
            m.append(CLEF_FACTORY[clef]()); m.append(music21.key.KeySignature(sharps)); m.append(music21.meter.TimeSignature("4/4"))
        elif mi % mps == 0:
            m.insert(0, music21.layout.SystemLayout(isNew=True))  # force new system at system boundaries
        for p in pitches[mi*4:(mi+1)*4]:
            n = music21.note.Note(p); n.duration = music21.duration.Duration(1.0); m.append(n)
        if mi == 3:
            m.rightBarline = music21.bar.Barline(type="final")
        part.append(m)
    score.append(part)
    return score, pitches


def render_pair(spec, root):
    key, clef, mps = spec["key"], spec["clef"], spec["mps"]
    pid = f"layout_{key}_{clef}_mps{mps}"
    score, pitches = build_score(key, clef, mps)
    title = f"Layout — {key} major scale, {clef} clef, {mps} measure(s)/system"
    score.insert(0, music21.metadata.Metadata()); score.metadata.title = title; score.metadata.movementName = title
    out = root / clef; out.mkdir(parents=True, exist_ok=True)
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
    return {"id": pid, "key": key, "clef": clef, "mps": mps, "num_notes": len(pitches),
            "time_signature": "4/4", "key_signature_sharps": MAJOR_SHARPS[key],
            "starting_pitch": pitches[0].nameWithOctave, "ending_pitch": pitches[-1].nameWithOctave,
            "musicxml_path": str(mxl.relative_to(root)), "png_path": str(png.relative_to(root))}


def enumerate_pairs():
    return [{"key": k, "clef": c, "mps": m} for k in KEYS for c in CLEFS for m in MPS]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--count", action="store_true"); g.add_argument("--sample", action="store_true"); g.add_argument("--full", action="store_true")
    ap.add_argument("--corpus-root", type=Path, default=CORPUS_ROOT)
    args = ap.parse_args(); args.corpus_root.mkdir(parents=True, exist_ok=True)
    if args.count:
        print(f"Total pairs: {len(enumerate_pairs())}"); return 0
    if args.sample:
        e = render_pair({"key": "C", "clef": "treble", "mps": 1}, args.corpus_root)
        print(f"Sample: {e['id']}  PNG: {args.corpus_root / e['png_path']}"); return 0
    pairs = enumerate_pairs(); print(f"Generating {len(pairs)} pairs...")
    entries, failed = [], []
    for spec in pairs:
        try:
            entries.append(render_pair(spec, args.corpus_root))
        except Exception as ex:
            failed.append((f"{spec['key']}_{spec['clef']}_mps{spec['mps']}", str(ex)[:120]))
    with open(args.corpus_root / "manifest.jsonl", "w") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")
    print(f"Generated {len(entries)}/{len(pairs)}. Manifest written.")
    if failed:
        print(f"FAILED ({len(failed)}): {failed[:10]}")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
