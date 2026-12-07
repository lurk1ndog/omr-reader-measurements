# Edit list: s1-prelude / vector (zeus)

**PROVEN** · 142 edits · split_bar 6, insert_note 98, delete_note 3, pitch 7, accidental 2, duration 24, move 2

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [36] | pass |
| bar_lengths | FAIL [21, 22, 28, 'count'] | pass |
| note_band | FAIL [36, 'count'] | pass |
| meter_fill | FAIL [21, 22, 28] | pass |

## bar 14
- accidental s1@3/4: 1 -> 0

## bar 20
- pitch s1@1/2: D2 -> C2
- accidental s1@1/2: 0 -> 1

## bar 21
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- duration s1@3/16: 4/3 -> 2
- duration s1@1/4: 4/3 -> 2
- duration s1@5/16: 4/3 -> 2
- duration s1@3/8: 4/3 -> 2
- duration s1@7/16: 4/3 -> 2
- pitch s1@1/2: D2 -> C2
- duration s1@1/2: 4/3 -> 2
- duration s1@9/16: 4/3 -> 2
- duration s1@5/8: 4/3 -> 2
- duration s1@11/16: 4/3 -> 2
- duration s1@3/4: 4/3 -> 2
- duration s1@13/16: 4/3 -> 2
- duration s1@7/8: 4/3 -> 2
- duration s1@15/16: 4/3 -> 2

## bar 22
- pitch s1@0: D2 -> C2
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- duration s1@3/16: 4/3 -> 2
- duration s1@1/4: 4/3 -> 2
- duration s1@5/16: 4/3 -> 2
- duration s1@3/8: 4/3 -> 4
- pitch s1@9/16: C3 -> A2

## bar 28
- split_bar: bar 28 at 0
- insert_note s1@0: + D4/2
- insert_note s1@1/16: + A3/2
- insert_note s1@1/8: + F#3/2
- insert_note s1@3/16: + E3/2
- insert_note s1@1/4: + F#3/2
- insert_note s1@5/16: + A3/2
- insert_note s1@3/8: + D3/2
- insert_note s1@7/16: + F#3/2
- insert_note s1@1/2: + A2/2
- insert_note s1@9/16: + D3/2
- insert_note s1@5/8: + C#3/2
- insert_note s1@11/16: + B2/2
- insert_note s1@3/4: + A2/2
- insert_note s1@13/16: + G2/2
- insert_note s1@7/8: + F#2/2
- insert_note s1@15/16: + E2/2

## bar 29
- duration s1@0: 2 -> 4

## bar 31
- split_bar: bar 31 at 1/2
- insert_note s1@0: + A2/2
- insert_note s1@1/16: + G3/2
- insert_note s1@3/16: + E3/2
- insert_note s1@1/4: + F#3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + E3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + F#3/2

## bar 32
- insert_note s1@1/2: + F#3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + G3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + E3/2
- insert_note s1@15/16: + A3/2

## bar 33
- delete_note s1@0: - A3/2
- move s1@0: 0 -> 1/16
- delete_note s1@1/16: - A3/2
- move s1@1/16: 1/16 -> 1/8
- delete_note s1@1/8: - A3/2
- pitch s1@7/8: A3 -> D3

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

## bar 38
- pitch s1@7/8: D4 -> F4

## bar 40
- pitch s1@0: A3 -> G4

## bar 42
- insert_note s1@0: + B3/32 chord
- insert_note s1@0: + G4/32 chord
