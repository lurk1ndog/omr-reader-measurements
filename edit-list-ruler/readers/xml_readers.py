#!/usr/bin/env python
"""MusicXML-emitting baseline readers: homr (pip, runs on CPU / CoreML) and copista
(KobiMusic copisteria, Apache 2.0; ext/copisteria, its own venv .venv-copista; two detector sizes).
Usage: .venv-readers/bin/python readers/xml_readers.py --reader homr --out <dir> page1.png [page2.png ...]
       .venv-copista/bin/python readers/xml_readers.py --reader copista28m|copista2m --out <dir> page1.png [...]
Writes <out>/pages/<n>.musicxml and <out>/meta.json. $0, local."""
import argparse, json, os, shutil, subprocess, sys, time
from pathlib import Path

if os.environ.get('ANTHROPIC_API_KEY') or os.environ.get('OPENAI_API_KEY'):
    print('refusing to run with a model API key in the environment (bench rule: $0)', file=sys.stderr); sys.exit(2)


COPISTERIA = Path(__file__).resolve().parents[2] / 'ext' / 'copisteria'


def copista(a):
    """One pipeline call per page, from the repository root (the code finds models/ there)."""
    det = {'copista28m': '28m', 'copista2m': '2m'}[a.reader]
    out = Path(a.out); (out / 'pages').mkdir(parents=True, exist_ok=True)
    commit = subprocess.run(['git', '-C', str(COPISTERIA), 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    t0 = time.time(); results = []
    for i, p in enumerate(a.pages):
        src = Path(p); dst = out / 'pages' / f'{i + 1}.png'
        shutil.copy(src, dst)
        t1 = time.time()
        r = subprocess.run([sys.executable, '-m', 'copisteria.pipeline', str(dst), '--out', str(out / 'pages'), '--detector', det], cwd=str(COPISTERIA), capture_output=True, text=True)
        ok = r.returncode == 0 and (out / 'pages' / f'{i + 1}.musicxml').exists()
        results.append(dict(page=str(src), ok=bool(ok), seconds=round(time.time() - t1, 1), stderr=r.stderr[-800:] if not ok else ''))
        print(f'[{a.reader}] page {i + 1}: {"ok" if ok else "FAILED"} in {time.time() - t1:.0f}s', file=sys.stderr)
        if not ok:
            print(r.stdout[-1500:], r.stderr[-1500:], file=sys.stderr)
    meta = dict(reader=a.reader, model=f'copisteria @ {commit}, detector copista-{det}, as released', elapsedMs=int((time.time() - t0) * 1000), inputs=a.pages, pages=results)
    (out / 'meta.json').write_text(json.dumps(meta, indent=1))
    if not all(r['ok'] for r in results):
        sys.exit(1)
    print(json.dumps(dict(reader=a.reader, pages=len(a.pages), elapsedMs=meta['elapsedMs'])))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--reader', required=True, choices=['homr', 'copista28m', 'copista2m']); ap.add_argument('--out', required=True); ap.add_argument('pages', nargs='+')
    a = ap.parse_args()
    if a.reader.startswith('copista'):
        return copista(a)
    out = Path(a.out); (out / 'pages').mkdir(parents=True, exist_ok=True)
    homr = Path(sys.executable).parent / 'homr'
    t0 = time.time(); results = []
    for i, p in enumerate(a.pages):
        src = Path(p); dst = out / 'pages' / f'{i + 1}.png'
        shutil.copy(src, dst)
        t1 = time.time()
        r = subprocess.run([str(homr), str(dst)], capture_output=True, text=True)
        produced = sorted(x for x in (out / 'pages').glob(f'{i + 1}*.musicxml')) + sorted(x for x in (out / 'pages').glob(f'{i + 1}*.xml'))
        ok = r.returncode == 0 and produced
        if ok and produced[0].name != f'{i + 1}.musicxml':
            produced[0].rename(out / 'pages' / f'{i + 1}.musicxml')
        results.append(dict(page=str(src), ok=bool(ok), seconds=round(time.time() - t1, 1), stderr=r.stderr[-800:] if not ok else ''))
        print(f'[homr] page {i + 1}: {"ok" if ok else "FAILED"} in {time.time() - t1:.0f}s', file=sys.stderr)
        if not ok:
            print(r.stdout[-1500:], r.stderr[-1500:], file=sys.stderr)
    meta = dict(reader=a.reader, model='homr (pip, as released)', elapsedMs=int((time.time() - t0) * 1000), inputs=a.pages, pages=results)
    (out / 'meta.json').write_text(json.dumps(meta, indent=1))
    if not all(r['ok'] for r in results):
        sys.exit(1)
    print(json.dumps(dict(reader=a.reader, pages=len(a.pages), elapsedMs=meta['elapsedMs'])))


if __name__ == '__main__':
    main()
