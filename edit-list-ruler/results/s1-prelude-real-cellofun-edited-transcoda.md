# Edit list: s1-prelude / real-cellofun-edited (transcoda)

**PROVEN** · 482 edits · merge_bar 1, split_bar 5, insert_note 97, delete_note 5, pitch 297, accidental 66, duration 3, tie 3, chord 2, move 3

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [38] | pass |
| bar_lengths | FAIL [3, 4, 5, 6, 8, 10, 28, 29, 30, 31, 32, 33] | pass |
| note_band | FAIL [38, 'count'] | pass |
| meter_fill | FAIL [3, 4, 5, 6, 8, 10, 28, 29, 30, 31, 32, 33] | pass |

## bar 1
- pitch s1@0: B1 -> G2
- pitch s1@1/16: D2 -> D3
- pitch s1@1/8: B2 -> B3
- pitch s1@3/16: B2 -> A3
- pitch s1@1/4: D2 -> B3
- pitch s1@5/16: B2 -> D3
- pitch s1@3/8: B2 -> B3
- pitch s1@7/16: D2 -> D3
- pitch s1@1/2: B2 -> G2
- pitch s1@9/16: B2 -> D3
- pitch s1@5/8: D2 -> B3
- pitch s1@11/16: B2 -> A3
- pitch s1@3/4: B2 -> B3
- pitch s1@13/16: D2 -> D3
- pitch s1@7/8: B2 -> B3
- pitch s1@15/16: D2 -> D3

## bar 2
- pitch s1@1/16: E2 -> E3
- pitch s1@1/8: C3 -> C4
- insert_note s1@3/16: + B3/2
- pitch s1@1/4: C3 -> C4
- pitch s1@5/16: E2 -> E3
- pitch s1@3/8: C3 -> C4
- delete_note s1@7/16: - B2/2
- pitch s1@7/16: E2 -> E3
- pitch s1@1/2: C3 -> G2
- pitch s1@9/16: C3 -> E3
- pitch s1@5/8: E2 -> C4
- pitch s1@11/16: C3 -> B3
- pitch s1@3/4: C3 -> C4
- pitch s1@13/16: E2 -> E3
- pitch s1@7/8: C3 -> C4
- pitch s1@15/16: E2 -> E3

## bar 3
- pitch s1@1/16: F2 -> F3
- pitch s1@1/8: C3 -> C4
- pitch s1@3/16: C3 -> B3
- pitch s1@1/4: F2 -> C4
- accidental s1@1/4: 1 -> 0
- pitch s1@5/16: B2 -> F3
- accidental s1@5/16: 0 -> 1
- pitch s1@3/8: B2 -> C4
- pitch s1@7/16: F2 -> F3
- pitch s1@1/2: C3 -> G2
- pitch s1@9/16: B2 -> F3
- accidental s1@9/16: 0 -> 1
- pitch s1@5/8: C3 -> C4
- delete_note s1@11/16: - F#2/2
- pitch s1@11/16: B2 -> B3
- pitch s1@3/4: C3 -> C4
- pitch s1@13/16: F2 -> F3
- pitch s1@7/8: B2 -> C4
- pitch s1@15/16: F2 -> F3

## bar 4
- split_bar: bar 4 at 7/16
- pitch s1@1/16: G2 -> G3
- pitch s1@1/8: B2 -> B3
- insert_note s1@3/16: + A3/2
- pitch s1@1/4: B2 -> B3
- pitch s1@5/16: G2 -> G3
- pitch s1@3/8: B2 -> B3
- insert_note s1@7/16: + G3/2
- insert_note s1@1/2: + G2/2
- insert_note s1@9/16: + G3/2
- insert_note s1@5/8: + B3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + B3/2
- insert_note s1@13/16: + G3/2
- pitch s1@7/8: B2 -> B3
- insert_note s1@15/16: + F#3/2

## bar 5
- insert_note s1@1/16: + E3/2
- pitch s1@1/8: B2 -> B3
- pitch s1@3/16: A2 -> A3
- pitch s1@1/4: B2 -> B3
- pitch s1@5/16: G2 -> G3
- pitch s1@3/8: B2 -> F3
- accidental s1@3/8: 0 -> 1
- pitch s1@7/16: A2 -> G3
- pitch s1@1/2: B2 -> E3
- pitch s1@9/16: G2 -> G3
- insert_note s1@5/8: + F#3/2
- insert_note s1@11/16: + G3/2
- pitch s1@13/16: A2 -> D3
- insert_note s1@7/8: + C#3/2
- insert_note s1@15/16: + B2/2

