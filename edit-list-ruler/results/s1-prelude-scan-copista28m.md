# Edit list: s1-prelude / scan (copista28m)

**PROVEN** · 100 edits · merge_bar 1, split_bar 2, insert_note 25, delete_note 21, rest 1, pitch 16, accidental 8, duration 6, move 20

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [41] | pass |
| bar_lengths | FAIL [15, 16, 17, 'count'] | pass |
| note_band | FAIL [15, 16, 17, 24, 41, 'count'] | pass |
| meter_fill | FAIL [15, 16, 17] | pass |

## bar 4
- insert_note s1@1/16: + G3/2
- move s1@3/16: 3/16 -> 1/8
- insert_note s1@9/16: + G3/2
- move s1@11/16: 11/16 -> 5/8

## bar 6
- insert_note s1@9/16: + G3/2
- move s1@11/16: 11/16 -> 5/8

## bar 11
- accidental s1@7/8: 0 -> 1

## bar 15
- delete_note s1@3/16: - E3/4/3
- move s1@13/48: 13/48 -> 1/4
- delete_note s1@5/16: - D3/2
- delete_note s1@5/16: - E3/2
- delete_note s1@7/16: - E3/2
- delete_note s1@11/16: - E3/2
- move s1@7/8: 7/8 -> 11/16
- delete_note s1@15/16: - D3/2
- move s1@15/16: 15/16 -> 3/4
- delete_note s1@1: - E3/2
- move s1@1: 1 -> 13/16
- delete_note s1@15/16: - E3/2
- move s1@9/8: 9/8 -> 15/16

## bar 16
- split_bar: bar 16 at 0
- insert_note s1@0: + G2/2
- insert_note s1@1/16: + B2/2
- insert_note s1@1/8: + F3/2
- insert_note s1@3/16: + E3/2
- insert_note s1@1/4: + F3/2
- insert_note s1@5/16: + B2/2
- insert_note s1@3/8: + F3/2
- insert_note s1@7/16: + B2/2
- insert_note s1@1/2: + G2/2
- insert_note s1@9/16: + B2/2
- insert_note s1@5/8: + F3/2
- insert_note s1@11/16: + E3/2
- insert_note s1@3/4: + F3/2
- insert_note s1@13/16: + B2/2
- insert_note s1@7/8: + F3/2
- insert_note s1@15/16: + B2/2

## bar 17
- split_bar: bar 17 at 9/8
- duration s1@0: 4/3 -> 2
- delete_note s1@1/16: - F#3/4/3
- pitch s1@1/16: C4 -> C3
- duration s1@1/16: 4/3 -> 2
- delete_note s1@1/8: - F3/2
- pitch s1@3/16: B3 -> D3
- pitch s1@1/4: F3 -> E3
- pitch s1@5/16: C4 -> C3
- pitch s1@3/8: B2 -> E3
- pitch s1@7/16: F3 -> C3
- accidental s1@7/16: 1 -> 0
- pitch s1@1/2: F3 -> G2
- pitch s1@9/16: C4 -> C3
- pitch s1@5/8: B2 -> E3
- pitch s1@11/16: F3 -> D3
- accidental s1@11/16: 1 -> 0
- pitch s1@3/4: G2 -> E3
- pitch s1@13/16: F3 -> C3
- accidental s1@13/16: 1 -> 0
- pitch s1@7/8: B2 -> E3
- pitch s1@1: C4 -> C3
- move s1@1: 1 -> 15/16

## bar 18
- insert_note s1@0: + G2/2
- accidental s1@1/16: 0 -> 1
- insert_note s1@1/8: + C4/2
- insert_note s1@1/4: + C4/2
- pitch s1@1/2: E3 -> F3
- accidental s1@1/2: 0 -> 1
- move s1@1/2: 1/2 -> 5/16
- accidental s1@5/8: 0 -> 1
- move s1@5/8: 5/8 -> 7/16
- insert_note s1@1/2: + G2/2
- insert_note s1@5/8: + C4/2
- pitch s1@9/8: B2 -> B3
- move s1@9/8: 9/8 -> 11/16
- insert_note s1@3/4: + C4/2
- accidental s1@13/16: 0 -> 1
- move s1@17/16: 17/16 -> 7/8
- delete_note s1@15/16: - B2/2
- move s1@9/8: 9/8 -> 15/16

## bar 19
- delete_note s1@1/16: - G2/2
- delete_note s1@1/8: - C3/2
- move s1@1/4: 1/4 -> 1/8
- delete_note s1@9/16: - C3/2
- move s1@9/16: 9/16 -> 3/8
- delete_note s1@15/16: - C3/2
- move s1@15/16: 15/16 -> 1/2
- delete_note s1@3/4: - G2/2
- delete_note s1@3/4: - C3/2
- move s1@15/16: 15/16 -> 9/16
- delete_note s1@17/16: - C3/2
- move s1@17/16: 17/16 -> 7/8
- delete_note s1@19/16: - C3/2

## bar 20
- delete_note s1@0: - G2/4/3
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- delete_note s1@1/2: - G2/4/3
- duration s1@1/2: 4/3 -> 2
- duration s1@9/16: 4/3 -> 2

## bar 26
- merge_bar: bar 26 + bar 27
- rest s1@1/16: - rest/30
- move s1@1/8: 1/8 -> 1/16
