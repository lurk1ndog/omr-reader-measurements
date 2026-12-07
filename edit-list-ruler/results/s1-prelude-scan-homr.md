# Edit list: s1-prelude / scan (homr)

**PROVEN** · 44 edits · split_bar 1, insert_note 16, pitch 16, accidental 8, tie 2, clef 1

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [41] | pass |
| bar_lengths | FAIL ['count'] | pass |
| note_band | FAIL [41, 'count'] | pass |
| meter_fill | pass | pass |

## bar 22
- tie s1@3/8: None -> start
- tie s1@1/2: None -> stop

## bar 24
- accidental s1@7/16: 1 -> 0
- accidental s1@1/2: 1 -> 0

## bar 25
- split_bar: bar 25 at 5/16
- pitch s1@0: B3 -> D2
- clef s1@0: treble -> bass
- pitch s1@1/16: E4 -> A2
- pitch s1@1/8: G4 -> D3
- insert_note s1@3/16: + F#3/2
- insert_note s1@1/4: + A3/2
- pitch s1@5/16: B4 -> B3
- pitch s1@3/8: E5 -> C4
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + B3/2
- insert_note s1@9/16: + G3/2
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + C3/2
- insert_note s1@3/4: + B2/2
- insert_note s1@13/16: + G2/2
- insert_note s1@7/8: + A2/2
- insert_note s1@15/16: + B2/2

## bar 26
- pitch s1@0: F5 -> D2
- pitch s1@1/16: G5 -> G2
- pitch s1@1/8: E5 -> B2
- pitch s1@3/16: A5 -> D3
- accidental s1@3/16: 1 -> 0
- pitch s1@1/4: G5 -> G3
- accidental s1@1/4: -1 -> 0
- pitch s1@5/16: F5 -> A3
- pitch s1@3/8: G5 -> B3
- accidental s1@3/8: -1 -> 0
- pitch s1@7/16: G5 -> G3
- accidental s1@7/16: -1 -> 0
- pitch s1@1/2: F5 -> C4
- accidental s1@1/2: 0 -> 1
- pitch s1@9/16: E5 -> B3
- accidental s1@9/16: 1 -> -1
- pitch s1@5/8: F5 -> A3
- insert_note s1@11/16: + Bb3/2
- insert_note s1@3/4: + Bb3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + G#3/2
- insert_note s1@15/16: + A3/2
