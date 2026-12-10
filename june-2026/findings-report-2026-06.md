# OMR Engine Benchmark — Findings Report

> **Status, December 2026.** This is the report as written in June 2026, apart from three phrases reworded in December 2026; its numbers are June's and have not been rerun. The corpora, scripts and score files it describes were added in December 2026 under `data/` beside this file; the raw engine outputs are not included. Readers released since (LEGATO 2, copista, homr) were measured later on different pages with a different ruler; see the top-level README. The two sets of numbers are not comparable.

**Date:** 2026-06-03 (updated 2026-06-09 · audited 2026-06-10 · OMR-NED cross-check + LEGATO GPT-5 baseline added 2026-06-18 · revised 2026-06-23, annotation pass · revised 2026-06-26, annotations folded in) · **Author:** Scott Thompson

## Summary

A reproducible, fine-grained benchmark of how well current optical-music-recognition (OMR) engines
*actually read* printed Western notation — built by isolating one axis of difficulty at a time
(pitch, rhythm, intervals, arpeggios, layout, structural changes, chords, polyphony, articulations,
dynamics, ornaments — each defined in the *axes* table below) so every number is attributable to a
single cause — **plus a real-world test on the SMB-dataset: the 685 real scanned *full* pages from the
Sheet Music Benchmark (SMB; Martínez-Sevilla et al. 2025).** **Thirteen isolation corpora** measured across three engines —
a dedicated CV engine (**Audiveris**), a pretrained transformer (**LEGATO**), and the newest 2026
data-centric transformer (**Transcoda**) — ten on the frozen note-level ruler, plus three symbol axes
on a symbol-recall metric, cross-checked with **OMR-NED** (the symbol-level edit-distance metric
introduced with the SMB-benchmark, 2025); a frontier VLM (Claude) has partial data (pitch/rhythm only; its
remaining axes — chords and symbols — deferred on API cost).
**Headlines:** (1) On clean synthetic notation, **Audiveris reads near-perfectly (≈85–100%)**; **LEGATO**
reads single lines (≈68–80%) but scores **0% on everything vertical** (chords/polyphony it can't
represent); **Transcoda reads the vertical axes (45–69%)** but scores lowest of the three on clean
single-staff monophonic inputs. (2) On the **SMB-dataset** (real scanned *full* pages), scored with
**OMR-NED** (lower = better), the ranking is **Audiveris (0.56) < Transcoda (0.84) < LEGATO (0.91)** —
the rule-based engine reads real scores best, ahead of both e2e models. The method, not just the
numbers, is the contribution: isolation makes every failure attributable, and separates *what an
engine can't read* from *what our own pipeline was hiding*.

## How we score (read this first)

Everything below rests on **two primary metrics and one cross-check**. They're defined
once here so the per-axis numbers aren't ambiguous later.

- **Note-level accuracy** *(primary — the 10 note axes).* Each note is reduced to a
  `(MIDI pitch, quantized quarter-length)` token; we score how many tokens the engine
  read correctly against the ground truth, reported as separate **pitch-accuracy** and
  **rhythm-accuracy** sub-scores. *(chord)* axes use a stricter variant — a chord counts
  only if **all** its notes are read, right octave, *simultaneously*. This is the
  **"frozen ruler"**: one scoring method, held fixed across every corpus, never changed
  mid-benchmark.
- **Symbol-recall** *(primary — the 3 symbol axes).* Articulations, dynamics, and
  ornaments are marks a `(pitch, duration)` token can't carry, so they're scored on a
  separate axis: **did the engine reproduce the mark?**, over a base notation it already
  reads at 100%. Reported apart from the frozen ruler because the unit is the mark, not
  the note.
- **OMR-NED** *(secondary cross-check; lower = better).* A whole-score symbolic
  edit-distance — the count of symbol insertions/deletions to turn the prediction into
  the ground truth, normalized by total symbols. It is **literature-comparable** (introduced
  with the SMB-benchmark, 2025) and **format-agnostic**, so we use it as an independent
  check on the in-house accuracy ruler and as the primary score on real scanned pages.
  Worked example and full formula in *OMR-NED cross-check* below.

**"Harness" means** the parts *we* built for this study — the synthetic-corpus generators,
the scoring scripts, and the output adapters that read each engine's native format
(Audiveris→MusicXML, LEGATO→ABC, Transcoda→`**kern`) into a common comparison. The
recognition engines themselves are used exactly as published; when a result is limited
"by the current harness," the limit is in our scaffolding, not the engine.

## Goal

Characterize how well current OMR engines read printed Western notation, by **isolating one axis of
difficulty at a time** rather than scoring on mixed real scores. Each synthetic corpus holds
everything constant except one factor (pitch, rhythm, interval, …) so per-axis accuracy curves and
failure modes can be attributed to a single cause.

This single-cause attribution is cleanest for the rule-based engine: if Audiveris fails on an axis, its
hand-written rules don't cover that case — the cause is the feature itself. For the trained models
(LEGATO, Transcoda) the attribution is weaker, because two causes get tangled: a low score on an axis
can mean the feature is genuinely hard to read, **or** that it was underrepresented in the model's
training data — or both. (For example, a low arpeggio score could reflect arpeggios being hard, or
simply that few arpeggios appeared in training.) Training-data composition is a confound we can't
separate from the score alone, so per-axis results for trained engines are **suggestive, not definitive**.

### The axes (what each isolates)

