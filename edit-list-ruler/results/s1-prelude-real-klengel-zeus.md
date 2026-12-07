# Edit list: s1-prelude / real-klengel (zeus)

**PROVEN** · 148 edits · merge_bar 1, split_bar 2, insert_note 36, delete_note 5, pitch 14, accidental 7, duration 76, tie 1, grace 1, move 5

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [41] | pass |
| bar_lengths | FAIL [11, 12, 21, 22, 23, 24, 37, 38, 41, 'count'] | pass |
| note_band | FAIL [37, 38, 41, 'count'] | pass |
| meter_fill | FAIL [11, 12, 21, 22, 23, 24, 37, 38] | pass |

## bar 11
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- duration s1@3/16: 4/3 -> 2
- duration s1@1/4: 4/3 -> 2
- delete_note s1@5/16: - D3/4/3
- delete_note s1@5/16: - D3/4/3
- duration s1@5/16: 4/3 -> 2
- pitch s1@3/8: D3 -> G3
- accidental s1@3/8: 0 -> 1
- duration s1@3/8: 4/3 -> 2
- duration s1@7/16: 4/3 -> 2
- pitch s1@1/2: F3 -> B3
- duration s1@1/2: 4/3 -> 2
- duration s1@9/16: 4/3 -> 2
- duration s1@5/8: 4/3 -> 2
- insert_note s1@11/16: + E3/2
- duration s1@3/4: 4/3 -> 2
- duration s1@13/16: 4/3 -> 2
- duration s1@7/8: 4/3 -> 2
- insert_note s1@15/16: + D3/2

## bar 12
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- insert_note s1@1/4: + C4/2

## bar 16
- pitch s1@1/8: D3 -> F3
- accidental s1@1/4: 1 -> 0
- pitch s1@3/8: D3 -> F3
- pitch s1@5/8: D3 -> F3
- accidental s1@3/4: 1 -> 0
- accidental s1@7/8: 1 -> 0

## bar 21
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- duration s1@3/16: 4/3 -> 2
- duration s1@1/4: 4/3 -> 2
- duration s1@5/16: 4/3 -> 2
- duration s1@3/8: 4/3 -> 2
- duration s1@7/16: 4/3 -> 2
- pitch s1@1/2: F3 -> C2
- accidental s1@1/2: 1 -> 0
- duration s1@1/2: 4/3 -> 2
- duration s1@9/16: 4/3 -> 2
- duration s1@5/8: 4/3 -> 2
- duration s1@11/16: 4/3 -> 2
- duration s1@3/4: 4/3 -> 2
- duration s1@13/16: 4/3 -> 2
- duration s1@7/8: 4/3 -> 2
- duration s1@15/16: 4/3 -> 2

## bar 22
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- duration s1@3/16: 4/3 -> 2
- pitch s1@1/4: B3 -> A3
- duration s1@1/4: 4/3 -> 2
- duration s1@5/16: 4/3 -> 2
- delete_note s1@3/8: - D4/4/3
- duration s1@3/8: 8/3 -> 4
- duration s1@1/2: 4/3 -> 2
- duration s1@9/16: 4/3 -> 2
- duration s1@5/8: 4/3 -> 2
- duration s1@11/16: 4/3 -> 2
- duration s1@3/4: 4/3 -> 2
- duration s1@13/16: 4/3 -> 2
- duration s1@7/8: 4/3 -> 2
- duration s1@15/16: 4/3 -> 2

## bar 23
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- duration s1@3/16: 4/3 -> 2
- duration s1@1/4: 4/3 -> 2
- duration s1@5/16: 4/3 -> 2
- duration s1@3/8: 4/3 -> 2
- duration s1@7/16: 4/3 -> 2
- duration s1@1/2: 4/3 -> 2
- duration s1@9/16: 4/3 -> 2
- duration s1@5/8: 4/3 -> 2
- duration s1@11/16: 4/3 -> 2

## bar 24
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- accidental s1@3/16: 1 -> 0
- duration s1@3/16: 4/3 -> 2
- accidental s1@1/4: 1 -> 0
- duration s1@5/16: 1 -> 2
- duration s1@3/8: 1 -> 2
- duration s1@7/16: 1 -> 2
- insert_note s1@1/2: + C4/2
- duration s1@9/16: 1 -> 2
- duration s1@5/8: 1 -> 2
- duration s1@11/16: 1 -> 2
- duration s1@3/4: 1 -> 2
- duration s1@13/16: 1 -> 2
- duration s1@7/8: 1 -> 2
- duration s1@15/16: 1 -> 2

## bar 27
- pitch s1@1/4: E3 -> G3
- pitch s1@5/16: D3 -> E3

## bar 31
- tie s1@0: stop -> None

## bar 33
- delete_note s1@0: - G3/4
- delete_note s1@0: - A3/4
- pitch s1@7/8: A3 -> D3

## bar 34
- split_bar: bar 34 at 7/16
- move s1@0: 0 -> 1/16
- duration s1@1/16: 4 -> 2
- insert_note s1@1/8: + B3/2
- move s1@1/16: 1/16 -> 3/16
- insert_note s1@1/4: + C4/2
- move s1@3/16: 3/16 -> 5/16
- insert_note s1@3/8: + D3/2
- insert_note s1@7/16: + A3/2
- move s1@5/16: 5/16 -> 1/2
- move s1@1/2: 1/2 -> 9/16
- pitch s1@3/4: D3 -> D4
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + B3/2
- insert_note s1@15/16: + A3/2

## bar 35
- insert_note s1@0: + C4/2
- pitch s1@3/8: D4 -> A3
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + B3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + G3/2
- insert_note s1@15/16: + A3/2

## bar 36
- split_bar: bar 36 at 0
- insert_note s1@0: + A3/2
- insert_note s1@1/16: + A3/2
- insert_note s1@1/8: + G3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@1/4: + A3/2
- insert_note s1@5/16: + A3/2
- insert_note s1@3/8: + F#3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + G3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + F#3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + G3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + E3/2
- insert_note s1@15/16: + A3/2

## bar 38
- pitch s1@3/4: D4 -> F4
- pitch s1@7/8: D4 -> F4

## bar 39
- merge_bar: bar 39 + bar 40

## bar 42
- grace s1@0: True -> False
- duration s1@0: 2 -> 32
- insert_note s1@0: + B3/32 chord
- insert_note s1@0: + G4/32 chord
