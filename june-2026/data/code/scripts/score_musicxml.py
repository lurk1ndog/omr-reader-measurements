"""Score an OMR engine's MusicXML output against ground-truth MusicXML.

Metric (default):
  Note-level Symbol Error Rate (SER) over a note-token sequence.
  Each note is tokenized as (midi_pitch, quarter_length_quantized).
  Cost = (substitutions + insertions + deletions) / len(ground_truth).
  Accuracy = max(0, 1 - SER).

Why MIDI pitch over (step, alter, octave): enharmonics produce identical sound,
so MIDI is the right invariant for "the engine got the pitch right." Step/alter
errors can be added later as a finer breakdown.

Why quantized duration: tiny float drift from divisions math shouldn't trigger
substitutions. We round quarter_length to nearest 1/12 (covers triplets + dotted).

Also reports per-axis sub-metrics:
  - pitch_accuracy (ignoring duration)
  - rhythm_accuracy (ignoring pitch)
  - length_ratio (engine note count / GT note count)

Usage:
  python scripts/score_musicxml.py <engine_output.musicxml> <ground_truth.musicxml>
  # → prints JSON: {ser, accuracy, pitch_acc, rhythm_acc, len_ratio, ...}
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import music21


NoteTok = tuple[int, float]  # (midi, quarter_length_q)


def quantize_ql(ql: float, denom: int = 12) -> float:
    """Quantize quarter-length to nearest 1/denom (default 1/12 — covers triplets)."""
    return round(ql * denom) / denom


def extract_notes(path: str) -> list[NoteTok]:
    """Flatten any score into a sequence of (midi, ql_q) tokens.

    Chords become multiple notes at the same offset (lowest first) — for now
    we treat them as separate tokens in pitch order. Scales are monophonic so
    this rarely fires on the synthetic corpus.

    Rests are dropped — the metric is note-level, not full-symbol.
    """
    try:
        score = music21.converter.parse(path)
    except Exception as e:
        raise RuntimeError(f"parse failed: {e}") from e

    tokens: list[NoteTok] = []
    for el in score.flatten().notes:
        ql = quantize_ql(float(el.duration.quarterLength))
        if isinstance(el, music21.chord.Chord):
            for p in sorted(el.pitches, key=lambda x: x.midi):
                tokens.append((p.midi, ql))
        else:
            tokens.append((el.pitch.midi, ql))
    return tokens


def edit_distance(a: list, b: list) -> tuple[int, int, int]:
    """Levenshtein with separate counts of substitutions, insertions, deletions.

    Returns (subs, ins, dels). All op costs = 1.
    Backtrack from final cell to count op types.
    """
    n, m = len(a), len(b)
    if n == 0:
        return 0, m, 0
    if m == 0:
        return 0, 0, n

    # DP table
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        dp[i][0] = i
    for j in range(m + 1):
        dp[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],       # deletion (drop from a)
                    dp[i][j - 1],       # insertion (add into a)
                    dp[i - 1][j - 1],   # substitution
                )

    # Backtrack
    subs = ins = dels = 0
    i, j = n, m
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            i -= 1
            j -= 1
        else:
            best = dp[i][j]
            if dp[i - 1][j - 1] + 1 == best:
                subs += 1
                i -= 1
                j -= 1
            elif dp[i - 1][j] + 1 == best:
                dels += 1
                i -= 1
            else:
                ins += 1
                j -= 1
    if i > 0:
        dels += i
    if j > 0:
        ins += j

    return subs, ins, dels


def score(engine_path: str, gt_path: str) -> dict:
    """Score one (engine output, ground truth) pair. Always returns a dict
    with an `error` key on failure rather than raising — callers running over
    thousands of pairs want a row, not an exception."""
    out: dict = {
        "engine_path": engine_path,
        "gt_path": gt_path,
    }
    try:
        gt = extract_notes(gt_path)
    except Exception as e:
        return {**out, "error": f"gt: {e}"}
    if not gt:
        return {**out, "error": "gt: no notes"}

    out["gt_notes"] = len(gt)

    if engine_path is None or not Path(engine_path).exists():
        # Treat missing engine output as all-deletions
        return {
            **out,
            "engine_notes": 0,
            "subs": 0, "ins": 0, "dels": len(gt),
            "ser": 1.0, "accuracy": 0.0,
            "pitch_acc": 0.0, "rhythm_acc": 0.0,
            "len_ratio": 0.0,
            "error": "no engine output",
        }

    try:
        engine = extract_notes(engine_path)
    except Exception as e:
        return {**out, "engine_notes": 0, "error": f"engine: {e}",
                "ser": 1.0, "accuracy": 0.0}

    out["engine_notes"] = len(engine)
    out["len_ratio"] = len(engine) / len(gt)

    # edit_distance(gt, engine): operations to turn GT into engine output.
    # Matches OMR-NED convention: ins = engine added a spurious note,
    # dels = engine missed a note from GT.
    subs, ins, dels = edit_distance(gt, engine)
    errors = subs + ins + dels
    ser = errors / len(gt)
    out.update({
        "subs": subs, "ins": ins, "dels": dels,
        "ser": ser,
        "accuracy": max(0.0, 1.0 - ser),
    })

    eng_pitches = [t[0] for t in engine]
    gt_pitches = [t[0] for t in gt]
    ps, pi, pd = edit_distance(gt_pitches, eng_pitches)
    out["pitch_acc"] = max(0.0, 1.0 - (ps + pi + pd) / len(gt_pitches))

    eng_rhy = [t[1] for t in engine]
    gt_rhy = [t[1] for t in gt]
    rs, ri, rd = edit_distance(gt_rhy, eng_rhy)
    out["rhythm_acc"] = max(0.0, 1.0 - (rs + ri + rd) / len(gt_rhy))

    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("engine", help="path to engine output MusicXML")
    ap.add_argument("ground_truth", help="path to ground-truth MusicXML")
    args = ap.parse_args()

    result = score(args.engine, args.ground_truth)
    print(json.dumps(result, indent=2))
    return 0 if result.get("accuracy", 0) > 0.99 else 1


if __name__ == "__main__":
    sys.exit(main())
