# Edit list: s1-prelude / r150 (legato2)

**PROVEN** · 57 edits · insert_note 19, delete_note 1, rest 12, pitch 19, accidental 5, duration 1

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [33, 34, 35] | pass |
| note_band | pass | pass |
| meter_fill | FAIL [33, 34, 35] | pass |

## bar 1
- pitch s1@0: B2 -> G2

## bar 7
- pitch s1@3/8: A3 -> G3

## bar 12
- pitch s1@3/8: F3 -> E3
- accidental s1@3/8: 1 -> 0

## bar 15
- pitch s1@9/16: A2 -> C3
- pitch s1@5/8: B2 -> D3

## bar 16
- pitch s1@5/8: D3 -> F3

## bar 18
- pitch s1@1/2: B2 -> G2

## bar 22
- pitch s1@9/16: C3 -> A2
- pitch s1@5/8: D3 -> B2

## bar 26
- pitch s1@1/8: D3 -> B2

## bar 31
- pitch s1@0: C3 -> A2

## bar 33
- insert_note s1@11/16: + A3/2
- insert_note s1@7/8: + D3/2
- rest s1@15/16: - rest/2

## bar 34
- insert_note s1@1/16: + A3/2
- rest s1@1/8: - rest/2
- pitch s1@1/8: C4 -> B3
- insert_note s1@3/8: + D3/2
- rest s1@7/16: - rest/2
- insert_note s1@9/16: + A3/2
- insert_note s1@11/16: + A3/2
- rest s1@3/4: - rest/2
- insert_note s1@13/16: + A3/2
- rest s1@7/8: - rest/2
- insert_note s1@15/16: + A3/2

## bar 35
- insert_note s1@1/16: + A3/2
- rest s1@1/8: - rest/2
- insert_note s1@5/16: + A3/2
- rest s1@3/8: - rest/2
- duration s1@3/8: 4 -> 2
- insert_note s1@7/16: + A3/2
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + A3/2
- rest s1@3/4: - rest/2
- insert_note s1@13/16: + A3/2
- rest s1@7/8: - rest/2
- insert_note s1@15/16: + A3/2

## bar 36
- insert_note s1@1/16: + A3/2
- rest s1@3/16: - rest/2
- insert_note s1@1/4: + A3/2
- rest s1@5/16: - rest/2
- pitch s1@3/8: G3 -> F3
- accidental s1@3/8: 0 -> 1
- rest s1@1/2: - rest/2
- insert_note s1@9/16: + A3/2
- pitch s1@11/16: E3 -> A3
- insert_note s1@3/4: + G3/2
- delete_note s1@1: - C4/2

## bar 40
- pitch s1@1/4: B4 -> G4

## bar 41
- pitch s1@0: A4 -> F4
- accidental s1@0: 0 -> 1
- pitch s1@1/4: A4 -> F4
- accidental s1@1/4: 0 -> 1
- pitch s1@3/8: A4 -> F4
- accidental s1@3/8: 0 -> 1
- pitch s1@7/16: E4 -> C4
