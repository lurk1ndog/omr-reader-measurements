# December 2026 update: four more readers on the June pages

Scott Thompson, December 2026

The June 2026 report (`findings-report-2026-06.md`) measured Audiveris, LEGATO and Transcoda on 13 synthetic corpora and on the SMB-dataset pages. This update adds four more readers: homr, copista with its two detector sizes, and LEGATO 2. The pages, the answer keys and the scoring scripts are the June ones, unchanged. The June columns are copied from the June report; those three readers were not run again.

None of these models were trained for this work. Every one is someone else's, run as its authors released it.

Terms are explained in [`GLOSSARY.md`](../GLOSSARY.md).

## What was run

| Reader | Version | How it was run |
|---|---|---|
| homr | 0.7.0 (pip) | Its command line, one page at a time, default settings |
| copista-28m | copisteria at commit `2be4a9d`, 28m detector | Its pipeline, one page at a time, default settings |
| copista-2m | copisteria at commit `2be4a9d`, 2m detector | The same, with `--detector 2m` |
| LEGATO 2 | weights `guang-yang/legato-2`, code at commit `5dd07d9` | The model card's default decoding (greedy, repetition penalty 1.1, maximum length 2048). Run on CPU; its published figures were made on a GPU. Its ABC output was converted to MusicXML with abc2xml |

All four ran on one Apple-silicon laptop with no paid service. Each reader was given each page's image file as it sits in the corpus, with no preprocessing and no tuning to these pages.

**Pages with no usable read.** A page counts as a failure when the reader returned nothing, or returned output the scorer could not read.

| Reader | 13 corpora (10,466 pages) | SMB pages with a key (672) |
|---|---|---|
| homr 0.7 | 276 | 1 |
| copista-28m | 18 | 0 |
| copista-2m | 13 | 0 |
| LEGATO 2 | 430 | 12 |

## The isolation matrix

Read the same way as the June table. Rows marked *(chord)* use the chord-aware score (a chord counts only if all its notes are read, in the right octave, at the same time), with a failed page counted as zero. The other rows are note-level accuracy over the pages each reader returned a scoreable read for: pitch accuracy everywhere except the rhythm row, which is rhythm accuracy. A dagger marks a cell where some pages are left out for that reason; the next table counts them.

| Axis | Pairs | Audiveris | LEGATO | Transcoda | homr 0.7 | copista-28m | copista-2m | LEGATO 2 |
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

†Pages left out of that cell (no scoreable read): copista-28m pitch (scales) 18; copista-2m pitch (scales) 12; LEGATO 2 pitch (scales) 9; LEGATO 2 rhythm 29; LEGATO 2 broken intervals 54; LEGATO 2 arpeggios 286; LEGATO 2 layout 28; LEGATO 2 structural changes 4. Audiveris arpeggios leaves out 288, as in the June report.

**The same note rows, counting every page.** A page with no scoreable read counts as zero. The June readers' figures here are recomputed from the June score files, so some differ from the June table above.

| Axis | Pairs | Audiveris | LEGATO | Transcoda | homr 0.7 | copista-28m | copista-2m | LEGATO 2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pitch (scales) | 864 | **99.9%** | 68.0% | 59.6% | 76.8% | 91.0% | 88.6% | 82.7% |
| Rhythm | 181 | 83.5% | 74.0% | 91.1% | **98.5%** | 97.0% | 93.4% | 77.8% |
| Broken intervals | 4,032 | **99.9%** | 71.9% | 69.7% | 89.8% | 96.0% | 96.7% | 86.5% |
| Arpeggios | 1,440 | 80.0% | 70.5% | 61.6% | 90.6% | **98.2%** | 97.3% | 73.8% |
| Layout | 144 | 91.6% | 80.3% | 60.6% | 96.6% | 97.2% | **97.4%** | 64.1% |
| Structural changes | 120 | 85.0% | 70.2% | 75.0% | **99.3%** | 96.6% | 83.7% | 90.6% |

## Symbol axes (recall)

Did the reader reproduce the mark? Same scorer as June. For dynamics the scorer reports fermatas separately from the dynamic marks and hairpins, which it scores together as one stream.

| Symbol axis | Pairs | homr 0.7 | copista-28m | copista-2m | LEGATO 2 |
|---|---:|---|---|---|---|
| Articulations | 28 | staccato 100%, accent 100%, tenuto 100%, marcato 0% | staccato 100%, accent 100%, tenuto 100%, marcato 98% | staccato 100%, accent 100%, tenuto 100%, marcato 100% | staccato 100%, accent 100%, tenuto 100%, marcato 100% |
| Dynamics | 36 | fermata 100%, marks and hairpins 0% | fermata 100%, marks and hairpins 72% | fermata 100%, marks and hairpins 78% | fermata 100%, marks and hairpins 81% |
| Ornaments | 21 | trill 100%, mordent 0%, turn 0% | trill 100%, mordent 98%, turn 0% | trill 100%, mordent 100%, turn 0% | trill 100%, mordent 98%, turn 48% |

The June report gives the same axes for Audiveris, LEGATO and Transcoda in words; see its symbol table.

## OMR-NED on the 13 corpora

OMR-NED is an error rate: lower is better, 0 is a perfect read. As in June, a page with no scoreable read counts as a full miss (1.0). The June columns are copied from the June report.

