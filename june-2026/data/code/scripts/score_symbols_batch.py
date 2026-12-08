"""Batch symbol scoring for the articulation/dynamics/ornament corpora.

For each pair: get the engine output (Audiveris: saved MusicXML; LEGATO: RE-DECODED from
its saved tokens with the current/patched decoder, since the saved .musicxml may predate
a decoder fix), run score_symbols vs GT, and aggregate per symbol-class recall + the
stream-level (dynamics/wedge) match. Writes symbol_results.jsonl + symbol_aggregate.json.

Usage:
  python scripts/score_symbols_batch.py --tag articulation-v0 --engine legato \
      --corpus ~/omr-evaluation/ground-truth/musicxml/articulation-pairs/v0-initial
"""
from __future__ import annotations

import argparse, json, sys, tempfile
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
from score_symbols import score_symbols   # noqa: E402
from run_batch import find_output_xml      # noqa: E402

RUNS_ROOT = ROOT / "data" / "scale_runs"


def engine_output(engine, pair_dir, runner=None):
    """Return a path to the engine's MusicXML. For LEGATO, re-decode from saved tokens
    with the current decoder (captures decoder fixes made after the run)."""
    if engine == "legato":
        tf = pair_dir / "legato_page1_tokens.txt"
        if not tf.exists():
            return None
        toks = tf.read_text().split()
        fd, xp = tempfile.mkstemp(suffix=".musicxml"); import os; os.close(fd)
        return runner._tokens_to_musicxml(toks, xp)
    return find_output_xml(engine, pair_dir) if pair_dir.exists() else None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tag", required=True); ap.add_argument("--engine", required=True)
    ap.add_argument("--corpus", type=Path, required=True)
    args = ap.parse_args()
    man = {json.loads(l)["id"]: json.loads(l) for l in open(args.corpus / "manifest.jsonl") if l.strip()}
    edir = RUNS_ROOT / args.tag / args.engine
    runner = None
    if args.engine == "legato":
        from runners.legato import LegatoRunner
        runner = LegatoRunner()

    rows = []
    sym_gt = defaultdict(int); sym_match = defaultdict(int); sym_spur = defaultdict(int)
    stream_gt = 0; stream_match = 0
    for pid, m in man.items():
        out = engine_output(args.engine, edir / pid, runner)
        s = score_symbols(out, str(args.corpus / m["musicxml_path"]))
        row = {"id": pid, "engine": args.engine}
        for k, v in m.items():
            if isinstance(v, (str, int, float, bool)) and k not in ("musicxml_path", "png_path"):
                row[k] = v
        row["result"] = {k: s.get(k) for k in ("overall_symbol_recall", "stream_matched", "stream_gt_count", "error")}
        rows.append(row)
        for cls, d in s.get("per_symbol", {}).items():
            sym_gt[cls] += d["gt_count"]; sym_match[cls] += d["matched"]; sym_spur[cls] += d.get("spurious", 0)
        stream_gt += s.get("stream_gt_count", 0); stream_match += s.get("stream_matched", 0)

    agg = {
        "engine": args.engine, "n": len(rows),
        "per_symbol_recall": {c: {"gt": sym_gt[c], "matched": sym_match[c],
                                  "recall": round(sym_match[c]/sym_gt[c], 4) if sym_gt[c] else None,
                                  "spurious": sym_spur[c]} for c in sym_gt},
        "stream_recall": round(stream_match/stream_gt, 4) if stream_gt else None,
        "stream_gt": stream_gt, "stream_matched": stream_match,
    }
    with open(edir / "symbol_results.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    with open(edir / "symbol_aggregate.json", "w") as f:
        json.dump(agg, f, indent=2)
    print(f"{args.engine}: per-symbol recall:")
    for c, d in sorted(agg["per_symbol_recall"].items()):
        print(f"    {c:16s} {d['matched']}/{d['gt']} = {d['recall']}  (spurious {d['spurious']})")
    if stream_gt:
        print(f"    stream (dynamics/wedge): {stream_match}/{stream_gt} = {agg['stream_recall']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
