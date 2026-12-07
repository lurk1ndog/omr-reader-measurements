#!/usr/bin/env python
"""LEGATO 2 (Yang, Zheng, Ebert, Smith; NeurIPS 2026) as a bench reader, as released.
Code: ext/legato2 (github.com/guang-yng/legato, tag v2.0, MIT). Weights: guang-yang/legato-2 on
Hugging Face (gated; transcriber under the Llama 3.2 Community License, line detector AGPL-3.0).
Each page: the detector finds the systems, the transcriber writes ABC, the repository's own
abc2xml turns the ABC into MusicXML. Decoding is the model card's default (greedy, repetition
penalty 1.1, max length 2048; segmentation confidence 0.7 at 640). The model card's MuseScore
rewrite step is NOT applied: the bench reads the MusicXML directly.
Usage: .venv-legato2/bin/python readers/legato2_reader.py --out <dir> page1.png [page2.png ...]
Writes <out>/pages/<n>.abc, <out>/pages/<n>.musicxml and <out>/meta.json. $0, local.
Device: LEGATO2_DEVICE (default cpu; the published numbers were made on CUDA)."""
import argparse, json, os, shutil, subprocess, sys, time
from pathlib import Path

if os.environ.get('ANTHROPIC_API_KEY') or os.environ.get('OPENAI_API_KEY'):
    print('refusing to run with a model API key in the environment (bench rule: $0)', file=sys.stderr); sys.exit(2)

REPO = Path(__file__).resolve().parents[2] / 'ext' / 'legato2'
MODEL = os.environ.get('LEGATO2_MODEL', 'guang-yang/legato-2')
DEVICE = os.environ.get('LEGATO2_DEVICE', 'cpu')


def abc_to_musicxml(abc_path, out_dir):
    """The repository's abc2xml.py, as a subprocess; returns the MusicXML path or None."""
    tmp = out_dir / f'_x{abc_path.stem}'
    tmp.mkdir(exist_ok=True)
    r = subprocess.run([sys.executable, str(REPO / 'utils' / 'abc2xml.py'), '-o', str(tmp), str(abc_path)], capture_output=True, text=True)
    made = sorted(tmp.glob('*.xml')) + sorted(tmp.glob('*.musicxml'))
    if not made:
        return None, (r.stderr or r.stdout)[-800:]
    dst = out_dir / f'{abc_path.stem}.musicxml'
    shutil.move(str(made[0]), dst); shutil.rmtree(tmp, ignore_errors=True)
    return dst, ''


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('pages', nargs='+')
    a = ap.parse_args()
    out = Path(a.out); (out / 'pages').mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(REPO))
    from legato.pipeline import Legato2
    commit = subprocess.run(['git', '-C', str(REPO), 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    t0 = time.time()
    omr = Legato2.from_pretrained(MODEL, device=DEVICE)
    load_s = round(time.time() - t0, 1)
    results = []
    for i, p in enumerate(a.pages):
        src = Path(p); dst = out / 'pages' / f'{i + 1}.png'
        shutil.copy(src, dst)
        t1 = time.time(); err = ''; ok = False
        try:
            abc = omr(str(dst))
            ap_ = out / 'pages' / f'{i + 1}.abc'; ap_.write_text(abc)
            x, err = abc_to_musicxml(ap_, out / 'pages')
            ok = x is not None
        except Exception as e:  # a page that crashes is a failed page, not a failed run
            err = repr(e)[-800:]
        results.append(dict(page=str(src), ok=bool(ok), seconds=round(time.time() - t1, 1), stderr=err))
        print(f'[legato2] page {i + 1}: {"ok" if ok else "FAILED"} in {time.time() - t1:.0f}s {err[:200]}', file=sys.stderr)
    meta = dict(reader='legato2', model=f'{MODEL}, code legato @ {commit} (v2.0), device {DEVICE}, greedy, no MuseScore rewrite', loadSeconds=load_s,
                elapsedMs=int((time.time() - t0) * 1000), inputs=a.pages, pages=results)
    (out / 'meta.json').write_text(json.dumps(meta, indent=1))
    if not all(r['ok'] for r in results):
        sys.exit(1)
    print(json.dumps(dict(reader='legato2', pages=len(a.pages), elapsedMs=meta['elapsedMs'])))


if __name__ == '__main__':
    main()
