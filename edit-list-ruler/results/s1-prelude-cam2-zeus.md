# Edit list: s1-prelude / cam2 (zeus)

**PROVEN** · 99 edits · split_bar 4, insert_note 66, delete_note 4, pitch 7, accidental 10, duration 2, tie 3, move 3

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [38] | pass |
| bar_lengths | FAIL [29, 'count'] | pass |
| note_band | FAIL [38, 'count'] | pass |
| meter_fill | FAIL [29] | pass |

## bar 11
- tie s1@5/8: start -> None
- tie s1@11/16: stop -> None

## bar 14
- accidental s1@3/4: 1 -> 0

## bar 20
- pitch s1@1/2: A3 -> C2
- accidental s1@1/2: 0 -> 1

## bar 22
- pitch s1@0: D2 -> C2
- accidental s1@3/8: 1 -> 0
- duration s1@3/8: 2 -> 4
- tie s1@3/8: None -> start
- delete_note s1@1/2: - D#4/2 tie=start
- accidental s1@1/2: 1 -> 0

## bar 23
- accidental s1@1/2: 1 -> 0
- accidental s1@7/8: 1 -> 0

## bar 24
- accidental s1@15/16: 1 -> 0

## bar 25
- accidental s1@3/8: 1 -> 0
- accidental s1@11/16: 1 -> 0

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
- pitch s1@0: D3 -> G3
- move s1@0: 0 -> 1/8
- move s1@1/8: 1/8 -> 3/16
- move s1@3/16: 3/16 -> 1/4
- delete_note s1@5/16: - E3/2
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

## bar 38
- pitch s1@7/8: D4 -> F4

## bar 42
- insert_note s1@0: + B3/32 chord
- insert_note s1@0: + G4/32 chord
