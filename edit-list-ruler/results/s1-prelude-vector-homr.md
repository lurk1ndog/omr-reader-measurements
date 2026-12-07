# Edit list: s1-prelude / vector (homr)

**PROVEN** · 43 edits · merge_bar 1, split_bar 1, insert_note 28, rest 1, pitch 4, accidental 3, duration 2, tie 2, clef 1

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [26] | pass |
| note_band | FAIL [25, 26] | pass |
| meter_fill | FAIL [26] | pass |

## bar 22
- tie s1@3/8: None -> start
- tie s1@1/2: None -> stop

## bar 24
- merge_bar: bar 24 + bar 25
- accidental s1@5/16: 1 -> 0
- accidental s1@7/16: 1 -> 0
- accidental s1@1/2: 1 -> 0
- rest s1@1: - rest/32

## bar 25
- split_bar: bar 25 at 0
- insert_note s1@0: + D2/2
- insert_note s1@1/16: + A2/2
- insert_note s1@1/8: + D3/2
- insert_note s1@3/16: + F#3/2
- insert_note s1@1/4: + A3/2
- insert_note s1@5/16: + B3/2
- insert_note s1@3/8: + C4/2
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
- pitch s1@0: A4 -> D2
- duration s1@0: 4 -> 2
- clef s1@0: treble -> bass
- insert_note s1@1/16: + G2/2
- pitch s1@1/8: A4 -> B2
- duration s1@1/8: 4 -> 2
- insert_note s1@3/16: + D3/2
- pitch s1@1/4: A4 -> G3
- pitch s1@5/16: A4 -> A3
- insert_note s1@3/8: + B3/2
- insert_note s1@7/16: + G3/2
- insert_note s1@1/2: + C#4/2
- insert_note s1@9/16: + Bb3/2
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + Bb3/2
- insert_note s1@3/4: + Bb3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + G#3/2
- insert_note s1@15/16: + A3/2
