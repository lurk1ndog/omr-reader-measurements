#!/usr/bin/env python
"""Recompute every edit list from the readers' raw outputs (reads/) and the answer keys (keys/),
and say whether each one is proven and matches the stored result (results/).
Usage: python rescore.py [piece]      (default: s1-prelude; 'all' for every piece, slow on the overture)"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'lib'))
import edits as E      # noqa: E402
import kern as K       # noqa: E402
import musicxml as MX  # noqa: E402


def load_read(rd):
    bars = []
    for f in sorted((rd / 'movements').glob('*.mxl'), key=lambda p: int(p.stem)) + sorted((rd / 'pages').glob('*.musicxml'), key=lambda p: int(p.stem)):
        bars += MX.load(f)['bars']
    for f in sorted((rd / 'pages').glob('*.kern'), key=lambda p: int(p.stem)):
        bars += K.parse(f.read_text())['bars']
    for i, b in enumerate(bars):
        b['number'] = i + 1
    return dict(bars=bars)


def main():
    want = sys.argv[1] if len(sys.argv) > 1 else 's1-prelude'
    bad = 0
    for pd in sorted((HERE / 'reads').iterdir()):
        if want != 'all' and pd.name != want:
            continue
        key = E.load_truth(json.loads((HERE / 'keys' / f'{pd.name}.json').read_text()))
        for cd in sorted(pd.iterdir()):
            for rd in sorted(cd.iterdir()):
                eds, applied, dd = E.prove(load_read(rd), key)
                tag = '' if rd.name == 'audiveris' else f'-{rd.name}'
                stored = json.loads((HERE / 'results' / f'{pd.name}-{cd.name}{tag}.json').read_text())['n_edits']
                ok = dd == [] and len(eds) == stored
                bad += not ok
                print(f'{pd.name:14} {cd.name:22} {rd.name:11} {len(eds):5} edits  {"PROVEN" if dd == [] else "NOT PROVEN"}  {"= stored" if len(eds) == stored else f"STORED {stored}"}')
    print(f'\n{bad} mismatches')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
