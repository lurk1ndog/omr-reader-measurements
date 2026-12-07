# The edit vocabulary

An **edit list** is the exact, ordered list of changes that turns a reader's output into the answer key. It is the one definition of "a correction" the whole chain uses. A list counts only when it is **PROVEN**: `apply(read, edits)` followed by `diff(applied, key)` is empty, note for note, on every field the key records. Code: `lib/edits.py` (model, emitter, apply, diff, proof), `lib/bartests.py` (bar unit tests), `tests/test_edits.py` (every path), `rescore.py` (recomputes every stored list from the readers' raw outputs).

Written Sat 2026-10-24. Kinds follow the OMR-NED category list of the Sheet Music Benchmark (2025) so our counts compare to published numbers; the mapping is in the last column.

## The model (step 1b, Sat 2026-10-24 evening: staves, voices, systems)

A read is a list of bars; a bar is a set of events. An event is a note or a rest with: `rest`, `grace`, `step`, `alter`, `octave`, `units` (32 = whole, 8 = quarter, 2 = 16th), **`pos`** (bar-relative position in whole notes, explicit), **`staff`** (1-based, top to bottom within the system), **`voice`** (the format's own voice id, `-` if none), `chord` (shares an earlier event's position), `tie` (`start` / `stop` / `both` / none), `clef` (the clef in force). Bars also carry the read's `key` (fifths) and `time` (beats, beat type). Systems need nothing of their own: a lost system is lost bars, which the bar edits cover.

Every loader computes positions from its own format's timing: the LilyPond listener writes them; MusicXML durations with `<backup>` and `<forward>` give them; kern spines give them. **`apply` keeps a stream consistent**: an insert, delete or duration edit shifts every later event of the same (staff, voice) in that bar by the change, so a wrong duration that moves ten later notes is one edit, as a person would count it. The emitter decides per edit whether the shift applies (`shift: true/false`), and it stops shifting once something later in the stream is already right. A `move` kind exists for the residue a stream rule cannot explain; it is counted like any other kind.

## Every edit