## bar 6
- split_bar: bar 6 at 1/2
- insert_note s1@0: + C#3/2
- pitch s1@1/16: G2 -> G3
- pitch s1@1/8: E2 -> A3
- pitch s1@3/16: C3 -> G3
- pitch s1@1/4: B2 -> A3
- pitch s1@5/16: G2 -> G3
- pitch s1@3/8: A2 -> A3
- pitch s1@7/16: B2 -> G3
- insert_note s1@1/2: + C#3/2
- pitch s1@9/16: G2 -> G3
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + G3/2
- insert_note s1@3/4: + A3/2
- insert_note s1@13/16: + G3/2
- insert_note s1@7/8: + A3/2
- insert_note s1@15/16: + G3/2

## bar 7
- insert_note s1@0: + F#3/2
- pitch s1@1/16: A2 -> A3
- pitch s1@1/8: B2 -> D4
- pitch s1@3/16: B2 -> C4
- accidental s1@3/16: 0 -> 1
- pitch s1@1/4: G2 -> D4
- pitch s1@5/16: A2 -> A3
- pitch s1@3/8: B2 -> G3
- pitch s1@7/16: B2 -> A3
- insert_note s1@1/2: + F#3/2
- insert_note s1@9/16: + A3/2
- pitch s1@5/8: G2 -> G3
- pitch s1@11/16: A2 -> A3
- insert_note s1@3/4: + D3/2
- insert_note s1@13/16: + F#3/2
- insert_note s1@7/8: + E3/2
- insert_note s1@15/16: + D3/2

## bar 8
- insert_note s1@0: + E2/2
- pitch s1@1/8: G2 -> G3
- delete_note s1@3/16: - A2/2
- pitch s1@3/16: B2 -> F3
- accidental s1@3/16: 0 -> 1
- pitch s1@1/4: G2 -> G3
- delete_note s1@5/16: - A2/2
- pitch s1@3/8: G2 -> G3
- insert_note s1@7/16: + B2/2
- pitch s1@1/2: A2 -> E2
- pitch s1@5/8: G2 -> G3
- pitch s1@11/16: A2 -> F3
- accidental s1@11/16: 0 -> 1
- insert_note s1@3/4: + G3/2
- pitch s1@7/8: G2 -> G3
- pitch s1@15/16: A2 -> B2

## bar 9
- pitch s1@0: B2 -> E2
- pitch s1@1/2: G2 -> G3
- pitch s1@9/16: F2 -> F3
- pitch s1@5/8: E2 -> E3
- pitch s1@11/16: D3 -> D4
- pitch s1@3/4: D3 -> C4
- accidental s1@3/4: 0 -> 1
- pitch s1@13/16: F2 -> B3
- accidental s1@13/16: 1 -> 0
- pitch s1@7/8: E2 -> A3
- pitch s1@15/16: D2 -> G3

## bar 10
- pitch s1@0: E2 -> F3
- accidental s1@0: 0 -> 1
- pitch s1@1/16: E2 -> E3
- pitch s1@1/8: D2 -> D3
- insert_note s1@3/16: + D4/2
- pitch s1@1/4: A2 -> A3
- pitch s1@5/16: D2 -> D4
- pitch s1@3/8: D2 -> F3
- accidental s1@3/8: 0 -> 1
- pitch s1@7/16: A2 -> A3
- pitch s1@1/2: D2 -> D3
- pitch s1@9/16: E2 -> E3
- pitch s1@5/8: F2 -> F3
- accidental s1@5/8: 0 -> 1
- pitch s1@11/16: A2 -> A3
- pitch s1@3/4: B2 -> G3
- pitch s1@13/16: E2 -> F3
- accidental s1@13/16: 0 -> 1
- pitch s1@7/8: F2 -> E3
- pitch s1@15/16: B2 -> D3

## bar 11
- pitch s1@0: E2 -> G3
- accidental s1@0: 0 -> 1
- pitch s1@1/16: D2 -> D3
- pitch s1@1/8: D2 -> F3
- pitch s1@3/16: E2 -> E3
- pitch s1@1/4: D2 -> F3
- pitch s1@5/16: D2 -> D3
- pitch s1@3/8: E2 -> G3
- accidental s1@3/8: 0 -> 1
- pitch s1@7/16: D2 -> D3
- pitch s1@1/2: B2 -> B3
- pitch s1@9/16: F2 -> D3
- accidental s1@9/16: 1 -> 0
- pitch s1@5/8: F2 -> F3
- pitch s1@11/16: E2 -> E3
- pitch s1@3/4: F2 -> F3
- pitch s1@13/16: D2 -> D3
- pitch s1@7/8: E2 -> G3
- accidental s1@7/8: 0 -> 1
- pitch s1@15/16: D2 -> D3