| Corpus | Pairs | Audiveris | LEGATO | Transcoda | homr 0.7 | copista-28m | copista-2m | LEGATO 2 | Only pages read, where it differs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Pitch (scales) | 864 | 0.040 | 0.429 | 0.306 | 0.269 | 0.149 | 0.185 | 0.127 | LEGATO 2 0.118 (9 not read) |
| Rhythm | 181 | 0.235 | 0.450 | 0.078 | 0.194 | 0.091 | 0.119 | 0.268 | LEGATO 2 0.128 (29 not read) |
| Broken intervals | 4,032 | 0.025 | 0.346 | 0.242 | 0.146 | 0.032 | 0.026 | 0.100 | LEGATO 2 0.087 (54 not read) |
| Arpeggios | 1,440 | 0.232 | 0.373 | 0.366 | 0.218 | 0.080 | 0.094 | 0.267 | LEGATO 2 0.085 (286 not read) |
| Layout | 144 | 0.071 | 0.304 | 0.275 | 0.060 | 0.020 | 0.022 | 0.295 | LEGATO 2 0.124 (28 not read) |
| Structural changes | 120 | 0.146 | 0.392 | 0.256 | 0.032 | 0.028 | 0.140 | 0.073 | LEGATO 2 0.032 (5 not read) |
| Double-stops | 2,880 | 0.037 | 0.900 | 0.256 | 0.189 | 0.057 | 0.062 | 0.118 | homr 0.7 0.154 (120 not read); LEGATO 2 0.117 (1 not read) |
| Scale-in-chords | 192 | 0.009 | 0.899 | 0.186 | 0.278 | 0.021 | 0.023 | 0.035 | homr 0.7 0.038 (48 not read); LEGATO 2 0.030 (1 not read) |
| Chord-qualities | 432 | 0.096 | 0.808 | 0.198 | 0.343 | 0.066 | 0.069 | 0.132 | homr 0.7 0.124 (108 not read); LEGATO 2 0.094 (18 not read) |
| Polyphony | 96 | 0.006 | 0.694 | 0.921⚠ | 0.063 | 0.017 | 0.029 | 0.504⚠ |  |
| Articulations | 28 | 0.019 | 0.254 | 0.146 | 0.066 | 0.017 | 0.030 | 0.000 |  |
| Dynamics | 36 | 0.056 | 0.176 | 0.074 | 0.073 | 0.043 | 0.049 | 0.009 |  |
| Ornaments | 21 | 0.039 | 0.512 | 0.212 | 0.125 | 0.055 | 0.053 | 0.057 |  |

⚠ The June report explains why Transcoda's polyphony figure is not comparable: it writes the two voices as two staves where the key has one, and OMR-NED penalises the grouping. The same applies to LEGATO 2 here: it wrote two or more parts on 94 of the 96 polyphony pages, where the key and the other three new readers have one. Use its chord score (81.4%) for polyphony, not this figure.

## SMB-dataset: 685 real scanned pages

The pages and answer keys are from the Sheet Music Benchmark (Martínez-Sevilla et al., 2025), which is also where OMR-NED comes from. 672 pages have a key that converts to MusicXML; those are the pages scored. Lower is better.

| Reader | Counting a failure as a full miss (672 pages) | Only pages it read (pages) | Pages all 7 read (429 pages) |
|---|---:|---:|---:|
| copista-28m | 0.180 | 0.180 (672) | 0.170 |
| copista-2m | 0.212 | 0.212 (672) | 0.197 |
| homr 0.7 | 0.371 | 0.371 (671) | 0.378 |
| LEGATO 2 | 0.449 | 0.439 (660) | 0.407 |
| Audiveris | 0.561 | 0.424 (512) | 0.425 |
| Transcoda | 0.837 | 0.804 (560) | 0.804 |
| LEGATO | 0.911 | 0.911 (672) | 0.909 |

The first two columns for Audiveris, Transcoda and LEGATO match the June report. The last column differs slightly from June's, which used the 436 pages its three readers all read.

## What these numbers do not support

- **Training overlap is not ruled out.** I have not established what pages each new reader was trained on. copista's documentation describes training on pages rendered from PDMX scores and does not mention the SMB-dataset, but it does not state what its detectors were trained on. If a reader saw SMB pages in training, its SMB figure is not a fair comparison.
- **The synthetic pages are short single-staff snippets.** A reader built for full pages may read them worse than it reads real music. The June report makes the same point about Transcoda.
- **LEGATO 2 ran on CPU** with the model card's default decoding. Its authors' figures were made on a GPU; any difference that makes is not measured here.
- **A scorer limit counts against copista on pitch scales.** On 18 copista-28m pages and 12 copista-2m pages the reader returned a file, but it marks a note as unpitched and June's note scorer cannot read that. Those pages are left out of the first table and count as zero in the second. The same happens on one copista-2m polyphony page.
- **The June readers were not rerun.** The Audiveris, LEGATO and Transcoda columns are the versions measured in June, not any newer release.
- **One run each.** No repeat runs, no error bars.

## Where the score files are

`data/results/<corpus>/<reader>/` holds each new reader's score files beside the June ones, under the folder names `homr`, `copista-28m`, `copista-2m` and `legato-2`. The readers' raw outputs are not included.