`{bar, kind, staff, pos, match, ordinal, from, to, shift}`. `bar` is 1-based, as the model stands at the moment the edit is applied (the emitter simulates each edit as it goes, so an edit list is a program, not a description). An event is addressed by its staff, its position, its identity (`match`: rest, or step and octave) and, when a reader wrote twins, its `ordinal` among them. Bar edits: `split_bar` has `at` (a position); `merge_bar` has `offset` (how far the second bar's events move: the first bar's declared meter, else a full meter when the two do not fit in one bar, else the first bar's content length). Order: bar edits first, then bar by bar and staff by staff in position order, then a residue pass that fixes in place whatever the stream rules left, then time signatures.

| kind | what it changes | example | OMR-NED category |
|---|---|---|---|
| `merge_bar` | bar and the bar after it become one | `{bar: 15, kind: merge_bar, offset: "1"}` (the read put a barline where none is printed) | barline |
| `split_bar` | the events from position `at` on become a new bar after this one; `at: 0` opens an empty bar | `{bar: 11, kind: split_bar, at: "1"}` (the read missed a barline) | barline |
| `insert_note` | a note the read missed; `shift` says whether the rest of its stream moves on | `{bar: 33, kind: insert_note, staff: 1, pos: "9/16", shift: true, to: {step: A, alter: 0, octave: 3, units: "2"}}` | note (insertion) |
| `delete_note` | a note the read invented, removed | `{bar: 7, kind: delete_note, staff: 1, pos: "5/16", match: {step: E, octave: 3}, from: {...}}` | note (deletion) |
| `rest` | a rest inserted (`from` null) or deleted (`to` null) | `{bar: 10, kind: rest, staff: 2, pos: "0", from: {rest: true, units: "2"}, to: null}` | rest |
| `pitch` | step and/or octave of a note | `{bar: 5, kind: pitch, staff: 1, pos: "3/16", match: {step: B, octave: 3}, from: {step: B, octave: 3}, to: {step: C, octave: 4}}` | pitch |
| `accidental` | the alteration of a note (sounding, key signature included) | `{bar: 3, kind: accidental, staff: 1, pos: "1/16", match: {...}, from: 0, to: 1}` | accidental |
| `duration` | the written length (type, dots, tuplet, as units); `shift` as for inserts | `{bar: 7, kind: duration, staff: 1, pos: "0", match: {...}, shift: true, from: "4", to: "2"}` | beams/flags, dots |
| `tie` | tie start/stop on a note | `{bar: 22, kind: tie, staff: 1, pos: "3/8", match: {...}, from: null, to: "start"}` | tie |
| `chord` | whether a note shares an earlier note's position | `{bar: 42, kind: chord, staff: 1, pos: "0", match: {...}, from: false, to: true}` | note head |
| `grace` | whether a note is a grace note | `{bar: 4, kind: grace, staff: 1, pos: "1/8", match: {...}, from: true, to: false}` | grace |
| `clef` | one clef symbol: this event and every following event of the staff still carrying the wrong clef, across bars, until the read's own next change | `{bar: 31, kind: clef, staff: 1, pos: "0", match: {...}, from: "tenor", to: "bass"}` | clef |
| `move` | a note at the wrong position with no duration to blame (the residue kind); `shift` as for inserts | `{bar: 9, kind: move, staff: 1, pos: "25/32", match: {...}, shift: true, from: "25/32", to: "3/4"}` | (none; reported apart) |
| `key_signature` | the bar's key signature (fifths) | `{bar: 1, kind: key_signature, from: 0, to: 1}` | key |
| `time_signature` | the bar's declared meter | `{bar: 38, kind: time_signature, from: [2, 4], to: [4, 4]}` | time |

Not in the vocabulary yet: slurs, articulations, ornaments, dynamics, directions, text (the key does not record them).

## What the proof compares

Per bar, the multiset of `(staff, position, rest, grace, step, alter, octave, units, tie, clef)`; and the bar count. **Not compared:** voice (stem direction is engraving, not content), key signature (the key records none), time signature beyond its ratio (a `time_signature` edit is emitted when the read's declared meter differs from the key's modal bar length, spelled on the read's own beat type). Staves are matched by index, top to bottom: a reader that swaps two staves pays for it in inserts and deletes, as a person would have to re-enter the notes.

## Bar unit tests (`lib/bartests.py`)

Mechanical, no judgment, over any read:

- `bar_count`: as many bars as the key.
- `bar_lengths`: every bar ends where the key's bar ends (so pickup and final bars are as the key defines them).
- `note_band`: per bar, the event count is within 25% (at least 1) of the key's.
- `meter_fill`: key-free; every bar fills the meter in force (its own time signature if declared, else the meter given); the first and last bars may be short. Limitation: a piece whose meter changes mid-way (Egmont) fails this test on the bars in the other meter, key and read alike.

The applied read must pass all four; that is part of PROVEN. On a raw read they are the first scoreboard.

## Loader rule for MusicXML positions

Positions come from each (staff, voice) as its own stream from the bar's start, plus any `<forward>` that names a voice; `<backup>` is ignored (`lib/musicxml.py`, `MXL_POSITIONS=backup` restores strict MusicXML timing). Reason: homr's backups do not add up (and it declares 5/4 on a 4/4 page) while its per-voice note order is right; Audiveris agrees with itself under both rules (Prélude 27 = 27, WTC 128 = 128, concerto 143 = 143). Under strict timing homr's correct piano read cost 162 `move` edits; under the voice rule it costs 13.

## How the emitter finds the edits

1. A global alignment per staff (lib/score.py's banded Needleman-Wunsch on pitch) gives each read note a truth bar; each read bar keeps the truth bars that hold a real share of its paired notes; the rest are assigned to their nearest neighbour in time. That vote fixes the bar structure (merges, splits, empty bars).
2. Then bar by bar, staff by staff, the notes are paired again **locally**, with a position term added to the pitch cost, so a bar of repeated figures pairs each note with the one at its own place. Rests and grace notes are paired by exact position and length, then by order.
3. Paired events get field edits; unpaired truth events are inserts; unpaired read events are deletes. A residue pass then fixes in place whatever the stream rules left wrong, so a list is always proven; the residue is counted honestly as inserts and deletes.

## Rules learned writing it

- The key's two-voice bars (Prélude 33 to 36) hold invisible skips the listener does not record, which is why step 1 could not derive positions from voices and step 1b stores them instead.
- A reader's duplicate notes (two identical notes at one position, which Transcoda emits on scans) made position-plus-pitch addressing ambiguous; the `ordinal` field fixed it.
- Shifting a stream on every edit re-broke notes already fixed when several read notes sat at one position; the emitter now decides the shift per edit.
- homr labels every tie on the piano page as a slur (134 `tie` edits on WTC I Prelude 1 under every condition); apart from that it reads the vector page with 4 edits and the 300 dpi page with 31. On the five-staff concerto it falls behind Audiveris (749 vs 143 at 300 dpi): 24 merged bars and hundreds of inserts and deletes, the staves read independently.
- Audiveris on the piano page (WTC I Prelude 1, 300 dpi) reads bar 1's upper staff as two rests and four notes starting at 11/16: a real reader failure, verified against its raw MusicXML, not a loader fault. 128 edits on 617 notes is its honest score there; on the five-staff concerto it needs 143 on 4,808 notes.
- Audiveris drops the second voice in those bars entirely (the pedal A's): 24 of the 26 edits on a clean 300-dpi raster are those inserts. That is the reader, not the image.
- Audiveris does emit the bar 22 tie; an earlier loader predated tie support, which is why the first lists had 2 `tie` edits. The ruler now reads Audiveris's own MusicXML (`lib/musicxml.py`), so its clean-page list is 24 edits, all the dropped second voice.
- An edit list that is not proven is not reported as a list (`render_md` prints the residual diff instead).
