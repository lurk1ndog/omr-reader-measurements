# Edit list: s1-prelude / r150 (zeus)

**PROVEN** · 134 edits · split_bar 5, insert_note 61, delete_note 5, pitch 10, accidental 6, duration 28, move 19

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [37] | pass |
| bar_lengths | FAIL [21, 22, 34, 'count'] | pass |
| note_band | FAIL [34, 'count'] | pass |
| meter_fill | FAIL [21, 22, 34] | pass |

## bar 21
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
- delete_note s1@15/16: - F#3/4/3
- delete_note s1@15/16: - F#3/4/3
- duration s1@15/16: 4/3 -> 2

## bar 22
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- duration s1@3/16: 4/3 -> 2
- duration s1@1/2: 4/3 -> 2
- duration s1@9/16: 4/3 -> 2
- duration s1@5/8: 4/3 -> 2
- duration s1@11/16: 4/3 -> 2
- duration s1@3/4: 4/3 -> 2
- duration s1@13/16: 4/3 -> 2
- duration s1@7/8: 4/3 -> 2
- duration s1@15/16: 4/3 -> 2

## bar 30
- accidental s1@0: 1 -> 0
- accidental s1@7/16: 1 -> 0
- accidental s1@7/8: 1 -> 0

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
- delete_note s1@0: - A3/2
- delete_note s1@0: - D3/2
- pitch s1@1/8: A3 -> B3
- move s1@0: 0 -> 3/16
- pitch s1@1/4: E3 -> C4
- pitch s1@3/8: F3 -> D3
- accidental s1@3/8: 1 -> 0
- pitch s1@1/2: G3 -> B3
- pitch s1@5/8: A3 -> C4
- pitch s1@3/4: B3 -> D4
- pitch s1@7/8: A3 -> B3

## bar 35
- split_bar: bar 35 at 1/4
- insert_note s1@0: + C4/2
- insert_note s1@1/8: + B3/2
- move s1@0: 0 -> 3/16
- insert_note s1@1/4: + C4/2
- insert_note s1@5/16: + A3/2
- insert_note s1@3/8: + A3/2
- move s1@3/16: 3/16 -> 7/16
- insert_note s1@1/2: + B3/2
- move s1@7/16: 7/16 -> 9/16
- move s1@9/16: 9/16 -> 5/8
- move s1@5/8: 5/8 -> 11/16
- insert_note s1@3/4: + B3/2
- move s1@11/16: 11/16 -> 13/16
- insert_note s1@7/8: + G3/2
- move s1@13/16: 13/16 -> 15/16

## bar 36
- pitch s1@0: G3 -> A3
- move s1@0: 0 -> 1/16
- pitch s1@1/16: F3 -> G3
- accidental s1@1/16: 1 -> 0
- move s1@1/16: 1/16 -> 1/8
- move s1@1/8: 1/8 -> 3/16
- move s1@3/16: 3/16 -> 5/16
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + G3/2
- move s1@5/16: 5/16 -> 9/16
- move s1@3/8: 3/8 -> 5/8
- move s1@9/16: 9/16 -> 11/16
- move s1@5/8: 5/8 -> 3/4
- move s1@11/16: 11/16 -> 13/16
- pitch s1@3/4: F3 -> E3
- accidental s1@3/4: 1 -> 0
- move s1@3/4: 3/4 -> 7/8
- move s1@13/16: 13/16 -> 15/16

## bar 39
- split_bar: bar 39 at 1

## bar 40
- split_bar: bar 40 at 0
- insert_note s1@0: + G4/2
- insert_note s1@1/16: + A3/2
- insert_note s1@1/8: + D3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@1/4: + G4/2
- insert_note s1@5/16: + A3/2
- insert_note s1@3/8: + G4/2
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + G4/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + G4/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + G4/2
- insert_note s1@15/16: + A3/2

## bar 41
- split_bar: bar 41 at 0
- insert_note s1@0: + F#4/2
- insert_note s1@1/16: + C4/2
- insert_note s1@1/8: + D3/2
- insert_note s1@3/16: + C4/2
- insert_note s1@1/4: + F#4/2
- insert_note s1@5/16: + C4/2
- insert_note s1@3/8: + F#4/2
- insert_note s1@7/16: + C4/2
- insert_note s1@1/2: + F#4/2
- insert_note s1@9/16: + C4/2
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + C4/2
- insert_note s1@3/4: + F#4/2
- insert_note s1@13/16: + C4/2
- insert_note s1@7/8: + F#4/2
- insert_note s1@15/16: + C4/2

## bar 42
- insert_note s1@0: + G2/32
- insert_note s1@0: + B3/32 chord
- insert_note s1@0: + G4/32 chord
