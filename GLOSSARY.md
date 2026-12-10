# Glossary

Definitions of the terms used in this repository, for readers who know music or software but are new to music reading software. Each entry says what the term means here; where a term comes from someone else's work, the entry says whose. Everyday music words (staff, clef, bar) and the licences are not covered; the README lists the licences.

## The task

- **OMR (optical music recognition).** Turning a picture of sheet music into a file a computer can play, edit or search. It is to music what OCR is to text.
- **Reader.** The word this repository uses for any system that does OMR. The June report calls the same thing an "engine".
- **Answer key (also "ground truth" or "key").** The correct music file for a page. A read is scored by comparing it with the key.
- **Pair.** One page image together with its answer key.
- **Run as published.** Every reader here is someone else's work, installed and run the way its authors released it. Nothing was retrained or tuned to these pages.

## The pages

- **Corpus (plural: corpora).** A set of pairs built for one purpose.
- **Synthetic page.** A page made by software from a music file, as opposed to a scan or photograph of printed paper. The answer key is exact because the page was drawn from it.
- **Isolation corpus, or axis.** A synthetic corpus in which one thing varies and everything else is held still, so a low score can be traced to one cause. The 13 used here are listed in the next section.
- **Real scanned page.** A scan of a printed edition. Its answer key was made by people and can contain its own mistakes or choices.
- **SMB (Sheet Music Benchmark).** A public benchmark by Martínez-Sevilla and colleagues (2025, arXiv 2506.10488). It has three parts: a dataset, a scoring method (OMR-NED, below) and a test procedure with a baseline model. It is third-party work.
- **SMB-dataset.** The pages from that benchmark: 685 scans of printed pages with answer keys, covering solo lines, piano music and string quartets. 672 of the keys convert to the format the scorer needs, so results here are over 672 pages. The pages are licensed for non-commercial use and are not copied into this repository.
- **Image condition.** In Test 3, the same engraved page delivered eight ways: `vector` (a PDF with no pixels), `r300` and `r150` (images at 300 and 150 dots per inch), `jpeg60` (a compressed image), `blur`, `scan` (a simulated flatbed scan) and `cam1` and `cam2` (simulated phone photographs). Rows named `real-...` are scans of printed editions.
- **Mutopia Project.** A library of public-domain music files, the source of the Bach answer keys in Test 3.
- **IMSLP.** A public library of scanned scores, the source of the printed editions in Test 3.
- **PDMX.** A large public collection of music files. Several readers were trained on pages rendered from it.

## The 13 isolation corpora

| Corpus | What varies |
|---|---|
| Pitch (scales) | Scales across keys, clefs and registers: can it read where a note sits on the staff |
| Rhythm | Note lengths, rests, ties and triplets |
| Broken intervals | Two notes played one after the other, with leaps of growing size |
| Arpeggios | The notes of a chord played one after another, over one to three octaves |
| Layout | The same notes spread over one to four lines of music |
| Structural changes | A change of clef or key partway through |
| Double-stops | Two notes sounding at once |
| Scale-in-chords | Three-note and four-note chords built on each step of a scale |
| Chord-qualities | Chord types: major, minor, diminished, augmented and sevenths |
| Polyphony | Two independent melodic lines on one staff |
| Articulations | Marks on single notes: staccato, accent, tenuto, marcato |
| Dynamics | Loudness marks, hairpins, sforzando and fermatas |
| Ornaments | Trills, mordents and turns |

## The scores

- **Note accuracy.** The share of notes a reader got right, by comparing its notes with the key's in order. **Pitch accuracy** asks whether each note is the right note; **rhythm accuracy** asks whether it has the right length.
- **Chord-aware score (called "dyad accuracy" in the score files).** Used where notes sound together. A chord counts only if every note in it was read, in the right octave, as sounding at the same time. A reader that lists the right notes one after another scores zero.
- **Symbol recall.** For marks that are not notes (a staccato dot, a trill): of the marks printed, the share the reader reproduced.
- **OMR-NED (OMR normalized edit distance).** The scoring method that came with the Sheet Music Benchmark. An error rate: 0 is a perfect read, 1 is entirely wrong, lower is better. Explained in full in the next section.
- **No output, or failure.** A page for which a reader returned nothing, or returned a file the scorer could not open.
- **Counting failures (the June report says "failure-inclusive").** A failed page is scored as entirely wrong and stays in the average. This is the stricter view.
- **Only pages read (the June report says "transcribed-only").** Failed pages are left out of the average. This flatters a reader that stays silent on hard pages.
- **Pages all readers read (the June report says "common-denominator").** The average over only those pages for which every reader returned something, for a like-for-like comparison.
- **Edit list.** In Test 3, the exact ordered list of corrections that turns a read into the answer key: insert a note, delete a note, change a pitch, and so on. The vocabulary is in [`edit-list-ruler/EDITS.md`](edit-list-ruler/EDITS.md).
- **Edit-list ruler.** The Test 3 scoring method: the score for a page is the number of edits in its list. A list counts only if applying it to the read reproduces the key exactly.

## OMR-NED in detail

