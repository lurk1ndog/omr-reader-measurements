# Edit list: s1-prelude / cam1 (audiveris)

**PROVEN** · 39 edits · insert_note 30, delete_note 1, rest 1, pitch 2, accidental 1, duration 4

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [29, 33, 34, 35, 36] | pass |
| note_band | FAIL [34, 35] | pass |
| meter_fill | FAIL [29, 33, 34, 35, 36] | pass |

## bar 29
- insert_note s1@0: + D2/4

## bar 33
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 34
- insert_note s1@1/16: + A3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@5/16: + A3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 35
- insert_note s1@1/16: + A3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@3/8: + A3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 36
- insert_note s1@1/16: + A3/2
- delete_note s1@1/4: - F#3/2
- pitch s1@1/4: G3 -> A3
- insert_note s1@5/8: + F#3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + G3/2
- insert_note s1@13/16: + A3/2

## bar 41
- rest s1@0: - rest/32
- duration s1@1/4: 4 -> 2
- insert_note s1@5/16: + C4/2
- insert_note s1@3/8: + F#4/2
- duration s1@7/16: 4 -> 2
- duration s1@1/2: 4 -> 2
- insert_note s1@9/16: + C4/2
- insert_note s1@5/8: + D3/2
- duration s1@11/16: 4 -> 2
- pitch s1@7/8: D3 -> F4
- accidental s1@7/8: 0 -> 1
