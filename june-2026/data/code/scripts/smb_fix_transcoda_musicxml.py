"""Re-convert Transcoda SMB pred.krn -> pred.musicxml for pages that didn't
convert on the GPU box (spine-header fix + music21). Local, free, idempotent.
"""
from __future__ import annotations
import warnings
from pathlib import Path
warnings.filterwarnings("ignore")
import music21

RUNS = Path.home() / "omr-eval" / "data" / "scale_runs" / "smb" / "transcoda"


def spine_count(t: str) -> int:
    c = [len(l.split("\t")) for l in t.splitlines()
         if l and not l.startswith("*") and not l.startswith("=")]
    return max(c) if c else 1


def main():
    fixed = still_fail = already = nokern = 0
    for d in sorted(RUNS.iterdir()):
        if not d.is_dir():
            continue
        krn = d / "pred.krn"; xml = d / "pred.musicxml"
        if xml.exists():
            already += 1; continue
        if not krn.exists():
            nokern += 1; continue
        t = krn.read_text()
        newt = t.replace("**kern\t**kern", "\t".join(["**kern"] * spine_count(t)), 1)
        try:
            music21.converter.parseData(newt, format="humdrum").write("musicxml", fp=str(xml))
            fixed += 1
        except Exception:
            still_fail += 1
    print(f"[smb-tc-reconvert] recovered={fixed} still_unconvertible={still_fail} "
          f"already_ok={already} no_kern={nokern} total_now={already+fixed}/685")


if __name__ == "__main__":
    main()
