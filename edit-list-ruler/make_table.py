#!/usr/bin/env python
"""Build the reader-by-condition table from the edit-list result files.
Usage: python make_table.py <results/edits dir> [piece]   -> markdown on stdout.
A cell is the number of edits that turn the reader's output into the answer key; it is
printed only when the list is PROVEN (applied, then re-diffed against the key, to nothing)."""
import json, sys
from pathlib import Path

ORDER = ['homr', 'copista28m', 'copista2m', 'legato2', 'audiveris', 'zeus', 'transcoda', 'smt']
NAMES = dict(homr='homr 0.7', copista28m='copista-28m', copista2m='copista-2m', legato2='LEGATO 2', audiveris='Audiveris 5', zeus='Zeus (2026-08-03)', transcoda='Transcoda 59M', smt='SMT++')
CONDS = ['vector', 'r300', 'r150', 'jpeg60', 'blur', 'scan', 'cam1', 'cam2', 'real-becker', 'real-klengel', 'real-cellofun-clean', 'real-cellofun-edited', 'real-bga1879']


def main():
    d = Path(sys.argv[1]); piece = sys.argv[2] if len(sys.argv) > 2 else 's1-prelude'
    cell = {}
    for f in d.glob('*.json'):
        j = json.loads(f.read_text())
        if j['piece'] != piece or '(key:' in j['condition']:
            continue
        cell[(j['condition'], j.get('reader', 'audiveris'))] = str(j['n_edits']) if j['proven'] else f"{j['n_edits']} (not proven)"
    readers = [r for r in ORDER if any(k[1] == r for k in cell)]
    conds = [c for c in CONDS if any(k[0] == c for k in cell)] + sorted({k[0] for k in cell} - set(CONDS))
    print('| condition | ' + ' | '.join(NAMES[r] for r in readers) + ' |')
    print('|---|' + '---:|' * len(readers))
    for c in conds:
        print(f'| {c} | ' + ' | '.join(cell.get((c, r), 'not run') for r in readers) + ' |')


if __name__ == '__main__':
    main()