OMR-NED was introduced with the Sheet Music Benchmark (Martínez-Sevilla and colleagues, 2025) and is also used in the LEGATO papers. It is third-party work. Here it is computed with the open-source tool musicdiff, version 5.2.

**What it counts.** Both the read and the answer key are broken into the symbols a person would see on the page: noteheads, accidentals, beams, rests, clefs, key and time signatures, barlines, dynamics and so on. The score is the number of symbols that must be inserted or deleted to turn the read into the key, divided by the number of symbols in both:

> OMR-NED = (insertions + deletions) / (symbols in the read + symbols in the key)

**Why it is used.** It works on printed symbols, not on a file format, so a reader that writes MusicXML can be compared with one that writes ABC or `**kern`. It also breaks down by kind of symbol (notes, rests, accidentals and so on).

**A wrong symbol costs two.** A symbol that is read wrongly is counted as one deletion plus one insertion. A 2/4 time signature read as 3/4 is two edits.

**Worked example.** The key has five symbols: a treble clef, a 4/4 time signature and three quarter notes, C, E and G. The read has four: the clef, the time signature, C, and then F where the E should be; the G is missing.

- E read as F: one deletion and one insertion, 2 edits.
- G missing: 1 edit.
- OMR-NED = 3 / (4 + 5) = 0.33.

**How to read a figure.** 0 means the read matches the key symbol for symbol. A blank read scores 1, because every symbol has to be inserted. A reader can also do badly by inventing symbols that are not on the page. The figures are not percentages of notes right, and they cannot be set against the note-accuracy figures directly.

**How pages are averaged here.** Each page gets its own OMR-NED and the figure reported for a corpus is the mean over its pages. Some other reports add up the edits and the symbols over a whole set before dividing, which weights long pages more heavily. Figures made the two ways are not directly comparable.

**Failed pages.** A page with no usable read has no score of its own. The tables give up to three views: the page counted as 1 (entirely wrong), the page left out, and the average over only the pages every reader read. The first is the stricter view and is the headline one.

**Known blind spots.**

- **Staff grouping.** If the key writes two voices on one staff and a reader writes them as two staves or two parts, OMR-NED charges heavily for the difference even when nearly every note is right. This affects Transcoda and LEGATO 2 on the polyphony corpus; their chord-aware scores are the ones to use there.
- **Format conversion.** A reader that writes ABC or `**kern` has its output converted to MusicXML before scoring. Anything lost or changed in that conversion counts against the reader.
- **The key is taken as correct.** On real scans, where a printed page and its answer key differ, the difference is charged to every reader alike.

## The readers

- **Audiveris.** A long-standing open-source reader built from hand-written rules and classical image processing, with no single learned model doing the whole job.
- **LEGATO.** A learned model by Yang and colleagues (2025, arXiv 2506.19065) that takes a page image and writes the music as ABC text.
- **LEGATO 2.** Its successor from the same group (arXiv 2607.05769), released in late 2026.
- **Transcoda.** A learned model by Dratschuk and Swoboda (2026, arXiv 2605.10835), trained only on synthetic pages, that writes `**kern` text. It was built for full pages.
- **homr.** An open-source reader built on vision transformers, installed from the Python package index.
- **copista.** A reader from KobiMusic (the code repository is called copisteria). It comes in two sizes named after the size of the part that finds symbols on the page: **copista-28m** and **copista-2m**.
- **Zeus.** Another open OMR system, measured in Test 3 from a snapshot dated 3 August 2026.
- **SMT++.** The full-page version of the Sheet Music Transformer, built for piano music. A different model from LEGATO and from a different group.
- **Claude.** A general-purpose AI model that accepts images. It was tried on two corpora in June with no special training for music; those results are partial.

## How readers work

- **Rule-based.** Built from steps a person wrote by hand: find the staff lines, find the symbols, assemble them.
- **Learned model, or end-to-end model.** A single trained network that goes from the picture straight to the music file.
- **Weights.** The numbers a learned model acquired in training. Publishing the weights is what lets someone else run the model.
- **Parameters.** How many such numbers a model has; a rough measure of its size. "28m" means about 28 million.
- **Detector.** The part of a reader that locates symbols on the page before anything interprets them.
- **Training data.** The pages a learned model was shown while it was being built. If a test page was among them, the test is not a fair one; this is called **training overlap**.
- **Zero-shot.** Using a general model on a task with no training for that task.
- **Decoding: greedy and beam search.** Two ways a learned model writes its output. Greedy takes the single most likely next piece each time. Beam search keeps a few candidates alive and picks the best overall; "beam-3" keeps three.

## File formats and tools

- **MusicXML.** The most widely supported file format for exchanging written music between programs.
- **ABC.** A compact text format for music. LEGATO and LEGATO 2 write it, and it is converted to MusicXML before scoring.
- **`**kern` (Humdrum).** A compact text format common in music research. The SMB answer keys and Transcoda's output use it.
- **music21.** A Python library for working with music files. It wrote the synthetic answer keys and is used by the scoring scripts.
- **MuseScore.** A free notation program. It drew the synthetic page images from the answer keys.
- **LilyPond.** A free music engraving program. It drew the Bach pages in Test 3.
