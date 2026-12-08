"""Generate the articulation corpus (#6).

Base scale = the cell both engines read 100%: C-major-type ascending 1-octave scale in
BASS clef, tonic octave 2 (8 quarter notes). One articulation type per image, applied to
every note, across a few clean bass-clef keys. Note-reading is pinned at ceiling so the
symbol scorer measures only articulation reading. See SPEC.

Usage: --count | --sample | --full
"""
from __future__ import annotations

import argparse, json, subprocess, sys
from pathlib import Path
import music21

CORPUS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "articulation-pairs" / "v0-initial"
KEYS = ["C", "D", "E", "F", "G", "A", "Bb"]   # bass-clef oct2 major, simple/clean
ARTICULATIONS = {
    "staccato": music21.articulations.Staccato,
    "accent": music21.articulations.Accent,
    "tenuto": music21.articulations.Tenuto,
    "marcato": music21.articulations.StrongAccent,
}
MAJOR_SHARPS = {"C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F#": 6,
                "F": -1, "Bb": -2, "Eb": -3, "Ab": -4, "Db": -5}


def octave_scale(key, octave=2):
    t = music21.pitch.Pitch(f"{key}{octave}")
    return list(music21.scale.MajorScale(t).getPitches(t, music21.pitch.Pitch(f"{key}{octave+1}")))  # 8


def build_score(key, artic):
    pitches = octave_scale(key, 2)
    sharps = MAJOR_SHARPS[key]
    score = music21.stream.Score(); part = music21.stream.Part()
    for mi in range(2):
        m = music21.stream.Measure(number=mi + 1)
        if mi == 0:
            m.append(music21.clef.BassClef()); m.append(music21.key.KeySignature(sharps)); m.append(music21.meter.TimeSignature("4/4"))
        for p in pitches[mi*4:(mi+1)*4]:
            n = music21.note.Note(p); n.duration = music21.duration.Duration(1.0)
            n.articulations.append(ARTICULATIONS[artic]())
            m.append(n)
        if mi == 1:
            m.rightBarline = music21.bar.Barline(type="final")
        part.append(m)
    score.append(part)
    return score, pitches


def render_pair(spec, root):
    key, artic = spec["key"], spec["articulation"]
    pid = f"{artic}_{key}_bass"
    score, pitches = build_score(key, artic)
    title = f"{key} major scale, all {artic} — bass clef"
    score.insert(0, music21.metadata.Metadata()); score.metadata.title = title; score.metadata.movementName = title
    out = root / artic; out.mkdir(parents=True, exist_ok=True)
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
    return {"id": pid, "articulation": artic, "key": key, "clef": "bass",
            "num_notes": 8, "n_articulated": 8, "time_signature": "4/4",
            "musicxml_path": str(mxl.relative_to(root)), "png_path": str(png.relative_to(root))}


def enumerate_pairs():
    return [{"key": k, "articulation": a} for a in ARTICULATIONS for k in KEYS]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--count", action="store_true"); g.add_argument("--sample", action="store_true"); g.add_argument("--full", action="store_true")
    ap.add_argument("--corpus-root", type=Path, default=CORPUS_ROOT)
    args = ap.parse_args(); args.corpus_root.mkdir(parents=True, exist_ok=True)
    if args.count:
        print(f"Total pairs: {len(enumerate_pairs())}"); return 0
    if args.sample:
        e = render_pair({"key": "C", "articulation": "staccato"}, args.corpus_root)
        print(f"Sample: {e['id']}  PNG: {args.corpus_root / e['png_path']}"); return 0
    pairs = enumerate_pairs(); print(f"Generating {len(pairs)} pairs...")
    entries, failed = [], []
    for spec in pairs:
        try:
            entries.append(render_pair(spec, args.corpus_root))
        except Exception as ex:
            failed.append((f"{spec['articulation']}_{spec['key']}", str(ex)[:120]))
    with open(args.corpus_root / "manifest.jsonl", "w") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")
    print(f"Generated {len(entries)}/{len(pairs)}. Manifest written.")
    if failed:
        print(f"FAILED ({len(failed)}): {failed[:10]}")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
