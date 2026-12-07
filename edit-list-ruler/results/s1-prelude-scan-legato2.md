# Edit list: s1-prelude / scan (legato2)

**PROVEN** · 27 edits · insert_note 10, pitch 13, accidental 2, duration 2

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [34, 35, 36] | pass |
| note_band | pass | pass |
| meter_fill | FAIL [34, 35, 36] | pass |

## bar 3
- pitch s1@0: B2 -> G2

## bar 12
- pitch s1@3/8: F3 -> E3
- accidental s1@3/8: 1 -> 0
- pitch s1@7/16: C3 -> D3

## bar 15
- pitch s1@9/16: A2 -> C3
- pitch s1@5/8: B2 -> D3

## bar 16
- pitch s1@5/8: D3 -> F3

## bar 18
- duration s1@5/8: 4 -> 2
- insert_note s1@15/16: + F#3/2

## bar 22
- pitch s1@9/16: C3 -> A2
- pitch s1@5/8: D3 -> B2

## bar 33
- insert_note s1@11/16: + A3/2
- duration s1@15/16: 4 -> 2

## bar 34
- pitch s1@3/16: C4 -> A3
- insert_note s1@5/16: + A3/2
- pitch s1@7/16: C4 -> A3
- insert_note s1@9/16: + A3/2

## bar 35
- pitch s1@1/16: B3 -> A3
- insert_note s1@3/16: + A3/2
- pitch s1@3/8: B3 -> A3
- insert_note s1@11/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 36
- insert_note s1@1/16: + A3/2
- pitch s1@3/16: F3 -> A3
- accidental s1@3/16: 1 -> 0
- insert_note s1@5/16: + A3/2
- insert_note s1@7/16: + A3/2