## bar 12
- pitch s1@0: E2 -> C3
- pitch s1@1/16: D2 -> E3
- pitch s1@1/8: E2 -> A3
- pitch s1@3/16: F2 -> B3
- pitch s1@1/4: D2 -> C4
- pitch s1@5/16: E2 -> A3
- pitch s1@3/8: D2 -> E3
- pitch s1@7/16: D2 -> D3
- pitch s1@1/2: D2 -> C3
- pitch s1@9/16: E2 -> E3
- pitch s1@5/8: D2 -> A3
- pitch s1@11/16: D2 -> B3
- pitch s1@3/4: D2 -> C4
- pitch s1@13/16: E2 -> A3
- pitch s1@7/8: D2 -> F3
- accidental s1@7/8: 0 -> 1
- insert_note s1@15/16: + E3/2

## bar 13
- pitch s1@0: D2 -> D3
- accidental s1@0: 0 -> 1
- pitch s1@1/16: D2 -> F3
- accidental s1@1/16: 0 -> 1
- pitch s1@1/8: D2 -> D3
- accidental s1@1/8: 0 -> 1
- pitch s1@3/16: D2 -> F3
- accidental s1@3/16: 0 -> 1
- pitch s1@1/4: D2 -> A3
- pitch s1@5/16: D2 -> F3
- accidental s1@5/16: 0 -> 1
- pitch s1@3/8: A2 -> A3
- pitch s1@7/16: D2 -> F3
- accidental s1@7/16: 0 -> 1
- pitch s1@1/2: D2 -> D3
- accidental s1@1/2: 0 -> 1
- pitch s1@9/16: D2 -> F3
- accidental s1@9/16: 0 -> 1
- pitch s1@5/8: D2 -> D3
- accidental s1@5/8: 0 -> 1
- pitch s1@11/16: D2 -> F3
- accidental s1@11/16: 0 -> 1
- pitch s1@3/4: D2 -> A3
- pitch s1@13/16: D2 -> F3
- accidental s1@13/16: 0 -> 1
- pitch s1@7/8: A2 -> A3
- pitch s1@15/16: D2 -> F3
- accidental s1@15/16: 0 -> 1

## bar 14
- pitch s1@0: E2 -> G3
- pitch s1@1/16: D2 -> F3
- accidental s1@1/16: 0 -> 1
- pitch s1@1/8: D2 -> E3
- pitch s1@3/16: D2 -> G3
- pitch s1@1/4: D2 -> F3
- accidental s1@1/4: 0 -> 1
- pitch s1@5/16: D2 -> G3
- pitch s1@3/8: D2 -> A3
- pitch s1@7/16: D2 -> F3
- accidental s1@7/16: 0 -> 1
- pitch s1@1/2: D2 -> G3
- pitch s1@9/16: D2 -> F3
- accidental s1@9/16: 0 -> 1
- pitch s1@5/8: D2 -> E3
- pitch s1@11/16: D2 -> D3
- pitch s1@3/4: D2 -> C3
- pitch s1@13/16: D2 -> B2
- pitch s1@7/8: D2 -> A2
- pitch s1@15/16: D2 -> G2

## bar 15
- pitch s1@0: G1 -> F2
- accidental s1@0: 0 -> 1
- pitch s1@1/16: D2 -> C3
- pitch s1@1/8: D2 -> D3
- pitch s1@3/16: D2 -> C3
- pitch s1@1/4: D2 -> D3
- pitch s1@5/16: D2 -> C3
- pitch s1@3/8: D2 -> D3
- pitch s1@7/16: D2 -> C3
- pitch s1@1/2: D2 -> F2
- accidental s1@1/2: 0 -> 1
- pitch s1@9/16: D2 -> C3
- pitch s1@5/8: D2 -> D3
- pitch s1@11/16: D2 -> C3
- pitch s1@3/4: D2 -> D3
- pitch s1@13/16: D2 -> C3
- pitch s1@7/8: D2 -> D3
- pitch s1@15/16: D2 -> C3

