"""Regenerate Transcoda pred.musicxml with a spine-count-corrected **kern header.

Transcoda's inference pipeline prepends a fixed 2-spine header (`**kern\t**kern`)
to every output, but single-staff scores have a 1-spine body. music21 then builds
a phantom 2nd part, which doesn't affect note-level/dyad scoring (they flatten)
but inflates structure-sensitive OMR-NED on every single-staff score. Fix: detect
the real spine count from the body and rewrite the header to match, then re-emit
pred.musicxml. pred.krn (raw pipeline output) is left untouched.
"""
from __future__ import annotations
import json, sys, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
import music21

RUNS = Path.home() / "omr-eval" / "data" / "scale_runs"
GT = Path.home() / "omr-evaluation" / "ground-truth" / "musicxml"
C = [
    ("ornament-v0", "ornament-pairs/v0-initial"), ("articulation-v0", "articulation-pairs/v0-initial"),
    ("dynamics-v0", "dynamics-pairs/v0-initial"), ("polyphony-v0", "polyphony-pairs/v0-initial"),
    ("structchange-v0", "structchange-pairs/v0-initial"), ("layout-v0", "layout-pairs/v0-initial"),
    ("v0-initial", "rhythm-pairs/v0-initial"), ("scalechords-v0", "scalechords-pairs/v0-initial"),
    ("chordquality-v0", "chordquality-pairs/v0-initial"), ("v1-1oct-register", "scale-pairs/v1-1oct-register"),
    ("interval-scale-v0", "interval-scale-pairs/v0-initial"), ("arpeggio-v0", "arpeggio-pairs/v0-initial"),
    ("broken-interval-v0", "interval-broken-pairs/v0-initial"),
    ("v0-single-measure-unusual-ts", "scale-pairs/v0-single-measure-unusual-ts"),
]


def spine_count(t: str) -> int:
    cols = [len(l.split("\t")) for l in t.splitlines()
            if l and not l.startswith("*") and not l.startswith("=")]
    return max(cols) if cols else 1


def main() -> int:
    fixed = changed = failed = 0
    for tag, sub in C:
        ids = [json.loads(l)["id"] for l in open(GT / sub / "manifest.jsonl") if l.strip()]
        for i in ids:
            krn = RUNS / tag / "transcoda" / i / "pred.krn"
            if not krn.exists():
                continue
            t = krn.read_text()
            sp = spine_count(t)
            newt = t.replace("**kern\t**kern", "\t".join(["**kern"] * sp), 1)
            if newt != t:
                changed += 1
            try:
                s = music21.converter.parseData(newt, format="humdrum")
                s.write("musicxml", fp=str(RUNS / tag / "transcoda" / i / "pred.musicxml"))
                fixed += 1
            except Exception as e:
                failed += 1
                if failed <= 5:
                    print(f"  FAIL {tag}/{i}: {str(e)[:120]}", flush=True)
        print(f"  {tag}: done", flush=True)
    print(f"DONE. re-emitted={fixed} header-changed={changed} failed={failed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
