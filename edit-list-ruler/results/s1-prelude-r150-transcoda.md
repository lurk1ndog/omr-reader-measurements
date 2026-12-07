# Edit list: s1-prelude / r150 (transcoda)

**PROVEN** · 147 edits · split_bar 6, insert_note 100, delete_note 2, pitch 21, accidental 11, duration 5, tie 2

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [36] | pass |
| bar_lengths | FAIL [25, 'count'] | pass |
| note_band | FAIL [36, 'count'] | pass |
| meter_fill | FAIL [25] | pass |

## bar 5
- split_bar: bar 5 at 0
- insert_note s1@0: + G2/2
- insert_note s1@1/16: + E3/2
- insert_note s1@1/8: + B3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@1/4: + B3/2
- insert_note s1@5/16: + G3/2
- insert_note s1@3/8: + F#3/2
- insert_note s1@7/16: + G3/2
- insert_note s1@1/2: + E3/2
- insert_note s1@9/16: + G3/2
- insert_note s1@5/8: + F#3/2
- insert_note s1@11/16: + G3/2
- insert_note s1@3/4: + B2/2
- insert_note s1@13/16: + D3/2
- insert_note s1@7/8: + C#3/2
- insert_note s1@15/16: + B2/2

## bar 6
- split_bar: bar 6 at 0
- insert_note s1@0: + C#3/2
- insert_note s1@1/16: + G3/2
- insert_note s1@1/8: + A3/2
- insert_note s1@3/16: + G3/2
- insert_note s1@1/4: + A3/2
- insert_note s1@5/16: + G3/2
- insert_note s1@3/8: + A3/2
- insert_note s1@7/16: + G3/2
- insert_note s1@1/2: + C#3/2
- insert_note s1@9/16: + G3/2
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + G3/2
- insert_note s1@3/4: + A3/2
- insert_note s1@13/16: + G3/2
- insert_note s1@7/8: + A3/2
- insert_note s1@15/16: + G3/2

## bar 15
- split_bar: bar 15 at 11/16
- insert_note s1@11/16: + C3/2
- insert_note s1@3/4: + D3/2
- insert_note s1@13/16: + C3/2
- insert_note s1@7/8: + D3/2
- insert_note s1@15/16: + C3/2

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
- insert_note s1@0: + G2/2
- insert_note s1@1/8: + E3/2
- insert_note s1@1/4: + E3/2
- insert_note s1@3/8: + E3/2
- insert_note s1@7/16: + C3/2
- insert_note s1@1/2: + G2/2
- insert_note s1@9/16: + C3/2
- insert_note s1@5/8: + E3/2
- insert_note s1@3/4: + E3/2
- insert_note s1@13/16: + C3/2
- insert_note s1@7/8: + E3/2

## bar 20
- pitch s1@1/2: E2 -> C2
- accidental s1@1/2: 0 -> 1
- pitch s1@9/16: F3 -> A2
- accidental s1@9/16: 1 -> 0
- pitch s1@5/8: C4 -> E3
- pitch s1@11/16: B3 -> F3
- accidental s1@11/16: 0 -> 1
- pitch s1@3/4: C4 -> G3
- pitch s1@13/16: F3 -> E3
- accidental s1@13/16: 1 -> 0
- pitch s1@7/8: C4 -> F3
- accidental s1@7/8: 0 -> 1
- pitch s1@15/16: F3 -> G3
- accidental s1@15/16: 1 -> 0

## bar 22
- pitch s1@1/4: G3 -> A3
- pitch s1@5/16: E3 -> C4
- accidental s1@5/16: 0 -> 1
- pitch s1@3/8: F3 -> D4
- accidental s1@3/8: 1 -> 0
- duration s1@3/8: 2 -> 4
- tie s1@3/8: None -> start
- delete_note s1@1/2: - G3/2
- pitch s1@1/2: C2 -> D4
- tie s1@1/2: None -> stop
- pitch s1@5/8: E3 -> B2
- pitch s1@11/16: F3 -> C3
- accidental s1@11/16: 1 -> 0
- pitch s1@3/4: G3 -> D3

## bar 29
- duration s1@0: 2 -> 4

## bar 32
- pitch s1@0: A3 -> F3
- accidental s1@0: 0 -> 1
- pitch s1@1/2: G3 -> F3
- accidental s1@1/2: 0 -> 1

## bar 33
- split_bar: bar 33 at 9/16
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + B3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + D3/2
- insert_note s1@15/16: + A3/2

## bar 34
- split_bar: bar 34 at 0
- insert_note s1@0: + A3/2
- insert_note s1@1/16: + A3/2
- insert_note s1@1/8: + B3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@1/4: + C4/2
- insert_note s1@5/16: + A3/2
- insert_note s1@3/8: + D3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + B3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + C4/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + D4/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + B3/2
- insert_note s1@15/16: + A3/2

## bar 35
- pitch s1@0: A3 -> C4
- duration s1@1/16: 4 -> 2
- insert_note s1@1/4: + C4/2
- duration s1@5/16: 4 -> 2
- insert_note s1@3/8: + A3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + B3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + B3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + G3/2
- insert_note s1@15/16: + A3/2

## bar 36
- insert_note s1@1/8: + G3/2
- duration s1@3/16: 4 -> 2
- delete_note s1@5/16: - F#3/2
- insert_note s1@1/2: + G3/2

## bar 38
- pitch s1@0: A3 -> B3
- pitch s1@1/16: E3 -> D3
- pitch s1@1/8: A3 -> C4
