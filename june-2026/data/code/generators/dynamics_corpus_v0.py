"""Generate the dynamics corpus (#7).

Base scale = the cell both engines read 100% (C-major ascending, bass clef, octave 2,
8 quarters). One dynamics element per image: a dynamic mark (p/mp/mf/f/ff), a hairpin
(crescendo/decrescendo), sforzando, or a fermata. Across a few clean keys. Symbol scorer
measures whether the engine reproduced the dynamics element. See SPEC.

Usage: --count | --sample | --full
"""
from __future__ import annotations

import argparse, json, subprocess, sys
from pathlib import Path
import music21

CORPUS_ROOT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml" / "dynamics-pairs" / "v0-initial"
KEYS = ["C", "D", "F", "G"]
ELEMENTS = ["p", "mp", "mf", "f", "ff", "crescendo", "decrescendo", "sforzando", "fermata"]
MAJOR_SHARPS = {"C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "F": -1, "Bb": -2}


def octave_scale(key, octave=2):
    t = music21.pitch.Pitch(f"{key}{octave}")
    return list(music21.scale.MajorScale(t).getPitches(t, music21.pitch.Pitch(f"{key}{octave+1}")))


def build_score(key, element):
    pitches = octave_scale(key, 2)
    sharps = MAJOR_SHARPS[key]
    score = music21.stream.Score(); part = music21.stream.Part()
    notes = []
    measures = []
    for mi in range(2):
        m = music21.stream.Measure(number=mi + 1)
        if mi == 0:
            m.append(music21.clef.BassClef()); m.append(music21.key.KeySignature(sharps)); m.append(music21.meter.TimeSignature("4/4"))
        for p in pitches[mi*4:(mi+1)*4]:
            n = music21.note.Note(p); n.duration = music21.duration.Duration(1.0); m.append(n); notes.append(n)
        if mi == 1:
            m.rightBarline = music21.bar.Barline(type="final")
        part.append(m); measures.append(m)
    # attach the dynamics element
    if element in ("p", "mp", "mf", "f", "ff"):
        measures[0].insert(0.0, music21.dynamics.Dynamic(element))
    elif element == "sforzando":
        measures[0].insert(0.0, music21.dynamics.Dynamic("sf"))
    elif element == "crescendo":
        sp = music21.dynamics.Crescendo(); sp.addSpannedElements(notes[0], notes[-1]); part.insert(0, sp)
    elif element == "decrescendo":
        sp = music21.dynamics.Diminuendo(); sp.addSpannedElements(notes[0], notes[-1]); part.insert(0, sp)
    elif element == "fermata":
        notes[-1].expressions.append(music21.expressions.Fermata())
    score.append(part)
    return score, pitches


def render_pair(spec, root):
    key, el = spec["key"], spec["element"]
    pid = f"{el}_{key}_bass"
    score, pitches = build_score(key, el)
    title = f"{key} major scale, {el} — bass clef"
    score.insert(0, music21.metadata.Metadata()); score.metadata.title = title; score.metadata.movementName = title
    out = root / el; out.mkdir(parents=True, exist_ok=True)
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
    return {"id": pid, "element": el, "key": key, "clef": "bass", "num_notes": 8,
            "time_signature": "4/4", "musicxml_path": str(mxl.relative_to(root)), "png_path": str(png.relative_to(root))}


def enumerate_pairs():
    return [{"key": k, "element": e} for e in ELEMENTS for k in KEYS]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--count", action="store_true"); g.add_argument("--sample", action="store_true"); g.add_argument("--full", action="store_true")
    ap.add_argument("--corpus-root", type=Path, default=CORPUS_ROOT)
    args = ap.parse_args(); args.corpus_root.mkdir(parents=True, exist_ok=True)
    if args.count:
        print(f"Total pairs: {len(enumerate_pairs())}"); return 0
    if args.sample:
        for el in ("f", "crescendo", "fermata"):
            e = render_pair({"key": "C", "element": el}, args.corpus_root)
            print(f"Sample {el}: {args.corpus_root / e['png_path']}")
        return 0
    pairs = enumerate_pairs(); print(f"Generating {len(pairs)} pairs...")
    entries, failed = [], []
    for spec in pairs:
        try:
            entries.append(render_pair(spec, args.corpus_root))
        except Exception as ex:
            failed.append((f"{spec['element']}_{spec['key']}", str(ex)[:140]))
    with open(args.corpus_root / "manifest.jsonl", "w") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")
    print(f"Generated {len(entries)}/{len(pairs)}. Manifest written.")
    if failed:
        print(f"FAILED ({len(failed)}): {failed[:10]}")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
