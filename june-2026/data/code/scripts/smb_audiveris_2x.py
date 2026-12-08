"""Re-run Audiveris over SMB with 2x upscaling (fixes the DPI/interline failure).

SMB pages are ~150 DPI; Audiveris needs ~300 DPI to detect staff lines (it errors
"too low interline value … Error in reaching step PAGE" on ~73% of pages otherwise).
Upscaling each page 2x (Lanczos) before transcription clears the interline threshold
(verified: interline 10px -> ~20px, exports cleanly). All 685 re-run at 2x for
uniform input. Resumable; writes into the run_batch layout:
  ~/omr-eval/data/scale_runs/smb/audiveris/<id>/...  (unzipped .xml)
"""
from __future__ import annotations
import json, subprocess, glob, zipfile, os, time, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
from PIL import Image

SMB = Path.home() / "omr-evaluation" / "smb"
OUT = Path.home() / "omr-eval" / "data" / "scale_runs" / "smb" / "audiveris"
AUD = "/Applications/Audiveris.app/Contents/MacOS/Audiveris"
SCALE = 2.0


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ents = [json.loads(l) for l in open(SMB / "manifest.jsonl") if l.strip()]
    print(f"[smb-aud2x] pages={len(ents)} scale={SCALE}", flush=True)
    for n, e in enumerate(ents):
        pid = e["id"]; d = OUT / pid
        if list(d.glob("**/*.xml")) or (d / "aud.err").exists():
            continue  # resumable
        d.mkdir(parents=True, exist_ok=True)
        img = SMB / e["png_path"]; t0 = time.time()
        try:
            im = Image.open(img).convert("RGB"); w, h = im.size
            tmp = d / "input_2x.png"
            im.resize((int(w * SCALE), int(h * SCALE)), Image.LANCZOS).save(tmp)
            r = subprocess.run([AUD, "-batch", "-transcribe", "-export", "-output", str(d), str(tmp)],
                               capture_output=True, text=True, timeout=420)
            for m in glob.glob(str(d / "*.mxl")):
                ed = m.replace(".mxl", ""); os.makedirs(ed, exist_ok=True)
                with zipfile.ZipFile(m) as z:
                    z.extractall(ed)
            if not list(d.glob("**/*.xml")):
                (d / "aud.err").write_text((r.stderr or "")[-400:] or "no output")
            try:
                tmp.unlink()
            except Exception:
                pass
        except Exception as ex:
            (d / "aud.err").write_text(str(ex)[:300])
        if (n + 1) % 20 == 0:
            ok = sum(1 for x in OUT.iterdir() if x.is_dir() and list(x.glob("**/*.xml")))
            print(f"[smb-aud2x] {n+1}/{len(ents)} last={time.time()-t0:.0f}s ok_so_far={ok}", flush=True)
    print("SMB AUDIVERIS 2x COMPLETE", flush=True)


if __name__ == "__main__":
    main()
