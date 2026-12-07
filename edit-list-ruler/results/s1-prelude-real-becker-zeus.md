# Edit list: s1-prelude / real-becker (zeus)

**PROVEN** · 99 edits · split_bar 2, insert_note 29, delete_note 4, rest 1, pitch 13, accidental 7, duration 29, tie 2, move 12

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [40] | pass |
| bar_lengths | FAIL [11, 12, 22, 38, 'count'] | pass |
| note_band | FAIL [34, 40, 'count'] | pass |
| meter_fill | FAIL [11, 12, 22, 38] | pass |

## bar 11
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- duration s1@3/16: 4/3 -> 2
- duration s1@1/4: 4/3 -> 2
- duration s1@5/16: 4/3 -> 2
- duration s1@3/8: 4/3 -> 2
- duration s1@7/16: 4/3 -> 2

## bar 12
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
- tie s1@7/8: start -> None
- duration s1@15/16: 4/3 -> 2
- tie s1@15/16: stop -> None
- rest s1@1: - rest/4/3

## bar 16
- pitch s1@1/8: D3 -> F3
- accidental s1@1/4: 1 -> 0
- accidental s1@3/8: 1 -> 0
- accidental s1@5/8: 1 -> 0
- accidental s1@3/4: 1 -> 0
- accidental s1@7/8: 1 -> 0

## bar 22
- pitch s1@0: A1 -> C2
- duration s1@3/8: 2 -> 4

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
- delete_note s1@0: - F#3/2
- delete_note s1@0: - F#3/4
- move s1@0: 0 -> 1/16
- delete_note s1@1/16: - D3/2
- pitch s1@1/16: A3 -> B3
- move s1@1/16: 1/16 -> 1/8
- move s1@1/8: 1/8 -> 3/16
- pitch s1@3/16: E3 -> C4
- move s1@3/16: 3/16 -> 1/4
- pitch s1@3/8: F3 -> D3
- accidental s1@3/8: 1 -> 0
- pitch s1@1/2: G3 -> B3
- pitch s1@5/8: A3 -> C4
- pitch s1@3/4: B3 -> D4
- pitch s1@7/8: A3 -> B3

## bar 35
- split_bar: bar 35 at 3/8
- pitch s1@0: G3 -> C4
- duration s1@0: 8 -> 2
- move s1@0: 0 -> 1/16
- insert_note s1@1/8: + B3/2
- pitch s1@1/4: G3 -> C4
- move s1@1/16: 1/16 -> 7/16
- insert_note s1@1/2: + B3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + B3/2
- move s1@7/16: 7/16 -> 13/16
- insert_note s1@7/8: + G3/2
- move s1@13/16: 13/16 -> 15/16

## bar 36
- pitch s1@0: F3 -> A3
- accidental s1@0: 1 -> 0
- move s1@0: 0 -> 1/16
- move s1@1/16: 1/16 -> 3/16
- move s1@3/16: 3/16 -> 1/4
- delete_note s1@1/4: - G3/2
- move s1@1/4: 1/4 -> 5/16
- insert_note s1@5/8: + F#3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + G3/2
- insert_note s1@13/16: + A3/2

## bar 38
- pitch s1@7/8: D4 -> F4

## bar 40
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2

## bar 42
- insert_note s1@0: + B3/32 chord
- insert_note s1@0: + G4/32 chord
