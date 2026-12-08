"""Run LEGATO over the SMB corpus (685 real pages), load-once (no per-page reload).

Mirrors how LEGATO was run on the isolation matrix (CPU, patched decoder via
LegatoRunner._tokens_to_musicxml), but loads the model ONCE and loops — vs the
default runner that subprocesses inference.py per page (~10h of reloads on 685).

Writes predictions into the run_batch layout so the existing scorers work:
  ~/omr-eval/data/scale_runs/smb/legato/<id>/legato_page1.musicxml
Resumable (skips existing preds / .err markers).
"""
from __future__ import annotations
import sys, json, time, warnings
from pathlib import Path
warnings.filterwarnings("ignore")

OMRESS = Path.home() / "omr-essential"
sys.path.insert(0, str(OMRESS))
sys.path.insert(0, str(OMRESS / "test_subset"))
import torch
import inference as legato_inf  # load_model, run_inference
sys.path.insert(0, str(Path.home() / "omr-eval"))
from runners.legato import LegatoRunner

SMB = Path.home() / "omr-evaluation" / "smb"
OUT = Path.home() / "omr-eval" / "data" / "scale_runs" / "smb" / "legato"
CKPT = OMRESS / "checkpoint_latest.pt"
VOCAB = OMRESS / "vocab.json"
PROG = Path.home() / "transcoda" / "smb_legato_progress.jsonl"


def main():
    device = torch.device("cpu")  # matches isolation-run methodology
    print(f"[smb-legato] loading model on {device}", flush=True)
    model, vocab = legato_inf.load_model(str(CKPT), str(VOCAB), device)
    runner = LegatoRunner()
    ents = [json.loads(l) for l in open(SMB / "manifest.jsonl") if l.strip()]
    print(f"[smb-legato] pages={len(ents)}", flush=True)
    for n, e in enumerate(ents):
        pid = e["id"]; d = OUT / pid
        xml = d / "legato_page1.musicxml"; err = d / "legato.err"
        if xml.exists() or err.exists():
            continue
        d.mkdir(parents=True, exist_ok=True)
        img = str(SMB / e["png_path"]); t0 = time.time(); row = {"id": pid}
        try:
            toks = legato_inf.run_inference(model, vocab, img, device, max_len=500)
            if not toks:
                err.write_text("no tokens"); row["ok"] = False
            else:
                (d / "legato_page1_tokens.txt").write_text(" ".join(toks))
                runner._tokens_to_musicxml(toks, str(xml))
                row["ok"] = xml.exists()
                if not xml.exists():
                    err.write_text("convert fail")
                row["n_tokens"] = len(toks)
        except Exception as ex:
            err.write_text(f"infer: {ex}"); row["ok"] = False; row["err"] = str(ex)[:150]
        row["s"] = round(time.time() - t0, 1)
        with open(PROG, "a") as pf:
            pf.write(json.dumps(row) + "\n")
        if (n + 1) % 10 == 0:
            print(f"[smb-legato] {n+1}/{len(ents)} last={row['s']}s ok={row.get('ok')}", flush=True)
    print("SMB LEGATO COMPLETE", flush=True)


if __name__ == "__main__":
    main()
