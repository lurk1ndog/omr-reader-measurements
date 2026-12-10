# How well do current music readers read a page?

Scott Thompson, December 2026

Measurements of optical music recognition (OMR) systems, used as their authors released them, on printed Western notation. Terms are explained in [`GLOSSARY.md`](GLOSSARY.md).

## What is here

**A synthetic corpus I built**, and three tests.

| | Question | Pages | Readers | Score |
|---|---|---|---|---|
| [**The corpus**](#the-synthetic-corpus) | | 10,466 pairs of a page image and its exact answer key, in 13 groups that each isolate one element of notation | | |
| [**Test 1**](#test-1-which-elements-of-notation-does-each-reader-get-wrong) | Which elements of notation does each reader get wrong? | The corpus | Audiveris, LEGATO, Transcoda, homr, copista (two sizes), LEGATO 2 | Note accuracy, chord accuracy, symbol recall, OMR-NED |
| [**Test 2**](#test-2-does-it-hold-on-real-scanned-pages) | Does it hold on real scanned pages? | 685 scanned pages from the Sheet Music Benchmark | The same seven | OMR-NED |
| [**Test 3**](#test-3-how-many-corrections-does-a-page-need) | How many corrections does a page need? | Bach under eight image conditions, plus scans of printed editions | homr, copista (two sizes), LEGATO 2, Audiveris, Zeus, Transcoda, SMT++ | The exact list of corrections |

**Original to this repository:** the corpus and its generators, the scoring scripts, the edit-list ruler, and the measurements. **Third-party work:** every reader measured, the Sheet Music Benchmark pages, and the OMR-NED metric. No model was trained for this work; each reader was run as its authors released it.

**Test 3 cannot be compared with Tests 1 and 2.** The pages differ and the rulers differ.

## The synthetic corpus

10,466 pairs. Each pair is a page image (PNG) and its answer key (MusicXML). The keys were written with music21 and the images were rendered from the keys with MuseScore, so the key and the image agree by construction.

The corpus is built to isolate the primitive elements of notation. Each group changes one thing and holds the rest still, so when a reader fails, the group says what it failed on. A score on a real page cannot do that.

| | Group | Pairs | What it isolates |
|---|---|---:|---|
| **Single notes** | Pitch (scales) | 864 | Reading staff position across registers (scales) |
| | Rhythm | 181 | Durations, rests, ties, triplets |
| | Broken intervals | 4,032 | Melodic leaps of increasing size |
| | Arpeggios | 1,440 | Broken-chord patterns across registers |
| **Notes at the same time** | Double-stops | 2,880 | Two simultaneous notes |
| | Scale-in-chords | 192 | Triads and seventh chords harmonising a scale |
| | Chord-qualities | 432 | Chord types (major, minor, diminished, augmented, sevenths) |
| | Polyphony | 96 | Two independent simultaneous voices |
| **The page** | Layout | 144 | The same notes split across 1 to 4 systems |
| | Structural changes | 120 | Clef and key-signature changes mid-piece |
| **Symbols** | Articulations | 28 | Staccato, accent, tenuto, marcato |
| | Dynamics | 36 | Dynamic marks, hairpins, sforzando, fermata |
| | Ornaments | 21 | Trills, mordents, turns |

Everything needed to use it on another reader is in [`june-2026/data/`](june-2026/data/README.md): the answer keys, a manifest for each group listing the settings behind every pair, the generators, and the scoring scripts. The page images (about 1.6 GB) are attached to the GitHub release as one zip per group. The corpus is under **CC BY 4.0**.

## Test 1: which elements of notation does each reader get wrong?

Seven readers on the corpus. Rows marked *(chord)* count a chord only if all its notes are read, in the right octave, at the same time, with a failed page counted as zero. The other rows are note-level accuracy over the pages each reader returned a scoreable read for: pitch accuracy everywhere except the rhythm row, which is rhythm accuracy. A dagger marks a cell where some pages are left out for that reason.

| Group | Pairs | Audiveris | LEGATO | Transcoda | homr 0.7 | copista-28m | copista-2m | LEGATO 2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pitch (scales) | 864 | **99.9%** | 68.0% | 59.6% | 76.8% | 92.9%† | 89.9%† | 83.6%† |
| Rhythm | 181 | 83.5% | 74.0% | 91.1% | **98.5%** | 97.0% | 93.4% | 92.6%† |
| Broken intervals | 4,032 | **99.9%** | 71.9% | 69.7% | 89.8% | 96.0% | 96.7% | 87.7%† |
| Arpeggios | 1,440 | **100.0%**† | 70.5% | 61.6% | 90.6% | 98.2% | 97.3% | 92.1%† |
| Layout | 144 | 91.6% | 80.3% | 60.6% | 96.6% | 97.2% | **97.4%** | 79.6%† |
| Structural changes | 120 | 85.0% | 70.2% | 75.0% | **99.3%** | 96.6% | 83.7% | 93.7%† |
| Double-stops *(chord)* | 2,880 | **98.7%** | 0.0% | 60.7% | 76.3% | 89.3% | 88.7% | 79.0% |
| Scale-in-chords *(chord)* | 192 | **100.0%** | 0.0% | 69.1% | 69.0% | 91.7% | 90.5% | 76.1% |
| Chord-qualities *(chord)* | 432 | 86.8% | 0.0% | 45.1% | 64.5% | **87.6%** | 84.1% | 65.1% |
| Polyphony *(both voices)* | 96 | **100.0%** | 0.0% | 59.9% | 94.0% | 97.7% | 96.7% | 81.4% |

- **Audiveris has the top score on six of the ten rows,** but returned no scoreable read on 288 of the 1,440 arpeggio pages.
- **The original LEGATO read no chord correctly.** LEGATO 2 reads 65% to 81% of them.
- **LEGATO 2 returned no scoreable read on 430 pages,** 286 of them arpeggios. homr did so on 276 pages, all in the three chord groups. copista did so on 18 pages (large detector) and 13 (small).
- **These are short, clean, rendered snippets.** A reader built for full pages may read them worse than it reads real music.

The pages left out of each daggered cell, the same rows with every page counted, the symbol groups, OMR-NED on all 13 groups, and what these numbers do not support are in [`june-2026/december-2026-update.md`](june-2026/december-2026-update.md). The first three readers were measured in June 2026 and are written up in [`june-2026/findings-report-2026-06.md`](june-2026/findings-report-2026-06.md); they have not been rerun.

## Test 2: does it hold on real scanned pages?

The same seven readers on the 685 scanned pages of the Sheet Music Benchmark (Martínez-Sevilla et al., 2025), scored with that benchmark's own metric, OMR-NED. It is an error rate: lower is better, 0 is a perfect read. 672 pages have a key that converts to MusicXML; those are the pages scored.

| Reader | Counting a failure as a full miss (672 pages) | Only pages it read (pages) | Pages all 7 read (429 pages) |
|---|---:|---:|---:|
| copista-28m | 0.180 | 0.180 (672) | 0.170 |
| copista-2m | 0.212 | 0.212 (672) | 0.197 |
| homr 0.7 | 0.371 | 0.371 (671) | 0.378 |
| LEGATO 2 | 0.449 | 0.439 (660) | 0.407 |
| Audiveris | 0.561 | 0.424 (512) | 0.425 |
| Transcoda | 0.837 | 0.804 (560) | 0.804 |
| LEGATO | 0.911 | 0.911 (672) | 0.909 |

**Training overlap is not ruled out.** I have not established what pages each reader was trained on. If a reader saw these pages in training, its figure here is not a fair comparison. Details are in [`june-2026/december-2026-update.md`](june-2026/december-2026-update.md). The pages and their keys are not in this repository; only my scores on them are.

## Test 3: how many corrections does a page need?

If a musician hands a page to one of these systems, how many corrections stand between what it returns and what is printed?

### Method

- **Answer key.** Each piece is a public-domain encoding from the Mutopia Project, engraved with LilyPond. A small engraver (`edit-list-ruler/lib/truth-listener.ily`) writes every note and rest during the same run that draws the page, so the key and the image agree by construction.
- **Image conditions.** The same engraving as a vector PDF, a 300 dpi and a 150 dpi raster, a JPEG at quality 60, a light blur, a simulated flatbed scan, and two simulated phone photographs. Then real scans of the same music in printed editions.
- **Same pixels for every reader.** Each page goes through one preprocessing pass (render at 300 dpi, dewarp, screen for staves) and every reader is given the resulting image.
- **The ruler.** An edit list is the exact, ordered list of changes that turns a reader's output into the answer key: insert a note, delete a note, change a pitch, an accidental, a duration, a tie, merge or split a bar, and so on. The vocabulary is in [`edit-list-ruler/EDITS.md`](edit-list-ruler/EDITS.md); its kinds follow the category list of OMR-NED (Sheet Music Benchmark, 2025).
- **A list counts only when it is proven.** The list is applied to the read and the result is compared with the key again. If anything differs, the number is not reported.
- A wrong duration that pushes ten later notes out of place is one edit, as a person correcting the page would count it.

### Results: Bach, Cello Suite 1, Prélude (42 bars, 657 notes, 2 pages)

Edits needed to reach the key. Lower is better.

<!-- TABLE:s1-prelude -->
| condition | homr 0.7 | copista-28m | copista-2m | LEGATO 2 | Audiveris 5 | Zeus (2026-08-03) | Transcoda 59M | SMT++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| vector | 43 | 11 | 3 | 24 | 243 | 142 | 170 | 1275 |
| r300 | 2 | 15 | 3 | 22 | 27 | 123 | 165 | 1253 |
| r150 | 90 | 9 | 3 | 57 | 65 | 134 | 147 | 1498 |
| jpeg60 | 2 | 3 | 2 | 27 | 27 | 123 | 163 | 1254 |
| blur | 2 | 15 | 5 | 41 | 141 | 193 | 165 | 1254 |
| scan | 44 | 100 | 448 | 27 | 38 | 124 | 140 | 1277 |
| cam1 | 11 | 5 | 79 | 38 | 39 | 115 | 136 | 1275 |
| cam2 | 45 | 17 | 5 | 39 | 230 | 99 | 1336 | 1437 |
| real-becker | 2 | 13 | 12 | 115 | 57 | 99 | 194 | 1546 |
| real-klengel | 145 | 37 | 45 | 203 | 52 | 148 | 1714 | 1525 |
| real-cellofun-clean | 18 | 26 | 13 | 89 | 64 | 215 | 141 | 1310 |
| real-cellofun-edited | 13 | 35 | 39 | 135 | 69 | 183 | 482 | 1865 |
| real-bga1879 | 10 | 11 | 11 | 97 | 204 | 540 | 1667 | 1378 |
<!-- /TABLE:s1-prelude -->

The real-edition rows are scored against the Mutopia key, which follows the Schirmer 1916 text. Where a printed edition differs from it (slurs, a few editorial pitches), that difference is counted against every reader alike.

### Results: other layouts

<!-- TABLE:other -->
**Well-Tempered Clavier I, Prelude 1 (piano, 2 staves, 35 bars, 617 notes)**

| condition | homr 0.7 | copista-28m | copista-2m | LEGATO 2 | Audiveris 5 |
|---|---:|---:|---:|---:|---:|
| vector | 138 | 47 | 49 | not run | 134 |
| r300 | 164 | 45 | 39 | 11 | 128 |
| r150 | 145 | 42 | 52 | not run | 1727 |
| jpeg60 | 162 | 45 | 33 | not run | 135 |
| blur | 164 | 46 | 45 | not run | 1478 |
| scan | 146 | 124 | 147 | not run | 137 |
| cam1 | 146 | 46 | 50 | not run | 169 |
| cam2 | 154 | 47 | 56 | not run | 352 |

**Violin Concerto in E, BWV 1042, first movement (5 staves, 122 bars, 4,808 notes)**

| condition | homr 0.7 | copista-28m | copista-2m | LEGATO 2 | Audiveris 5 |
|---|---:|---:|---:|---:|---:|
| vector | not run | not run | not run | not run | 106 |
| r300 | 749 | 77 | 144 | 573 | 143 |

**Beethoven, Egmont overture (14 staves, 347 bars, 11,711 notes)**

| condition | copista-28m | copista-2m | Audiveris 5 |
|---|---:|---:|---:|
| r300 | 4356 | 4466 | 6120 |
<!-- /TABLE:other -->

### What the numbers say

- **No reader is best everywhere.** On the single-staff cello pages homr needs the fewest corrections on clean images and on three of the five real scans (2 on the Becker scan, 10 on the 1879 plate). On the piano prelude LEGATO 2 needs 11 where every other reader needs 39 or more. On the five-staff concerto copista-28m needs 77, about half of Audiveris and a seventh of LEGATO 2.
- **copista is the most even.** It is within about a dozen edits of the best reader on most cello pages, leads on the 150 dpi page, the first camera page and the Klengel edition, and is ahead on the multi-staff scores. Its weak page is the simulated flatbed scan (100 edits for the large detector, 448 for the small), and the small detector is erratic (79 on one camera page, 5 on the other).
- **LEGATO 2 is steady on rendered pages and loses ground on printed editions.** 22 to 57 edits across the eight rendered conditions, including the simulated scan (27, the best of any reader there); 89 to 203 on the five real scans.
- **Audiveris is sensitive to the image.** 27 edits on the clean 300 dpi page, 141 with a light blur, 243 on the vector PDF of the same engraving, 204 on the 1879 plate.
- **A full orchestral score is out of reach for the readers tried on it.** 4,356 edits at best on 11,711 notes. homr and LEGATO 2 were not run on that piece.
- Transcoda was built for full pages and SMT++ for piano systems; these single-staff cello pages are outside what they were made for, and their columns should be read that way.

### What failed, and what these numbers do not support

- **One piece carries most of the table.** The Prélude is a single-staff, single-voice movement in steady sixteenth notes. A ranking on it is a ranking on that kind of page.
- **Edits are counts, not rates.** 657 notes on the Prélude, 617 on the piano prelude, 4,808 on the concerto movement, 11,711 on the overture.
- **The key records notes and rests** (pitch, length, position, ties, clef). Slurs, articulations, dynamics, fingerings and text are not scored. A reader that reads them well gets no credit here.
- **The simulated scan and camera conditions are simulations.** The real-edition rows are the check on them, and the two do not always agree.
- **LEGATO 2 was run on CPU,** with the decoding settings its model card gives (greedy, repetition penalty 1.1, maximum length 2048), and without the MuseScore rewrite step that the model card applies before its own OMR-NED scoring. Its ABC output was converted with the `abc2xml` shipped in its repository.
- **The Audiveris column cannot be rerun from this repository alone.** Audiveris was called through a private service wrapper. Its outputs are included, so its edit lists can be recomputed.
- **The orchestral row fails one bar check for every reader,** because the piece changes meter and the check assumes one. The lists are still proven against the key.
- **No reader was tuned, prompted or retried.** One run each.
- **A known quirk in the ruler.** On two lists (both copista sizes, 1879 plate) the proof holds, but running the ruler again on the corrected read proposes one further change to how the final chord is grouped. The grouping flag is not one of the fields the proof compares. `tests/test_edits.py` reports these two cases as failures.
- **Not every reader was run on every page.** The tables say "not run" where that is so.

### Reproduce

```
python3.12 -m venv .venv && .venv/bin/pip install pillow numpy
.venv/bin/python edit-list-ruler/tests/test_edits.py
.venv/bin/python edit-list-ruler/rescore.py s1-prelude      # recompute every list whose raw reader outputs are included
.venv/bin/python edit-list-ruler/make_table.py edit-list-ruler/results s1-prelude
```

To rerun a reader on the included pages, install it from its own repository and use the wrapper in `edit-list-ruler/readers/`:

| Reader | Version used | Code licence | Weights licence | Source |
|---|---|---|---|---|
| copista | copisteria at `2be4a9d` (after 1.3.4), detectors 28m and 2m | Apache 2.0 | Apache 2.0 | github.com/kobimusic/copisteria |
| LEGATO 2 | code v2.0, weights `b45b36b` | MIT (`abc2xml.py` LGPL 3.0) | Llama 3.2 Community License (transcriber), AGPL 3.0 (line detector) | github.com/guang-yng/legato, huggingface.co/guang-yang/legato-2 |
| homr | 0.7.0 | AGPL 3.0 | see its repository | github.com/liebharc/homr |
| Audiveris | 5.x | AGPL 3.0 | none (rule-based) | github.com/Audiveris/audiveris |
| Zeus | snapshot `ayce-2026-08-03` | MIT | CC BY-NC-SA | github.com/OmniOMR/zeus, github.com/Jirka-Mayer/ijdar |
| Transcoda | 59M zero-shot v1 | AGPL 3.0 | see its model card | huggingface.co/btrkeks/transcoda-59M-zeroshot-v1 |
| SMT++ | `PRAIG/smt-fp-grandstaff` | MIT | see its model card | github.com/antoniorv6/SMT |

The real-edition scans are not redistributed. They are on IMSLP as items 70851 (Becker, Peters), 36903 (Klengel), 878393 (Cellofun) and 12165 (Bach-Gesellschaft, 1879). The readers' raw outputs for the Klengel and Cellofun scans are left out as well, because those two are modern typesets; their edit lists are in `edit-list-ruler/results/`, and `rescore.py` covers every other row.

## When each run was made

- **June 2026:** the corpus was built, and Audiveris, LEGATO and Transcoda were run on it and on the Sheet Music Benchmark pages (Tests 1 and 2). Claude was run on part of the corpus; that is in the June report only.
- **October to December 2026:** Test 3.
- **December 2026:** homr, copista and LEGATO 2 were run for Tests 1 and 2, with June's pages, keys and scripts unchanged.

## Licence

**CC BY 4.0** for the synthetic corpus (answer keys, manifests and page images). See `june-2026/data/LICENSE-DATA.md`.

**MIT** for the code in `edit-list-ruler/` (the ruler, the reader wrappers, the tests and the two scripts) and in `june-2026/data/code/`. See `LICENSE`.

The MIT licence covers that code only. The Test 3 answer keys and page images come from public-domain Mutopia editions. The files under `edit-list-ruler/reads/` are the unedited outputs of other people's readers. Each reader keeps its own licence (table above), and none of their code or weights is in this repository.

## Sources

- Mutopia Project editions used as answer keys are public domain; each piece's source edition is listed in `edit-list-ruler/results/pieces.md`.
- Sheet Music Benchmark (Martínez-Sevilla et al., 2025), CC BY-NC 4.0: cited and scored in Test 2, not redistributed.
- LEGATO 2: Yang, Zheng, Ebert, Smith, NeurIPS 2026, arXiv 2607.05769.
- LEGATO: Yang et al., 2025, arXiv 2506.19065.
- Transcoda: Dratschuk and Swoboda, 2026, arXiv 2605.10835.
