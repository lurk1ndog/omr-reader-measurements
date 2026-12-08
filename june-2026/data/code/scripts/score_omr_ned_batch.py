"""Batch OMR-NED scoring via MusicDiff (the published SMB metric), as a secondary,
citable ERROR-rate alongside our in-house accuracy.

OMR-NED = OMR edit distance / (symbols in predicted + symbols in GT). LOWER is better.
NOT comparable in absolute terms to our accuracy/SER — a separate metric (report side by side).

For each pair: get the engine output (Audiveris: saved MusicXML; LEGATO: re-decoded from saved
tokens with the current/patched decoder), compute OMR-NED vs GT, aggregate mean.

Usage:
  python scripts/score_omr_ned_batch.py --tag rhythm-v0 --engine audiveris \
      --corpus ~/omr-evaluation/ground-truth/musicxml/rhythm-pairs/v0-initial [--limit N]
"""
from __future__ import annotations

import argparse, json, sys, tempfile, os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import music21
from musicdiff import AnnScore, Comparison, Visualization
from run_batch import find_output_xml

RUNS_ROOT = ROOT / "data" / "scale_runs"


def omr_ned(pred_path, gt_path):
    pred = AnnScore(music21.converter.parse(str(pred_path)))
    gt = AnnScore(music21.converter.parse(str(gt_path)))
    _diff, omr_ed = Comparison.annotated_scores_diff(pred, gt)
    out = Visualization.get_omr_ned_output(omr_ed, pred, gt)
    return float(out["OMR-NED"]), int(out["OMR-ED"]), int(out["numSymbolsInGroundTruth"])


def engine_output(engine, pair_dir, runner=None):
    if engine == "legato":
        tf = pair_dir / "legato_page1_tokens.txt"
        if not tf.exists():
            return None
        fd, xp = tempfile.mkstemp(suffix=".musicxml"); os.close(fd)
        return runner._tokens_to_musicxml(tf.read_text().split(), xp)
    return find_output_xml(engine, pair_dir) if pair_dir.exists() else None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tag", required=True); ap.add_argument("--engine", required=True)
    ap.add_argument("--corpus", type=Path, required=True); ap.add_argument("--limit", type=int)
    args = ap.parse_args()
    man = [json.loads(l) for l in open(args.corpus / "manifest.jsonl") if l.strip()]
    if args.limit:
        man = man[:args.limit]
    edir = RUNS_ROOT / args.tag / args.engine
    runner = None
    if args.engine == "legato":
        from runners.legato import LegatoRunner
        runner = LegatoRunner()

    rows = []; neds = []; errs = 0
    for m in man:
        pid = m["id"]
        out = engine_output(args.engine, edir / pid, runner)
        rec = {"id": pid, "engine": args.engine}
        try:
            ned, ed, ngt = omr_ned(out, str(args.corpus / m["musicxml_path"])) if out else (None, None, None)
            if ned is None:
                rec["error"] = "no output"; errs += 1
            else:
                rec.update({"omr_ned": round(ned, 4), "omr_ed": ed, "gt_symbols": ngt}); neds.append(ned)
        except Exception as e:
            rec["error"] = str(e)[:100]; errs += 1
        rows.append(rec)
    mean_ned = round(sum(neds)/len(neds), 4) if neds else None
    agg = {"engine": args.engine, "tag": args.tag, "n": len(rows), "n_scored": len(neds),
           "n_errors": errs, "mean_omr_ned": mean_ned}
    with open(edir / "omrned_results.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    with open(edir / "omrned_aggregate.json", "w") as f:
        json.dump(agg, f, indent=2)
    print(f"{args.engine} [{args.tag}]: mean OMR-NED = {mean_ned}  (lower=better; n_scored={len(neds)}, errors={errs})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
