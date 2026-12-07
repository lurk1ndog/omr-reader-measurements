# Edit list: s1-prelude / real-becker (audiveris)

**PROVEN** · 57 edits · insert_note 39, rest 1, pitch 5, accidental 1, duration 11

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [23, 33, 34, 35, 36] | pass |
| note_band | FAIL [34, 35, 36] | pass |
| meter_fill | FAIL [23, 33, 34, 35, 36] | pass |

## bar 1
- duration s1@0: 4 -> 2
- duration s1@1/16: 4 -> 2
- duration s1@1/8: 4 -> 2
- duration s1@3/16: 4 -> 2
- insert_note s1@1/4: + B3/2
- insert_note s1@5/16: + D3/2
- insert_note s1@7/16: + D3/2
- insert_note s1@1/2: + G2/2
- pitch s1@11/16: D3 -> A3
- pitch s1@3/4: G2 -> B3
- pitch s1@15/16: A3 -> D3

## bar 19
- duration s1@3/4: 8 -> 2
- insert_note s1@13/16: + F#2/2
- insert_note s1@7/8: + E2/2
- insert_note s1@15/16: + D2/2

## bar 23
- duration s1@7/16: 3 -> 2
- pitch s1@1/2: B3 -> C4
- duration s1@1/2: 4 -> 2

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
- insert_note s1@1/4: + A3/2
- insert_note s1@5/16: + A3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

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