## bar 16
- pitch s1@0: G1 -> G2
- pitch s1@1/16: D2 -> B2
- pitch s1@1/8: D2 -> F3
- pitch s1@3/16: D2 -> E3
- pitch s1@1/4: D2 -> F3
- pitch s1@5/16: D2 -> B2
- pitch s1@3/8: D2 -> F3
- pitch s1@7/16: D2 -> B2
- pitch s1@1/2: D2 -> G2
- pitch s1@9/16: D2 -> B2
- pitch s1@5/8: D2 -> F3
- pitch s1@11/16: D2 -> E3
- pitch s1@3/4: D2 -> F3
- pitch s1@13/16: D2 -> B2
- pitch s1@7/8: D2 -> F3
- pitch s1@15/16: D2 -> B2

## bar 17
- pitch s1@0: G1 -> G2
- pitch s1@1/16: D2 -> C3
- pitch s1@1/8: D2 -> E3
- pitch s1@3/16: D2 -> D3
- pitch s1@1/4: D2 -> E3
- pitch s1@5/16: D2 -> C3
- pitch s1@3/8: D2 -> E3
- pitch s1@7/16: D2 -> C3
- pitch s1@1/2: D2 -> G2
- pitch s1@9/16: D2 -> C3
- pitch s1@5/8: D2 -> E3
- pitch s1@11/16: D2 -> D3
- pitch s1@3/4: D2 -> E3
- pitch s1@13/16: D2 -> C3
- pitch s1@7/8: D2 -> E3
- pitch s1@15/16: D2 -> C3

## bar 18
- pitch s1@0: G1 -> G2
- pitch s1@1/16: D2 -> F3
- accidental s1@1/16: 0 -> 1
- pitch s1@1/8: D2 -> C4
- pitch s1@3/16: D2 -> B3
- pitch s1@1/4: D2 -> C4
- pitch s1@5/16: D2 -> F3
- accidental s1@5/16: 0 -> 1
- pitch s1@3/8: D2 -> C4
- pitch s1@7/16: D2 -> F3
- accidental s1@7/16: 0 -> 1
- pitch s1@1/2: D2 -> G2
- pitch s1@9/16: D2 -> F3
- accidental s1@9/16: 0 -> 1
- pitch s1@5/8: D2 -> C4
- pitch s1@11/16: D2 -> B3
- pitch s1@3/4: D2 -> C4
- pitch s1@13/16: D2 -> F3
- accidental s1@13/16: 0 -> 1
- pitch s1@7/8: D2 -> C4
- pitch s1@15/16: D2 -> F3
- accidental s1@15/16: 0 -> 1

## bar 19
- pitch s1@0: G1 -> G2
- pitch s1@1/16: D2 -> D3
- pitch s1@1/8: D2 -> B3
- pitch s1@3/16: D2 -> A3
- pitch s1@1/4: D2 -> B3
- pitch s1@5/16: D2 -> G3
- pitch s1@3/8: D2 -> F3
- accidental s1@3/8: 0 -> 1
- pitch s1@7/16: D2 -> E3
- pitch s1@1/2: D2 -> D3
- pitch s1@9/16: D2 -> C3
- pitch s1@5/8: D2 -> B2
- pitch s1@11/16: D2 -> A2
- pitch s1@3/4: D2 -> G2
- pitch s1@13/16: D2 -> F2
- accidental s1@13/16: 0 -> 1
- pitch s1@7/8: D2 -> E2

## bar 20
- pitch s1@0: G1 -> C2
- accidental s1@0: 0 -> 1
- pitch s1@1/16: D2 -> A2
- pitch s1@1/8: D2 -> E3
- pitch s1@3/16: D2 -> F3
- accidental s1@3/16: 0 -> 1
- pitch s1@1/4: D2 -> G3
- pitch s1@5/16: D2 -> E3
- pitch s1@3/8: D2 -> F3
- accidental s1@3/8: 0 -> 1
- pitch s1@7/16: D2 -> G3
- pitch s1@1/2: D2 -> C2
- accidental s1@1/2: 0 -> 1
- pitch s1@9/16: D2 -> A2
- pitch s1@5/8: D2 -> E3
- pitch s1@11/16: D2 -> F3
- accidental s1@11/16: 0 -> 1
- pitch s1@3/4: D2 -> G3
- pitch s1@13/16: D2 -> E3
- pitch s1@7/8: D2 -> F3
- accidental s1@7/8: 0 -> 1
- pitch s1@15/16: D2 -> G3