| Axis | What it isolates |
|---|---|
| **Pitch** | reading staff position across registers (scales) |
| **Rhythm** | durations, rests, ties, triplets |
| **Broken intervals** | melodic leaps of increasing size |
| **Arpeggios** | broken-chord patterns across registers |
| **Layout** | the *same* notes split across 1–4 systems (segmentation) |
| **Structural changes** | mid-piece clef and key-signature changes |
| **Double-stops** *(chord)* | two simultaneous notes (dyads) |
| **Scale-in-chords** *(chord)* | triads + 7th chords harmonizing a scale |
| **Chord-qualities** *(chord)* | chord types (major / minor / dim / aug / 7ths) |
| **Polyphony** *(chord)* | two independent simultaneous voices |
| **Articulations** *(symbol)* | staccato / accent / tenuto / marcato (the four measured) |
| **Dynamics** *(symbol)* | dynamic marks, hairpins, sforzando, fermata |
| **Ornaments** *(symbol)* | trill / mordent / turn |

## Engines under test

| Engine                    | Type                                                      | Notes         |
| ------------------------- | --------------------------------------------------------- | ------------- |
| **Audiveris**             | Open-source OMR (classical CV + recognizer)               | off-the-shelf (used as published, no tuning to our data) |
| **LEGATO**                | Pretrained transformer OMR (deployed, not trained here)   | runs locally  |
| **Transcoda**             | Newest (2026) data-centric synthetic-trained e2e transformer; outputs `**kern` ([arXiv 2605.10835](https://arxiv.org/abs/2605.10835)) | open weights; beam-3 |
| **Claude Opus 4.7 / 4.8** | General-purpose vision-language models, used zero-shot — not dedicated/fine-tuned OMR systems (training data undisclosed) | via API |

The evaluation harness, synthetic corpora, and scoring scripts were built for this study;
the recognition engines are used as published.

**What each engine was trained and tested on** (for orientation — the three source papers are easy to
conflate):

| Engine | Trained on | Tested on *in its own paper* | What **we** evaluate it on |
|---|---|---|---|
| **Audiveris** | nothing — rule-based CV, no learned model | — (general-purpose OMR tool) | our synthetic isolation corpora **+ the SMB-dataset** |
| **LEGATO** | PDMX-Synth (synthetic renders of PDMX MusicXML → ABC) | PDMX-Synth, OpenScore (Lieder + Quartets), 32 IMSLP pages | our synthetic isolation corpora **+ the SMB-dataset** |
| **Transcoda** | synthetic **only** (its own pipeline over PDMX/Grandstaff/etc. → `**kern`) | its own synthetic benchmark **+ 102 real historical Polish scans** | our synthetic isolation corpora **+ the SMB-dataset** |

Two things this makes clear: (1) **none of the three was tested on the SMB-dataset in its own paper** —
running these engines on SMB is **our** evaluation; (2) neither LEGATO nor Transcoda trained on SMB, so
the SMB-dataset is genuinely **held-out** for both. (And for Transcoda specifically, SMB's real full
pages are its **design domain** — its weak scores on our single-staff synthetic axes are out-of-domain,
but its SMB result is in-domain. See *Real-world results*.)

**Coverage note (read first).** The full isolation matrix is complete for **Audiveris, LEGATO, and
Transcoda**, and all three also ran on the real-world **SMB-dataset**.
The study **intends to evaluate the major frontier vision-language models — Claude, Gemini, and GPT —**
across all axes; so far only **Claude** has been run, and only **partially** (pitch and rhythm axes;
its chord/symbol axes await a chord-capable output harness). **Gemini and GPT, and Claude's remaining
axes, are deferred on API cost** (a funding/resource constraint, not a design limitation). Frontier
numbers are reported where available and flagged as partial throughout; this is not yet a complete
frontier evaluation.

## Method

- **Synthetic (image, MusicXML) pairs** rendered from ground-truth MusicXML via MuseScore, so
  every test image has an exact, machine-checkable answer.
- **Metric (frozen):** a **note-level accuracy**. Each note is reduced to a `(MIDI pitch, quantized
  quarter-length)` token, and we score how many of those tokens the engine got right against the
  ground-truth sequence — reported as separate **pitch-accuracy** and **rhythm-accuracy** sub-scores.
  This *one* scoring method (the "frozen ruler") is held fixed across all corpora so engines stay
  comparable; we never change how we score mid-benchmark.
- **Fidelity vs. model separation:** before comparing engines, each engine's output pipeline is
  checked for *our-side* bugs that hide what the engine actually produced (e.g. a decoder
  dropping a token the model emitted). Those are fixed — they are engineering corrections, not
  model improvements. Genuine engine errors are left as-is; they are the result.
  *For example: on the rhythm axis LEGATO scored 55% until we found our ABC decoder was silently
  discarding LEGATO's standalone `dot` token (the dotted-note duration) — LEGATO had read the dots
  correctly; our pipeline was dropping them. Fixing the decoder raised its real rhythm score to 74%
  (an engineering correction). By contrast, LEGATO's missing triplets are a genuine model-vocabulary
  gap — we left those as-is.*

## Results — the full isolation matrix (Audiveris + LEGATO + Transcoda)

Each row is one isolated axis. *(chord)* rows use a chord-aware metric (a chord/dyad counts only if
all its notes are read, right octave, **simultaneously**); the rest are note-level pitch/rhythm
accuracy. Transcoda was run with **beam-3** — beam search keeping the 3 best partial decodings at each
step rather than greedily taking only the single best (its paper config); see decoding note below.

| Axis | n (pairs) | Audiveris | LEGATO | Transcoda |
|---|---|---|---|---|
| Pitch (scales) | 864 | **99.9%** | 68.0% | 59.6% |
| Rhythm (durations/rests/ties/triplets) | 181 | 83.5% | 74.0% | **91.1%** |
| Broken intervals (melodic) | 4,032 | **99.9%** | 71.9% | 69.7% |
| Arpeggios | 1,440 | **100%**† | 70.5% | 61.6% |
| Layout (system segmentation) | 144 | **91.6%** | 80.3% | 60.6% |
| Structural changes (clef/key mid-piece) | 120 | **85.0%** | 70.2% | 75.0% |
| **Double-stops** *(chord)* | 2,880 | **98.7%** | 0% | 60.7% |
| **Scale-in-chords** (triads+7ths) *(chord)* | 192 | **100%** | 0% | 69.1% |
| **Chord-qualities** *(chord)* | 432 | **86.8%** | 0% | 45.1% |
| **Polyphony** (2 voices) *(both-voices)* | 96 | **100%** | 0% | 59.9% |

†on the 1,152 it produced output for — it emits nothing on the shortest single-measure inputs.

**Transcoda reads the vertical axes (45–69%) where LEGATO is flat 0%** — its `**kern` output represents
chords, LEGATO's ABC does not. On these **single-staff synthetic** monophonic inputs it scores lowest
of the three (pitch 60%, arpeggios 62%, layout 61%); only on rhythm does it lead (91%). **Read this
scoped, not as a capability claim:** Transcoda is trained on **full-page real/piano scores**, so
single-staff synthetic snippets are **out-of-domain** for it — these numbers reflect its reading of
out-of-domain inputs, *not* monophonic capability in general. (The two findings that *don't* depend on
the OOD inputs — its chord-axis win above, and the real-page SMB loss below — stand on their own.)

**Decoding note:** beam-3 (Transcoda's paper config) vs greedy (the shipped default, used in an earlier
run) is **≈ a wash on these corpora** — per-axis differences are ±1–2 points with no consistent gain
(e.g. pitch 59.6% beam vs 61.4% greedy; chord-qualities 45.1% vs 40.8%). We report beam-3 for
consistency with the SMB run; the result is robust to the choice.

**Frontier (Claude Opus 4.7/4.8)** has pitch (89.1% / 79.8%) and rhythm (68.1% / 65.0%) data; chord
reading is not yet measurable with the current harness (finding 6). Further frontier runs deferred
(API cost).

### Symbol-level axes (recall metric)

Three further axes isolate notation *symbols* that a `(pitch, duration)` token can't see — so they are
scored with a **symbol-recall** metric (did the engine reproduce the mark?) on a base scale the engines
already read at 100%. Reported separately from the frozen note-level ruler above because the
metric differs.

| Symbol axis | n (pairs) | Audiveris | LEGATO | Transcoda |
|---|---|---|---|---|
| Articulations (staccato/accent/tenuto/marcato) | 28 | 100% all four | staccato 100%, marcato 41%, tenuto 9%, **accent 0%** | tenuto 100%; **staccato/accent/marcato 0%** |
| Dynamics & expression (marks/hairpins/sforzando/fermata) | 36 | marks + decresc + sforzando + fermata 100%; **misses ff 0% & crescendo 0%** | mf/f/ff/fermata 100%, mp 75%, **p 0% (→mp), sforzando 0% (→f), hairpins ≈0%** | fermata 25%; **dynamics marks/hairpins 0%** |
| Ornaments (trill/mordent/turn) | 21 | 100% / 100% / 96% | **0% — genuine vocab gap** | trill 100%; **mordent/turn 0%** |

Same split as the chord axes: Audiveris reads symbols near-perfectly with a few *real* misses (`ff`,
crescendo); LEGATO reads some (staccato, the louder dynamics, fermata) but has hard vocabulary gaps
(accent, all ornaments) and can't disambiguate articulation *types*. Articulations and dynamics each
required the same fidelity fix as the rhythm dot bug — LEGATO emitted `art_*`/`dyn_*` tokens our
decoder was silently dropping; the numbers above are post-patch (LEGATO's *real* symbol reading).
Ornaments needed no such fix — LEGATO emits no ornament token at all.

**Transcoda** reads a *different* partial set: **tenuto and trill (100%)** but misses staccato, accent,
marcato, mordent, turn, and the dynamics marks/hairpins (≈0%; fermata 25%). Verified real (not
conversion loss) by checking its raw `**kern` tokens directly — e.g. tenuto's `~` is present, staccato's
`'` is absent. So all three engines have idiosyncratic symbol gaps; only Audiveris reads symbols broadly.

### OMR-NED cross-check (secondary metric)

OMR-NED (OMR Normalized Edit Distance; **lower = better**, 0 = perfect) is the whole-score symbolic
edit-distance metric introduced with the SMB-benchmark (Martínez-Sevilla et al., 2025) and also used
in the LEGATO paper (Yang et al., 2025). We ran it across every corpus as an independent cross-check
on the in-house accuracy ruler above.

**What it measures.** OMR-NED counts the individual *music-symbol* insertions and deletions needed to
turn the predicted score into the ground-truth score, normalized by the total number of symbols in
both:

> **OMR-NED = (I + D) / (N₁ + N₂)**

where *I* and *D* are inserted/deleted symbols and *N₁*, *N₂* are the symbol counts of the prediction
and the ground truth. Two properties make it useful here: (1) symbols are defined over **visual
notation elements** — noteheads, accidentals, beams, rests, clefs, time signatures, dynamics, etc. —
**not** the underlying file format, so engines that emit different formats (Audiveris→MusicXML,
LEGATO→ABC) are compared on equal footing; and (2) a *changed* symbol is scored as a delete **plus**
an insert (e.g. a 2/4 misread as 3/4 = delete "2" + insert "3" = edit distance 2), and it
decomposes into per-category error (notes, rests, accidentals, …). It is a literature-comparable
counterpart to our in-house note-level accuracy; the two agreeing is the point of running both.

**Worked example.** Take a three-note ground-truth measure and a prediction that misreads one note's
pitch and drops the final note:

```
Ground truth (N₂ = 5 symbols):   [treble clef] [4/4] [C4 ♩] [E4 ♩] [G4 ♩]
Prediction   (N₁ = 4 symbols):   [treble clef] [4/4] [C4 ♩] [F4 ♩]
```

Two errors: **E4 read as F4** — a *changed* symbol, scored as 1 delete + 1 insert → **2 edits**; and
**G4 dropped** — a missing symbol → 1 delete → **1 edit**. So I (inserts) = 1, D (deletes) = 2, total
edits = 3.

> **OMR-NED = (I + D) / (N₁ + N₂) = (1 + 2) / (4 + 5) = 3 / 9 = 0.33**

The clef and time signature matched, so they cost nothing. The same three edits also decompose by
category — here, 1 note substitution + 1 note deletion — which is how the per-category breakdown
(notes / rests / accidentals / …) is produced.

*(Caveat from the SMB authors: the metric's parser is `**kern`-oriented, so ABC output is converted
to MusicXML before symbol extraction — a step that can slightly disadvantage ABC-emitting engines like
LEGATO.)* *(The table below has 14 rows = the 13 active isolation corpora + the **retired v0**
comparator. v0 was our first corpus — single-measure snippets with unusual time signatures and no
internal barlines; we retired it as the primary benchmark because the unusual time signatures induced
time-signature hallucination that contaminated scores, which is why we built v1. We still report it as
an experimental condition: it documents that TS-hallucination effect and tests pitch reading without
internal-barline cues. It is **not** part of the 13-axis isolation matrix.)* Headline column counts a **no-output as a full miss
(NED = 1.0)** — the principled treatment, since a missing transcription requires inserting every
symbol; the transcribed-only value is shown where it differs, with the no-output rate, so Audiveris's
failure-to-transcribe is not hidden. LEGATO produced output on every pair (its errors are wrong
readings, not blanks).

| Corpus | n (pairs) | Audiveris | LEGATO | Transcoda | note |
|---|---|---|---|---|---|
| Polyphony (2 voices) | 96 | **0.006** | 0.694 | ⚠️ 0.921 | **Transcoda NED unreliable here — see ⚠️ below; use dyad (0.60)** |
| Scale-in-chords | 192 | **0.009** | 0.899 | 0.186 | |
| Articulations | 28 | 0.019 | 0.254 | 0.146 | |
| Broken intervals | 4,032 | 0.025 | 0.346 | 0.242 | |
| Double-stops | 2,880 | 0.037 | 0.900 | **0.256** | transcribed: Aud 0.032 (14 no-output) |
| Pitch (scales) | 864 | **0.040** | 0.429 | 0.306 | |
| Ornaments | 21 | 0.039 | 0.512 | 0.212 | |
| Dynamics | 36 | 0.056 | 0.176 | **0.074** | |
| Chord-qualities | 432 | **0.096** | 0.808 | 0.198 | transcribed: Aud 0.070 (12 no-output) |
| Layout | 144 | **0.071** | 0.304 | 0.275 | |
| Structural changes | 120 | **0.146** | 0.392 | 0.256 | |
| **Arpeggios** | 1,440 | 0.232 | 0.373 | **0.366** | Aud transcribed 0.040; **288 no-output (20%)** |
| Rhythm | 181 | 0.235 | 0.450 | **0.078** | Aud transcribed 0.165; 15 no-output |
| *v0 single-measure, unusual TS (retired)* | 1,152 | *0.616* | *0.544* | *0.613* | TS-hallucination condition (why v0 retired) |

> ⚠️ **Why this cell is flagged:** the Transcoda polyphony number below (0.921) looks like a near-total
> failure but isn't one — left unflagged it would wrongly read as "Transcoda can't do polyphony," so we
> mark it as not comparable and point to the dyad metric instead.
>
> **Polyphony OMR-NED for Transcoda (0.921) is an artifact, not a real reading failure.** On 2-voice
> polyphony the ground truth encodes both voices on **one staff** (1 part), but Transcoda outputs them as
> **two separate staves** (2 parts). OMR-NED heavily penalizes that *staff-grouping* difference even though
> the notes are nearly all correct (its note-level is 63% and dyad 60%). The encoding mismatch — not the
> engine — inflates the number. **Use the dyad metric for polyphony; treat this OMR-NED cell as not
> comparable.** (Audiveris/LEGATO outputs happen to match the GT 1-staff encoding, so theirs aren't inflated.)

**Three takeaways:**
1. **NED independently confirms the accuracy story.** Audiveris is low (good) everywhere except the
   retired v0 corpus; LEGATO is worse everywhere and **worst exactly on the vertical axes** —
   double-stops 0.90, scale-in-chords 0.90, chord-qualities 0.81, polyphony 0.69 — the same
   "can't read harmony" finding the accuracy metric shows, now in OMR-NED as well.
2. **The no-output rate matters and was nearly hidden.** On arpeggios, scoring only transcribed pairs
   gives Audiveris a flattering 0.040; counting its **20% no-output rate** as real failures gives the
   honest **0.232**. (Same direction, smaller effect, on rhythm / chord-qualities / double-stops.)
   This is the fidelity discipline applied to NED: an engine that *declines to answer* must not score
   better than one that answers imperfectly.
3. **One inversion:** on the retired v0 corpus (single measure, unusual time signatures, no internal
   barlines) Audiveris (0.616) is *worse* than LEGATO (0.544) — the documented TS-hallucination
   contamination that caused v0 to be replaced by v1. Consistent with prior findings, not a regression.
4. **Transcoda's NED tracks its accuracy and beats LEGATO on the chord axes** — chord-qualities 0.20 vs
   0.81, scale-in-chords 0.19 vs 0.90, double-stops 0.26 vs 0.90 — confirming it actually reads vertical
   notation (where LEGATO can't). On monophonic axes it sits **between** Audiveris (best) and LEGATO.
   (Polyphony NED excluded per the ⚠️ encoding-mismatch caveat above.)

## Real-world results — SMB-dataset (685 real scanned full pages)

Beyond the synthetic isolation corpora, we ran all three engines on the **SMB-dataset** — the
**685 real scanned full pages** (diverse textures — monophonic, pianoform, quartet) with `**kern`
ground truth from the Sheet Music Benchmark (Martínez-Sevilla et al., 2025) — and scored OMR-NED. This
is the real-world / literature-comparable test. **Scoreable universe: 672 pages** (13 excluded — their
GT `**kern` would not convert to MusicXML).

**SMB-dataset vs SMB-benchmark (so the scope is clear).** The *SMB-benchmark* is the full published
package — this dataset **+** the OMR-NED metric **+** a region-level, SMB-trained evaluation protocol
**+** an **SMT (Sheet Music Transformer)** baseline trained on SMB. Here we use only its **SMB-dataset** (the pages + ground truth), scored with
OMR-NED; we do **not** use its protocol or baseline.

**These are *full pages*, which matters for Transcoda.** Unlike our single-staff synthetic axes (which
are out-of-domain for Transcoda), full real pages are **Transcoda's design domain** — so the SMB result
is **in-domain** for it. The "weak because out-of-domain" caveat therefore applies *only* to the
synthetic monophonic axes, **not here**: Transcoda losing to Audiveris on the SMB-dataset is a loss on
its own home turf, and cannot be explained away as a domain mismatch.

OMR-NED (lower = better):

| Engine | **Failure-inclusive** (n=672 pages) | Transcribed-only (n pages scored) | Common-denominator (n=436 pages) |
|---|---|---|---|
| **Audiveris** | **0.561** | 0.424 (512) | **0.426** |
| **Transcoda** | 0.837 | 0.804 (560) | 0.803 |
| **LEGATO** | 0.911 | 0.911 (672) | 0.909 |

- *Failure-inclusive* counts no-output / unconvertible as a full miss (NED=1.0) — the principled view.
- *Transcribed-only* averages only pages each engine produced scoreable output for (flatters engines that stay silent). *Common-denominator* = the 436 pages **all three engines** produced output for — the intersection, for a fair head-to-head (not a ground-truth shortfall; the full GT universe is 672).
- **Coverage:** Audiveris produced output on 512/672 (declines on ~24%), Transcoda 560/672 (~17% output too malformed to convert), LEGATO 672/672 (attempts every page but reads poorly).

**Finding (ranking stable across all three views):** **Audiveris < Transcoda < LEGATO** on real pages —
the rule-based engine reads real scans best, ahead of both e2e models; Transcoda beats LEGATO but,
despite real full pages being its design target, still loses to Audiveris. Each fails differently:
Audiveris *declines*, Transcoda *garbles*, LEGATO *reads-but-poorly*. All numbers are high (~0.6–0.9) —
expected for off-the-shelf engines, cold, on real scores. (For context, the SMB paper's own baseline is
a **different model — SMT, *trained on* SMB, region-level** — and ranged ~0.18–0.92 by texture; we did
not run SMT, and our cold page-level numbers are **not a replication or head-to-head** of that figure,
just off-the-shelf engines evaluated on the same data.)

**SMB caveats (state plainly):** (1) **page-level, off-the-shelf/cold** — NOT the paper's region-level,
SMB-trained protocol, so this is "off-the-shelf engines on real scores," *not* a direct rank vs their
published number. (2) **Audiveris ran on 2×-upscaled images** (SMB ~150 DPI; Audiveris needs ~300 — it
fast-fails on the staff-detection step otherwise; upscaling adds pixels, not detail). (3) Transcoda
beam-3; LEGATO/Audiveris standard. (4) 13 GT-unconvertible pages excluded. (5) **Transcoda's own paper
evaluated on historical Polish scans, not on SMB** — so our Transcoda-on-SMB numbers are a fresh cold
run, *not* a comparison against any Transcoda figure the paper published.

## Key findings

1. **Audiveris reads clean synthetic notation near-perfectly across every axis** — pitch, intervals,
   arpeggios, chords, and 2-voice polyphony all ≈99–100%. Its weak spots are specific and namable:
   **rhythm** (83.5%, parse-brittleness on simple durations), **mid-piece clef changes** (76%),
   **dense altered chords** (fully-diminished 7th 58.5%), **sparse multi-system layout** (drops to
   75% when the same notes are split one-measure-per-system), and **minimal single-measure inputs**
   (it emits no output at all on the very shortest cases). Otherwise it is the clear baseline to beat.
2. **Vision-language models read pitch well only with melodic context.** Claude scored ~89% pitch
   on scales but collapsed to ~5% on a sequence of *identical repeated* notes, consistently
   misreading the absolute register. This suggests its pitch reading leans on melodic-shape priors
   rather than pure staff-position decoding — a concrete, testable hypothesis.
3. **The newer model regressed.** Claude Opus 4.8 read pitch ~9 points *worse* than 4.7 on the
   same corpus, with the same per-clef and register-decay pattern — i.e. a uniform downward shift,
   not a new failure mode.
4. **A reported "0% on dotted notes" for LEGATO was a pipeline artifact, not a
   model limit.** LEGATO emitted the correct symbols; our decoder discarded them. Fixing the
   decoder raised its rhythm score 55% → 74%. Triplets, by contrast, are genuinely absent from
   LEGATO's output vocabulary — a real model limitation.
5. **LEGATO is a single-line reader — 0% on *everything vertical*.** LEGATO scores
   ≈68–80% on every monophonic axis (pitch, rhythm, broken intervals, arpeggios, layout) but **0% on
   double-stops, triads, 7th chords, chord qualities, and polyphony alike.** It isn't blind to the
   notes (it reads many of the pitches), but **its output vocabulary cannot represent simultaneity**,
   so it linearizes every chord into a sequence. The limit generalizes cleanly from 2-note dyads to
   3-note triads to 4-note 7ths, and **polyphony breaks it hardest** (18% pitch — it can't even emit
   the right *number* of notes when two voices sound at once). This is a hard architectural ceiling on
   real string/keyboard music, not a tuning problem; fine-tuning would not fix it without changing the
   model's representation.
6. **Consistent secondary failure modes for LEGATO**, stable across axes: **tenor clef**
   collapses (2.6–35% depending on corpus), **descending** lines read worse than ascending (~8–13
   pts), and accuracy decays with **wider intervals / octave span**. Bass clef is consistently its
   strongest.
7. **Layout and structural changes degrade reading most visibly for Audiveris.** Splitting identical
   notes across more systems drops Audiveris from ~100% to 75% (1→4 systems), and **mid-piece clef
   changes** are disruptive (76%) while key-signature changes are tracked well (99%). For LEGATO and
   Transcoda the effect isn't distinguishable — their layout/structural scores sit at or *above* their
   general monophonic baselines, so these aren't a distinct weakness for the e2e models (which are
   uniformly mid on monophonic).
8. **The frontier model's chord reading is not yet measurable with our harness.** Claude's
   structured-output schema was a flat note list with no simultaneity field, so it can't express a
   chord even when it reads both notes (a fixable harness gap, not a verdict). On the monophonic axes
   it has data: pitch ≈80–89%, and a notable finding — its pitch reading **collapses without melodic
   context** (≈89% on scales but ~5% on repeated identical notes), and **4.8 regressed ~9 pts vs 4.7**.
9. **Symbol reading splits the same way as chords.** On a custom symbol-recall metric, Audiveris
   reproduces articulations, dynamics, and ornaments near-perfectly with a few *real* misses (`ff`,
   crescendo); LEGATO reads some symbols (staccato, louder dynamics, fermata) but has hard vocabulary
   gaps (accent, every ornament) and confuses articulation types — the same can't-represent-it ceiling
   seen on chords. (Notably, these axes were measurable with a purpose-built symbol scorer; they did
   **not** require OMR-NED.) **Transcoda** has its own idiosyncratic set — reads tenuto + trill (100%),
   misses the rest — confirming all three engines have partial, non-overlapping symbol coverage and only
   Audiveris reads symbols broadly.
10. **The newest model (Transcoda) reads vertical music; its low monophonic scores are out-of-domain.**
   Unlike LEGATO, Transcoda's `**kern` output represents chords, so it scores **45–69% on the vertical
   axes** (double-stops 61%, scale-in-chords 69%, chord-qualities 45%, polyphony 60%) where LEGATO is
   flat 0% — its OMR-NED on chord axes (~0.20) is far better than LEGATO's (~0.81–0.90). On these
   **single-staff synthetic** monophonic axes it scores **lowest of the three** (pitch 60%, arpeggios
   62%, layout 61%); only rhythm leads (91%). **Read scoped:** Transcoda is trained on full-page
   real/piano scores, so single-staff synthetic snippets are **out-of-domain** — these numbers reflect
   out-of-domain reading, *not* monophonic capability in general. (The chord-axis win and the real-page
   SMB loss are not OOD-confounded.) Decoding (beam-3 vs greedy) is a wash here (±1–2 pts).
11. **On real scanned pages (SMB), the rule-based engine wins.** Off-the-shelf on 685 real pages
   (OMR-NED, failure-inclusive): **Audiveris 0.56 < Transcoda 0.84 < LEGATO 0.91** — ranking stable
   across scoring views. Audiveris reads real scores best despite needing 2× upscaling; Transcoda beats
   LEGATO but, despite real full pages being its design target, still loses to Audiveris. Each fails
   differently: Audiveris *declines* (~24% no-output), Transcoda *garbles* (~17% unconvertible), LEGATO
   *reads-but-poorly*. (Page-level/cold protocol — not the SMB paper's region-level trained baseline.)

## Scope / what these numbers do NOT support

- The **isolation corpora** are synthetic, single-staff, clean-render — so the per-axis findings are
  not, on their own, claims about real scanned scores (which add image noise, layout, and multi-voice
  complexity). Real scans **are** evaluated separately in the *Real-world results — SMB* section (685
  real pages); that is where the real-world claims come from.
- Each corpus holds most axes constant; an accuracy on one axis does not predict behavior when
  axes combine.
- A known scoring caveat (notes split across a barline into tied fragments) slightly *understates*
  scores uniformly across engines; it is documented and applied identically to all.

## Positioning & contribution

- **Diagnostic, not aggregate.** The contribution is methodological: by isolating one axis at a
  time, an uninterpretable aggregate ("73%") becomes a set of *attributable* findings — e.g. "this
  model's output representation cannot encode a chord," or "this model's pitch reading is
  context-dependent, not pure staff-position decoding." Per-axis curves localize *where* and *why*
  an engine fails, which a single mixed-score number cannot.
- **Where it sits in the literature.** A scan of recent work suggests two largely separate lines: one
  that poses *questions about* sheet-music images to frontier models (music-understanding QA, not
  transcription), and one that builds rigorous transcription benchmarks (SER/edit-distance family)
  evaluating *purpose-built OMR systems*. A direct, transcription-metric comparison of frontier
  vision-language models *against* a dedicated engine appears to be uncommon. *(Stated from a
  non-exhaustive literature scan; the field moves quickly and we have not verified this is novel.)*
- **Prior frontier-model comparison (LEGATO, 2025).** The LEGATO paper (Yang et al., arXiv
  [2506.19065](https://arxiv.org/abs/2506.19065)) *does* benchmark a frontier VLM: **GPT-5**
  (`gpt-5-2025-08-07`) as a zero-shot OMR baseline against the LEGATO and SMT++ engines. Findings:
  (a) GPT-5 **consistently outperformed SMT++ on TEDn** (tree-edit-distance) but **underperformed on
  OMR-NED** — the authors attribute the OMR-NED gap to `**kern` syntax-correction effects in the
  metric, not to recognition quality; (b) GPT-5 would **refuse / hedge** on full-page scores ("upload
  a higher-resolution image…") unless given a forced system prompt demanding valid ABC output. Takeaway
  for us: a frontier-vs-engine transcription comparison *has* been done once (GPT-5), so our angle is
  the **per-axis isolated** comparison (the diagnostic curves above), not the existence of the
  comparison itself. It also corroborates our own finding that frontier VLMs need scaffolding and read
  unevenly.
- **Newest data-centric SOTA (Transcoda, 2026).** Transcoda (Dratschuk & Swoboda, arXiv 2605.10835)
  reports state-of-the-art whole-score OMR-NED via synthetic-only, data-centric training — beating
  LEGATO and SMT++. Crucially, it — like every system above — is evaluated on **whole scores**
  (synthetic renders + real scans), **not** on isolated difficulty axes. This *sharpens* the present
  contribution: even the current SOTA reports a single aggregate per dataset; the per-primitive
  isolation diagnostic (does data-centric training actually fix chord/polyphony/ornament reading, or
  only the average?) remains unaddressed — and Transcoda's open weights make it directly runnable on
  our matrix.
- **Reproducibility.** Synthetic corpora have exact machine-checkable ground truth; the scoring
  method is fixed across corpora; raw engine outputs were retained when the benchmark was run, so scoring decisions could be
  revisited; they are not part of this release.

## Future work

Thirteen isolation axes are done across all three engines. Completed since the first draft:
- **OMR-NED across all corpora — ✅ done** (cross-check table above); agrees with the in-house ruler.
- **Transcoda (2026) added as a third engine — ✅ done** (isolation matrix + SMB). It outputs `**kern`,
  reads the vertical axes, and answers the question its own paper doesn't: data-centric training reads
  chords (45–69%) but does *not* beat the rule-based engine on clean monophonic or on real pages.
- **SMB real-scores run — ✅ done** (685 pages, all three engines; see *Real-world results*). *SMB is
  **CC-BY-NC-4.0** — eval/cite only, no redistribution, no training a shipped model on it.*

Remaining work, in rough priority:
- **Direct literature comparison on SMB** — our SMB run is *page-level, off-the-shelf*; the paper's
  baseline is *region-level, SMB-trained*. A region-level pass (crop by bbox) would make it directly
  rank-comparable to their Sheet Music Transformer number.
- **SMT++** as a fourth engine (PRAIG's full-page pianoform model) — open weights.
- **Frontier models at scale** (Claude/Gemini/GPT) on all axes, with a chord-capable output schema —
  deferred on API cost.
- **Polyphony OMR-NED** — make it part-structure-agnostic so the polyphony cell is comparable (currently
  use dyad; see ⚠️ caveat).
- **Axis combinations**, then more **real scanned scores** (the pages people actually use).

## Open methodology questions (for discussion)

1. Is one-factor-at-a-time isolation, then controlled combination, a defensible design here?
2. Is note-level SER on `(MIDI, quantized duration)` the right metric, or is a structure-aware
   metric (e.g. tree/graph edit distance) warranted?
3. How best to score pitch/rhythm interactions — independent sub-metrics, or joint?

## Appendix — Glossary

*Added December 2026: a fuller glossary covering both rounds of work is in [`GLOSSARY.md`](../GLOSSARY.md) at the top of the repository. The June glossary below is left as written.*

*Plain-language definitions of the terms and systems referenced above, for readers new to OMR.*

**The task**
- **OMR (Optical Music Recognition)** — converting an *image* of sheet music into machine-readable
  symbolic notation (the music analogue of OCR for text). The subfield of Music Information Retrieval
  this study evaluates.
- **End-to-end (e2e)** — a single neural model that maps image → symbolic output directly, vs. a
  **rule-based / pipeline** system with hand-engineered stages (staff detection → symbol
  segmentation → assembly).
- **Zero-shot** — using a general model by prompting only, with no task-specific training or
  fine-tuning.
- **Data-centric (training)** — an approach where performance gains come from improving the *training
  data* (scale, diversity, synthetic generation, augmentation) rather than the model architecture.
  Transcoda is data-centric: a compact (~59M-param) transformer whose edge is its synthetic-only
  training data, not a novel architecture.
- **Beam search / beam-3** — a decoding strategy that keeps the *k* best partial outputs at each step
  (here k = 3) instead of greedily committing to the single best token, so it can recover from a
  locally-wrong choice. *Greedy* decoding is k = 1.

**Engines / models under test**
- **Audiveris** — mature open-source OMR engine; classical computer-vision pipeline + recognizer. Our
  rule-based reference point.
- **LEGATO** — *Large-scale End-to-end Generalizable Approach to Typeset OMR* (Yang et al., 2025,
  arXiv 2506.19065). A pretrained transformer OMR model (frozen vision encoder + decoder) that outputs
  **ABC** notation; the e2e engine benchmarked here.
- **Claude / GPT-5 / Gemini** — general **VLMs** (see below) used zero-shot as OMR baselines.

**Related models named for context (not run by us)**
- **SMT (Sheet Music Transformer)** — Ríos-Vila et al., 2024 (arXiv 2402.07596). End-to-end
  transformer OMR for single-system pianoform; outputs `**kern`. The baseline model in the SMB paper.
- **SMT++** — full-page *polyphonic* successor to SMT (same group, 2024). A candidate third engine for
  this benchmark. *(Note: SMT, SMT++, and LEGATO are three distinct models from different groups —
  not versions of one system.)*
- **Transcoda** — Dratschuk & Swoboda, 2026 (arXiv 2605.10835). A compact (59M-param) e2e model
  trained *only* on synthetic data, outputting normalized `**kern`; reports state-of-the-art
  whole-score OMR-NED, beating LEGATO and SMT++ on both synthetic and real scans. Code + weights are
  public. A strong candidate engine for this benchmark (see Future work).
- **VLM (Vision-Language Model)** — a general model that takes images + text and produces text (e.g.
  Claude, GPT-5, Gemini); not purpose-built for OMR.

**Datasets / benchmarks**
- **SMB (Sheet Music Benchmark)** — Martínez-Sevilla et al., 2025 (arXiv 2506.10488). A standardized OMR
  **benchmark** = the **SMB-dataset** (685 *real* printed full pages with `**kern` ground truth) **+**
  the **OMR-NED metric** (which it introduced) **+** an evaluation protocol **+** an SMT baseline. In
  this report we use the **SMB-dataset** + OMR-NED, *not* its protocol or baseline. **SMB ≠ SMT:** SMB is
  this dataset/benchmark; **SMT** (below) is a *model*, the baseline inside the SMB paper. (Gated;
  CC-BY-NC, eval-only.)
- **PDMX / PDMX-Synth** — large public-domain MusicXML collection (and a rendered synthetic variant);
  LEGATO's training source.
- **Isolation corpus / axis** — *our* method: a synthetic test set that varies exactly one difficulty
  dimension (pitch, rhythm, intervals, chords, …) while holding everything else constant, so each
  score is attributable to a single cause.

**Metrics** *(for all of these, lower = better)*
- **OMR-NED (OMR Normalized Edit Distance)** — symbol-level edit distance normalized by total symbols;
  format-agnostic and per-category. Defined in full in the *OMR-NED cross-check* section above.
- **TEDn (Tree Edit Distance with Note Flattening)** — LEGATO's primary metric: the edit distance
  between two scores represented as **trees** (MusicXML structure), after "flattening" each note so
  its sub-elements don't inflate the cost. Captures *structural* differences, not just symbol counts.
- **SER / CER / LER (Symbol / Character / Line Error Rate)** — the long-standing OMR error rates:
  edit distance over the symbol, character, or line sequence, normalized by length. Simple and
  widely used, but **format-dependent** (a "character" means different things in `**kern` vs ABC), so
  they don't compare cleanly across engines that emit different formats.

**Notation formats**
- **MusicXML** — verbose, tree-structured, the most widely supported interchange format (MuseScore,
  Sibelius, Finale). Audiveris outputs this.
- **`**kern` (Humdrum)** — compact, small-vocabulary text format popular in music research; SMB's
  ground-truth format.
- **ABC** — concise, human-readable text format; LEGATO's output format.
- **MusicDiff** — the open-source score-comparison tool OMR-NED is built on.
