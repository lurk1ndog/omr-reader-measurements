#!/usr/bin/env python
"""Baseline readers for the step 1 proof: Transcoda and SMT++ (full-page
grandstaff), both public checkpoints, run as released, no fine-tuning.

Usage: .venv-readers/bin/python readers/hf_readers.py --reader transcoda|smt --out <dir> page1.png [page2.png ...]
Writes <out>/pages/<n>.kern (one kern text per page), <out>/meta.json.
Settings follow each model's own card: Transcoda beam 3, repetition penalty
1.1 (its headline numbers); SMT++ greedy. Bench rule: no model API keys in
the environment ($0; these run locally).
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

if os.environ.get('ANTHROPIC_API_KEY') or os.environ.get('OPENAI_API_KEY'):
    print('refusing to run with a model API key in the environment (bench rule: $0)', file=sys.stderr)
    sys.exit(2)

sys.path.insert(0, str(Path(__file__).resolve().parent / '_shims'))  # torchtune shim, see _shims/torchtune
import numpy as np  # noqa: E402
import torch  # noqa: E402
from PIL import Image  # noqa: E402

EXT = Path(__file__).resolve().parents[2] / 'ext'
TRANSCODA = 'btrkeks/transcoda-59M-zeroshot-v1'
SMT = 'PRAIG/smt-fp-grandstaff'


def device():
    if torch.backends.mps.is_available():
        return torch.device('mps')
    return torch.device('cpu')


def run_transcoda(pages, out, beams=3, max_length=4096):
    from transformers import AutoModelForCausalLM, PreTrainedTokenizerFast
    dev = device()
    model = AutoModelForCausalLM.from_pretrained(TRANSCODA, trust_remote_code=True).to(dev).eval()
    tok = PreTrainedTokenizerFast.from_pretrained(TRANSCODA)

    def preprocess(path, target_w=1050, target_h=1485):
        img = Image.open(path).convert('RGB')
        new_h = max(1, int(img.height * (target_w / img.width)))
        img = img.resize((target_w, new_h), Image.BILINEAR)
        arr = np.array(img)
        if arr.shape[0] > target_h:
            arr = arr[:target_h]
        elif arr.shape[0] < target_h:
            pad = np.full((target_h - arr.shape[0], target_w, 3), 255, dtype=arr.dtype)
            arr = np.concatenate([arr, pad], axis=0)
        t = torch.from_numpy(arr).permute(2, 0, 1).float() / 255.0
        return ((t - 0.5) / 0.5).unsqueeze(0)

    results = []
    for i, p in enumerate(pages):
        t0 = time.time()
        pv = preprocess(p).to(dev)
        sizes = torch.tensor([[1485, 1050]], device=dev)
        with torch.no_grad():
            o = model.generate(pixel_values=pv, image_sizes=sizes, max_length=max_length, do_sample=False,
                               num_beams=beams, repetition_penalty=1.1, length_penalty=1.0)
        text = tok.decode(o[0], skip_special_tokens=True)
        (out / 'pages' / f'{i + 1}.kern').write_text(text)
        results.append(dict(page=str(p), tokens=int(o.shape[1]), seconds=round(time.time() - t0, 1), truncated=bool(o.shape[1] >= max_length)))
        print(f'[transcoda] page {i + 1}: {o.shape[1]} tokens in {time.time() - t0:.0f}s', file=sys.stderr)
    return dict(model=TRANSCODA, settings=dict(num_beams=beams, repetition_penalty=1.1, max_length=max_length, input='1485x1050 per model card'), device=str(dev), pages=results)


def run_smt(pages, out, maxw=2100, maxh=2970):
    sys.path.insert(0, str(EXT / 'SMT'))
    import cv2
    from transformers import PretrainedConfig
    from smt_model import configuration_smt as _cs
    from smt_model import SMTModelForCausalLM
    from torchvision import transforms
    # SMTConfig (written for transformers 4.49) never calls PretrainedConfig.__init__; newer
    # transformers expect its attributes (is_encoder_decoder, ...). Patch, do not fork.
    _orig_init = _cs.SMTConfig.__init__
    if not getattr(_cs.SMTConfig, '_patched', False):
        def _init(self, *a, **kw):
            PretrainedConfig.__init__(self)
            _orig_init(self, *a, **kw)
        _cs.SMTConfig.__init__ = _init
        _cs.SMTConfig._patched = True
    dev = device()
    model = SMTModelForCausalLM.from_pretrained(SMT).to(dev).eval()
    tf = transforms.Compose([transforms.ToPILImage(), transforms.Grayscale(), transforms.ToTensor()])
    results = []
    for i, p in enumerate(pages):
        t0 = time.time()
        img = cv2.imread(str(p))
        h, w = img.shape[:2]
        r = min(1.0, maxw / w, maxh / h)   # the checkpoint's positional encoding covers 2970 x 2100
        if r < 1.0:
            img = cv2.resize(img, (int(w * r), int(h * r)))
        x = tf(img).unsqueeze(0).to(dev)
        with torch.no_grad():
            pred, _ = model.predict(x, convert_to_str=True)
        text = ''.join(pred).replace('<b>', '\n').replace('<s>', ' ').replace('<t>', '\t')
        (out / 'pages' / f'{i + 1}.kern').write_text(text)
        results.append(dict(page=str(p), tokens=len(pred), seconds=round(time.time() - t0, 1), truncated=bool(len(pred) >= model.maxlen - 2), scale=r))
        print(f'[smt] page {i + 1}: {len(pred)} tokens in {time.time() - t0:.0f}s', file=sys.stderr)
    return dict(model=SMT, settings=dict(decoding='greedy', maxlen=int(model.maxlen), input=f'fit within {maxh}x{maxw}, grayscale'), device=str(dev), pages=results)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--reader', required=True, choices=['transcoda', 'smt'])
    ap.add_argument('--out', required=True)
    ap.add_argument('--beams', type=int, default=3)
    ap.add_argument('pages', nargs='+')
    a = ap.parse_args()
    out = Path(a.out)
    (out / 'pages').mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    try:
        meta = run_transcoda([Path(p) for p in a.pages], out, beams=a.beams) if a.reader == 'transcoda' else run_smt([Path(p) for p in a.pages], out)
    except Exception as e:  # MPS can refuse an op; retry on CPU once
        if device().type == 'mps':
            print(f'[{a.reader}] MPS failed ({e}); retrying on CPU', file=sys.stderr)
            torch.backends.mps.is_available = lambda: False
            meta = run_transcoda([Path(p) for p in a.pages], out, beams=a.beams) if a.reader == 'transcoda' else run_smt([Path(p) for p in a.pages], out)
        else:
            raise
    meta.update(reader=a.reader, elapsedMs=int((time.time() - t0) * 1000), inputs=a.pages)
    (out / 'meta.json').write_text(json.dumps(meta, indent=1))
    print(json.dumps(dict(reader=a.reader, pages=len(a.pages), elapsedMs=meta['elapsedMs'])))


if __name__ == '__main__':
    main()
