#!/usr/bin/env python
"""Zeus (OmniOMR solo-staff snapshot) as a bench reader. Zeus reads ONE staff
image at a time, so each page is cut into staff crops from the Audiveris
geometry the bench already has (same pixels every reader sees), Zeus writes
one MusicXML per crop, and the bars are concatenated in page order.

Usage: python readers/zeus_reader.py --out <dir> --geometry <audiveris read dir> --snapshot <.model dir> page1.png [page2.png ...]
Writes <out>/crops/<page>-<staff>.png, <out>/pages/<n>.musicxml (one per page, staves concatenated), <out>/meta.json. $0, local.
"""
import argparse, json, os, subprocess, sys, time
from pathlib import Path

if os.environ.get('ANTHROPIC_API_KEY') or os.environ.get('OPENAI_API_KEY'):
    print('refusing to run with a model API key in the environment (bench rule: $0)', file=sys.stderr); sys.exit(2)

from PIL import Image  # noqa: E402


def staff_boxes(geometry_dir):
    """Per sheet, the union box of each staff's measures, padded 3 interlines."""
    g = json.loads((Path(geometry_dir) / 'geometry.json').read_text())
    out = {}
    for sh in g['sheets']:
        si = sh['sheetIndex'] - 1
        by = {}
        for m in sh['measures']:
            by.setdefault(m['staffId'], []).append(m)
        boxes = []
        for sid, ms in by.items():
            x0 = min(m['x'] for m in ms); x1 = max(m['x'] + m['w'] for m in ms)
            y0 = min(m['y'] for m in ms); y1 = max(m['y'] + m['h'] for m in ms)
            il = ms[0].get('staffInterline') or 20
            pad = int(3 * il)
            boxes.append((y0, x0 - pad, max(0, y0 - pad), x1 + pad, y1 + pad))
        boxes.sort()
        out[si] = [b[1:] for b in boxes]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True); ap.add_argument('--geometry', required=True); ap.add_argument('--snapshot', required=True)
    ap.add_argument('pages', nargs='+')
    a = ap.parse_args()
    out = Path(a.out); (out / 'crops').mkdir(parents=True, exist_ok=True); (out / 'pages').mkdir(exist_ok=True)
    boxes = staff_boxes(a.geometry)
    crops = []
    for pi, p in enumerate(a.pages):
        img = Image.open(p)
        for si, (x0, y0, x1, y1) in enumerate(boxes.get(pi, [])):
            c = img.crop((max(0, x0), max(0, y0), min(img.width, x1), min(img.height, y1)))
            cp = out / 'crops' / f'{pi + 1:02d}-{si + 1:02d}.png'
            c.save(cp); crops.append((pi, si, cp))
    zeus = Path(sys.executable).parent / 'zeus'
    t0 = time.time()
    r = subprocess.run([str(zeus), 'predict', '--model-snapshot', a.snapshot, '--quiet-tf', '--output-dir', str(out / 'crops')] + [str(c[2]) for c in crops], capture_output=True, text=True)
    print(r.stdout[-2000:], r.stderr[-2000:], file=sys.stderr)
    # concatenate each page's staves into one MusicXML (one part, measures appended)
    import xml.etree.ElementTree as ET
    per_page = {}
    failed = []
    for pi, si, cp in crops:
        mx = cp.with_suffix('.musicxml')
        if not mx.exists():
            failed.append(cp.name); continue
        per_page.setdefault(pi, []).append(mx)
    for pi in range(len(a.pages)):
        files = per_page.get(pi, [])
        if not files:
            continue
        root = ET.parse(files[0]).getroot()
        part = root.find('part')
        for f in files[1:]:
            r2 = ET.parse(f).getroot().find('part')
            for m in r2.findall('measure'):
                part.append(m)
        for i, m in enumerate(part.findall('measure')):
            m.set('number', str(i + 1))
        ET.ElementTree(root).write(out / 'pages' / f'{pi + 1}.musicxml', encoding='unicode')
    meta = dict(reader='zeus', model=a.snapshot, crops=len(crops), failed=failed, elapsedMs=int((time.time() - t0) * 1000), inputs=a.pages, zeus_rc=r.returncode)
    (out / 'meta.json').write_text(json.dumps(meta, indent=1))
    print(json.dumps(dict(reader='zeus', crops=len(crops), failed=len(failed), elapsedMs=meta['elapsedMs'])))
    if failed and len(failed) == len(crops):
        sys.exit(1)


if __name__ == '__main__':
    main()