## bar 21
- pitch s1@0: A1 -> C2
- pitch s1@1/2: A1 -> C2

## bar 22
- accidental s1@11/16: 1 -> 0

## bar 30
- insert_note s1@9/16: + A3/2

## bar 31
- pitch s1@3/8: E3 -> D3
- pitch s1@7/16: F3 -> A3
- accidental s1@7/16: 1 -> 0
- pitch s1@1/2: G3 -> E3
- insert_note s1@9/16: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 32
- split_bar: bar 32 at 3/8
- insert_note s1@1/16: + A3/2
- insert_note s1@1/4: + G3/2
- insert_note s1@5/16: + A3/2
- insert_note s1@3/8: + E3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + F#3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + E3/2

## bar 33
- insert_note s1@1/16: + A3/2
- pitch s1@3/16: F3 -> A3
- accidental s1@3/16: 1 -> 0
- pitch s1@1/4: D3 -> E3
- pitch s1@5/16: G3 -> A3
- insert_note s1@7/16: + A3/2
- pitch s1@9/16: E3 -> A3
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + B3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + D3/2
- insert_note s1@15/16: + A3/2

## bar 34
- pitch s1@0: F3 -> A3
- accidental s1@0: 1 -> 0
- pitch s1@1/8: A3 -> B3
- pitch s1@1/4: A3 -> C4
- insert_note s1@3/8: + D3/2
- pitch s1@1/2: D3 -> B3
- pitch s1@5/8: D3 -> C4
- pitch s1@3/4: D3 -> D4
- pitch s1@7/8: D3 -> B3
- insert_note s1@15/16: + A3/2

## bar 35
- split_bar: bar 35 at 7/16
- insert_note s1@0: + C4/2
- insert_note s1@1/8: + B3/2
- insert_note s1@1/4: + C4/2
- pitch s1@1/2: F3 -> B3
- accidental s1@1/2: 1 -> 0
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + B3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 36
- pitch s1@0: F3 -> A3
- accidental s1@0: 1 -> 0
- insert_note s1@1/16: + A3/2
- pitch s1@3/16: F3 -> A3
- accidental s1@3/16: 1 -> 0
- pitch s1@1/4: G3 -> A3
- insert_note s1@5/16: + A3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + G3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + E3/2
- insert_note s1@15/16: + A3/2

## bar 37
- insert_note s1@3/16: + E3/2
- accidental s1@1/4: 1 -> 0
- pitch s1@5/16: G3 -> D3
- insert_note s1@7/16: + D3/2
- pitch s1@9/16: F3 -> D3
- accidental s1@9/16: 1 -> 0
- accidental s1@5/8: 0 -> 1
- pitch s1@11/16: F3 -> D3
- accidental s1@11/16: 1 -> 0
- insert_note s1@7/8: + Bb3/2
- insert_note s1@15/16: + D3/2

## bar 38
- insert_note s1@5/8: + E4/2
- insert_note s1@11/16: + D3/2
- accidental s1@3/4: 1 -> 0
- insert_note s1@7/8: + F#4/2
- insert_note s1@15/16: + D3/2

## bar 39
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + B3/2
- insert_note s1@7/8: + G4/2
- insert_note s1@15/16: + B3/2

## bar 40
- pitch s1@0: B3 -> G4
- pitch s1@1/16: D3 -> A3
- pitch s1@1/8: C4 -> D3
- pitch s1@3/16: D3 -> A3
- accidental s1@1/4: 1 -> 0
- accidental s1@3/8: 1 -> 0
- accidental s1@1/2: 1 -> 0
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + A3/2
- accidental s1@3/4: 1 -> 0
- insert_note s1@7/8: + G4/2
- insert_note s1@15/16: + A3/2

## bar 41
- merge_bar: bar 41 + bar 42
- split_bar: bar 41 at 17/16
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + C4/2
- insert_note s1@7/8: + F#4/2
- pitch s1@19/16: E4 -> C4
- move s1@19/16: 19/16 -> 15/16

## bar 42
- pitch s1@0: G4 -> G2
- chord s1@0: True -> False
- duration s1@0: 2 -> 32
- tie s1@0: start -> None
- delete_note s1@0: - B3/2 tie=start
- chord s1@15/16: False -> True
- move s1@15/16: 15/16 -> 0
- duration s1@0: 24 -> 32
- tie s1@0: stop -> None
- move s1@15/16: 15/16 -> 0
- duration s1@0: 24 -> 32
- tie s1@0: stop -> None
