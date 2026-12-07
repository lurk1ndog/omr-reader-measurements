# Edit list: s1-prelude / real-becker (legato2)

**PROVEN** · 115 edits · split_bar 3, insert_note 72, delete_note 11, pitch 14, accidental 5, duration 9, tie 1

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [39] | pass |
| bar_lengths | FAIL [1, 12, 16, 30, 31, 32, 33, 36, 'count'] | pass |
| note_band | FAIL [1, 16, 39, 'count'] | pass |
| meter_fill | FAIL [1, 12, 16, 30, 31, 32, 33, 36] | pass |

## bar 1
- delete_note s1@0: - G5/4
- delete_note s1@0: - E5/4
- delete_note s1@0: - E5/4
- delete_note s1@0: - E5/4
- delete_note s1@0: - D5/4
- delete_note s1@0: - D5/4
- delete_note s1@0: - A5/4
- delete_note s1@0: - D5/4
- delete_note s1@0: - E5/4
- delete_note s1@0: - E4/4
- delete_note s1@0: - A5/4

## bar 6
- pitch s1@1/16: E3 -> G3

## bar 8
- pitch s1@1/8: E3 -> G3

## bar 12
- duration s1@1/2: 1 -> 2

## bar 15
- split_bar: bar 15 at 11/16
- pitch s1@1/2: A2 -> F2
- accidental s1@1/2: 0 -> 1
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

## bar 18
- split_bar: bar 18 at 0
- insert_note s1@0: + G2/2
- insert_note s1@1/16: + F#3/2
- insert_note s1@1/8: + C4/2
- insert_note s1@3/16: + B3/2
- insert_note s1@1/4: + C4/2
- insert_note s1@5/16: + F#3/2
- insert_note s1@3/8: + C4/2
- insert_note s1@7/16: + F#3/2
- insert_note s1@1/2: + G2/2
- insert_note s1@9/16: + F#3/2
- insert_note s1@5/8: + C4/2
- insert_note s1@11/16: + B3/2
- insert_note s1@3/4: + C4/2
- insert_note s1@13/16: + F#3/2
- insert_note s1@7/8: + C4/2
- insert_note s1@15/16: + F#3/2

## bar 19
- insert_note s1@0: + G2/2
- insert_note s1@1/16: + D3/2
- insert_note s1@1/8: + B3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@1/4: + B3/2
- insert_note s1@5/16: + G3/2
- insert_note s1@3/8: + F#3/2
- insert_note s1@7/16: + E3/2
- insert_note s1@1/2: + D3/2
- pitch s1@9/16: C5 -> C3
- accidental s1@9/16: -1 -> 0
- duration s1@9/16: 4 -> 2
- insert_note s1@5/8: + B2/2
- insert_note s1@11/16: + A2/2
- insert_note s1@3/4: + G2/2
- insert_note s1@13/16: + F#2/2
- pitch s1@7/8: E5 -> E2
- duration s1@7/8: 4 -> 2
- tie s1@7/8: start -> None
- insert_note s1@15/16: + D2/2

## bar 22
- pitch s1@9/16: C3 -> A2
- pitch s1@5/8: D3 -> B2

## bar 29
- pitch s1@1/2: F3 -> D3
- accidental s1@1/2: 1 -> 0

## bar 33
- insert_note s1@11/16: + A3/2

## bar 34
- pitch s1@3/8: F3 -> D3
- accidental s1@3/8: 1 -> 0
- insert_note s1@7/16: + A3/2
- pitch s1@9/16: C4 -> A3
- insert_note s1@11/16: + A3/2

## bar 35
- insert_note s1@1/16: + A3/2
- pitch s1@3/16: C4 -> A3
- insert_note s1@7/16: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 36
- insert_note s1@1/16: + A3/2
- insert_note s1@3/8: + F#3/2
- pitch s1@5/8: A3 -> F3
- accidental s1@5/8: 0 -> 1
- insert_note s1@13/16: + A3/2

## bar 39
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- duration s1@1/4: 4/3 -> 2
- duration s1@5/16: 4/3 -> 2
- duration s1@3/8: 4/3 -> 2

## bar 40
- pitch s1@5/16: E4 -> A3
- pitch s1@13/16: E4 -> A3
