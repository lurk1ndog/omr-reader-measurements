# June 2026 data: the synthetic corpora, the code, and the score files

Scott Thompson. Added December 2026.

This folder holds what stands behind the June 2026 report (`../findings-report-2026-06.md`): the synthetic pages it used, the scripts that made and scored them, and the score files the report's tables were read from. Nothing from June has been rerun or changed, apart from removing local machine paths and working notes. In December 2026 four more readers were scored on the same pages with the same scripts; their score files sit beside June's and the tables are in `../december-2026-update.md`.

## Original work and third-party work

- **Original to this repository:** the 13 synthetic corpora and the retired first scale set (page images and answer keys), the generators that made them, and the scoring scripts.
- **Third-party:** every reader measured. Audiveris, LEGATO, Transcoda and Claude are other people's systems, run as published. I did not train any of them.
- **Third-party:** the SMB-dataset pages (Sheet Music Benchmark, Martínez-Sevilla et al., 2025) and the OMR-NED metric that came with that benchmark. The pages and their answer keys are not in this repository; get them from the benchmark's authors. Only my scores on them are here.

## The corpora

Each corpus changes one thing at a time and holds the rest still. Every pair is a page image (PNG) and its answer key (MusicXML). The keys were written with music21 9.9.1 and the images were rendered from the keys with MuseScore's command-line renderer, so the key and the image agree by construction.

| Folder | Axis in the report | Pairs |
|---|---|---|
| `corpora/pitch-scales` | Pitch (scales) | 864 |
| `corpora/rhythm` | Rhythm | 181 |
| `corpora/broken-intervals` | Broken intervals | 4,032 |
| `corpora/arpeggios` | Arpeggios | 1,440 |
| `corpora/layout` | Layout | 144 |
| `corpora/structural-changes` | Structural changes | 120 |
| `corpora/double-stops` | Double-stops | 2,880 |
| `corpora/scale-in-chords` | Scale-in-chords | 192 |
| `corpora/chord-qualities` | Chord-qualities | 432 |
| `corpora/polyphony` | Polyphony | 96 |
| `corpora/articulations` | Articulations | 28 |
| `corpora/dynamics` | Dynamics | 36 |
| `corpora/ornaments` | Ornaments | 21 |
| `corpora/retired-scales-v0` | v0 single-measure scales (retired; see the report) | 1,152 |

Each folder has a `manifest.jsonl` with one line per pair: its id, the settings that produced it (key, clef, direction and so on), and the paths of its key and its image.

**The page images are not in the repository** because together they are about 1.6 GB. They are attached to the GitHub release as one zip per corpus, named `june-2026-images-<folder>.zip`. Unzip a file inside `corpora/` and each image lands at the path its manifest gives.

The images can also be made again from the keys with the generators, given MuseScore on the command line as `mscore`.

## The code

`code/` is the code as it was run in June. It is a record, not a packaged tool.

- `code/generators/` makes each corpus (one script per corpus).
- `code/scripts/score_musicxml.py` is the note-accuracy scorer. `score_dyads.py` scores the chord axes and `score_symbols.py` scores the symbol axes. The `*_batch.py` scripts run them over a whole corpus. `score_omr_ned_batch.py` computes OMR-NED with the `musicdiff` package (version in `code/requirements-omrned.txt`).
- `code/runners/` holds the thin wrappers that call each reader. The readers themselves, and their model weights, are not included.

Things to know before running it:

- The scripts expect the corpora at `~/omr-evaluation/ground-truth/musicxml/<name>-pairs/<version>/` and write runs to `~/omr-eval/data/scale_runs/`. Those were the working paths in June. Most scripts take `--corpus` or `--corpus-root` to point elsewhere.
- Several docstrings say "See SPEC". Those were working notes and are not included.
- The Claude wrapper calls a paid API and needs your own key.

## The score files

`results/<corpus>/<reader>/` holds June's score files, and the December ones in the folders `homr`, `copista-28m`, `copista-2m` and `legato-2`. The raw reader outputs are not included.

- `results.jsonl` and `aggregate.json`: note accuracy, one line per pair and the summary.
- `dyad_results.jsonl` and `dyad_aggregate.json`: the chord scorer (chord axes only).
- `symbol_results.jsonl` and `symbol_aggregate.json`: symbol recall (symbol axes only).
- `omrned_results.jsonl` and `omrned_aggregate.json`: OMR-NED.

How the folders map to the report's columns:

- **Transcoda** in the report is the `transcoda_beam3` folder (beam 3, the setting its authors report). The `transcoda` folder is an earlier greedy run, kept for the record.
- **Rhythm:** the report's Audiveris and LEGATO figures are the `audiveris-divfix` and `legato-dotpatch` folders. Both fix a fault in my own conversion step, not in the reader; the report explains each. The unpatched runs are in `audiveris` and `legato`.
- **Claude** has score files only for pitch and rhythm, as the report says.
- **`results/smb-dataset`** holds my OMR-NED scores for June's three readers and December's four on the SMB-dataset pages. Pages show as errors when the reader returned nothing usable, and thirteen of the 685 pages have no usable answer key at all; the report gives the counts.

Where a reader returned nothing for a pair, the per-pair file records it. Some `aggregate.json` files count only the pairs that produced output, so their `n` can be smaller than the corpus; the report states which figures include failures and which do not.

## Licence

The code in `code/` is under the repository's MIT licence. The corpora (answer keys, manifests and page images) are under CC BY 4.0: use them for anything, with credit. See `LICENSE-DATA.md` in this folder.
