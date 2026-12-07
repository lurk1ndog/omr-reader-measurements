# Edit list: s1-prelude / scan (zeus)

**PROVEN** · 124 edits · split_bar 4, insert_note 66, delete_note 5, pitch 6, accidental 1, duration 37, tie 4, move 1

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [38] | pass |
| bar_lengths | FAIL [11, 29, 36, 37, 'count'] | pass |
| note_band | FAIL [33, 38, 'count'] | pass |
| meter_fill | FAIL [11, 29, 36, 37] | pass |

## bar 11
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- duration s1@3/16: 4/3 -> 2
- tie s1@3/16: start -> None
- tie s1@1/4: stop -> None
- tie s1@5/8: start -> None
- tie s1@11/16: stop -> None

## bar 29
- duration s1@0: 2 -> 4

## bar 33
- split_bar: bar 33 at 0
- insert_note s1@0: + F#3/2
- insert_note s1@1/16: + A3/2
- insert_note s1@1/8: + D3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@1/4: + E3/2
- insert_note s1@5/16: + A3/2
- insert_note s1@3/8: + F#3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + G3/2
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
- split_bar: bar 35 at 0
- insert_note s1@0: + C4/2
- insert_note s1@1/16: + A3/2
- insert_note s1@1/8: + B3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@1/4: + C4/2
- insert_note s1@5/16: + A3/2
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
- delete_note s1@0: - F#3/2
- delete_note s1@0: - A3/2
- delete_note s1@0: - D3/2
- delete_note s1@0: - A3/2
- delete_note s1@0: - E3/2
- pitch s1@1/8: A3 -> G3
- move s1@0: 0 -> 5/16
- pitch s1@5/8: A3 -> F3
- accidental s1@5/8: 0 -> 1
- pitch s1@3/4: B3 -> G3
- pitch s1@7/8: A3 -> E3

## bar 37
- split_bar: bar 37 at 0
- insert_note s1@0: + F#3/2
- insert_note s1@1/16: + A3/2
- insert_note s1@1/8: + D3/2
- insert_note s1@3/16: + E3/2
- insert_note s1@1/4: + F3/2
- insert_note s1@5/16: + D3/2
- insert_note s1@3/8: + F#3/2
- insert_note s1@7/16: + D3/2
- insert_note s1@1/2: + G3/2
- insert_note s1@9/16: + D3/2
- insert_note s1@5/8: + G#3/2
- insert_note s1@11/16: + D3/2
- insert_note s1@3/4: + A3/2
- insert_note s1@13/16: + D3/2
- insert_note s1@7/8: + Bb3/2
- insert_note s1@15/16: + D3/2

## bar 40
- pitch s1@0: A3 -> G4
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
- duration s1@3/4: 4/3 -> 2
- duration s1@13/16: 4/3 -> 2
- duration s1@7/8: 4/3 -> 2
- duration s1@15/16: 4/3 -> 2

## bar 41
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- duration s1@3/16: 4/3 -> 2
- duration s1@1/4: 4/3 -> 2
- duration s1@5/16: 4/3 -> 2
- duration s1@3/8: 4/3 -> 2
- pitch s1@7/16: A4 -> C4
- duration s1@7/16: 4/3 -> 2
- duration s1@1/2: 4/3 -> 2
- duration s1@9/16: 4/3 -> 2
- duration s1@5/8: 4/3 -> 2
- duration s1@11/16: 4/3 -> 2
- duration s1@3/4: 4/3 -> 2
- duration s1@13/16: 4/3 -> 2
- duration s1@7/8: 4/3 -> 2
- duration s1@15/16: 4/3 -> 2

## bar 42
- insert_note s1@0: + B3/32 chord
- insert_note s1@0: + G4/32 chord
