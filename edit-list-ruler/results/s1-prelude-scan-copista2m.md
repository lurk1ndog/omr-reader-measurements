# Edit list: s1-prelude / scan (copista2m)

**PROVEN** · 448 edits · merge_bar 3, split_bar 13, insert_note 233, delete_note 26, rest 5, pitch 80, accidental 37, duration 33, tie 4, move 14

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [32] | pass |
| bar_lengths | FAIL [1, 3, 7, 10, 12, 13, 'count'] | pass |
| note_band | FAIL [1, 2, 5, 6, 7, 11, 12, 13, 15, 16, 32, 'count'] | pass |
| meter_fill | FAIL [3, 7, 10, 12, 13] | pass |

## bar 1
- merge_bar: bar 1 + bar 2
- merge_bar: bar 1 + bar 2
- delete_note s1@0: - C4/4
- delete_note s1@15/16: - C4/2
- delete_note s1@15/16: - A3/2
- delete_note s1@15/16: - C4/2
- rest s1@15/16: - rest/24
- delete_note s1@7/16: - C4/4/3
- delete_note s1@25/48: - C4/4/3
- delete_note s1@29/48: - C4/2
- move s1@35/48: 35/48 -> 0
- move s1@1/16: 1/16 -> 1/8
- insert_note s1@3/16: + A3/2
- move s1@1/16: 1/16 -> 1/4
- move s1@1/16: 1/16 -> 5/16
- duration s1@5/16: 4 -> 2
- duration s1@3/8: 8/3 -> 2
- duration s1@7/16: 4/3 -> 2
- duration s1@1/2: 4/3 -> 2
- duration s1@9/16: 4/3 -> 2
- duration s1@5/8: 4/3 -> 2
- duration s1@11/16: 4/3 -> 2
- duration s1@13/16: 4/3 -> 2
- duration s1@7/8: 4/3 -> 2
- move s1@1/48: 1/48 -> 15/16

## bar 2
- split_bar: bar 2 at 1/2
- duration s1@0: 4/3 -> 2
- delete_note s1@1/16: - B3/4/3
- duration s1@1/16: 4/3 -> 2
- pitch s1@1/8: D4 -> C4
- insert_note s1@3/16: + B3/2
- insert_note s1@5/16: + E3/2
- duration s1@3/8: 8/3 -> 2
- insert_note s1@7/16: + E3/2
- insert_note s1@1/2: + G2/2
- insert_note s1@9/16: + E3/2
- insert_note s1@5/8: + C4/2
- duration s1@11/16: 4/3 -> 2
- insert_note s1@3/4: + C4/2
- duration s1@13/16: 4/3 -> 2
- duration s1@7/8: 4/3 -> 2
- duration s1@15/16: 4/3 -> 2

## bar 3
- duration s1@0: 4/3 -> 2
- pitch s1@1/16: E3 -> F3
- accidental s1@1/16: 0 -> 1
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- delete_note s1@3/16: - B3/2
- pitch s1@5/16: E3 -> F3
- accidental s1@5/16: 0 -> 1
- pitch s1@7/16: E3 -> F3
- accidental s1@7/16: 0 -> 1
- insert_note s1@1/2: + G2/2
- insert_note s1@9/16: + F#3/2
- insert_note s1@5/8: + C4/2
- insert_note s1@11/16: + B3/2
- insert_note s1@3/4: + C4/2
- insert_note s1@13/16: + F#3/2
- insert_note s1@7/8: + C4/2
- insert_note s1@15/16: + F#3/2

## bar 4
- split_bar: bar 4 at 0
- insert_note s1@0: + G2/2
- insert_note s1@1/16: + G3/2
- insert_note s1@1/8: + B3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@1/4: + B3/2
- insert_note s1@5/16: + G3/2
- insert_note s1@3/8: + B3/2
- insert_note s1@7/16: + G3/2
- insert_note s1@1/2: + G2/2
- insert_note s1@9/16: + G3/2
- insert_note s1@5/8: + B3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + B3/2
- insert_note s1@13/16: + G3/2
- insert_note s1@7/8: + B3/2
- insert_note s1@15/16: + F#3/2

## bar 5
- insert_note s1@0: + G2/2
- pitch s1@1/16: E2 -> E3
- pitch s1@1/8: C3 -> B3
- accidental s1@1/8: 1 -> 0
- insert_note s1@3/16: + A3/2
- pitch s1@3/8: D3 -> B3
- move s1@3/8: 3/8 -> 1/4
- duration s1@1/4: 4 -> 2
- insert_note s1@5/16: + G3/2
- insert_note s1@3/8: + F#3/2
- insert_note s1@7/16: + G3/2
- duration s1@1/2: 4 -> 2
- pitch s1@9/16: D3 -> G3
- pitch s1@5/8: C3 -> F3
- insert_note s1@11/16: + G3/2
- pitch s1@13/16: A2 -> D3
- pitch s1@7/8: G3 -> C3
- accidental s1@7/8: 0 -> 1
- pitch s1@15/16: F3 -> B2
- accidental s1@15/16: 1 -> 0
- rest s1@1: - rest/4

## bar 6
- split_bar: bar 6 at 5/8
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

## bar 7
- pitch s1@0: E3 -> F3
- accidental s1@0: 0 -> 1
- insert_note s1@1/16: + A3/2
- pitch s1@1/4: B3 -> D4
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + F#3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + G3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + D3/2
- insert_note s1@13/16: + F#3/2
- insert_note s1@7/8: + E3/2
- insert_note s1@15/16: + D3/2

## bar 8
- move s1@1/16: 1/16 -> 0
- insert_note s1@1/16: + B2/2
- insert_note s1@1/8: + G3/2
- pitch s1@1/4: B2 -> G3
- duration s1@1/4: 4 -> 2
- pitch s1@5/16: E3 -> B2
- pitch s1@3/8: D3 -> G3
- pitch s1@7/16: D4 -> B2
- pitch s1@1/2: A3 -> E2
- pitch s1@5/8: D4 -> G3
- pitch s1@3/4: B2 -> G3
- delete_note s1@13/16: - A3/2
- delete_note s1@13/16: - E2/2
- delete_note s1@13/16: - D3/2
- delete_note s1@13/16: - E3/2
- delete_note s1@7/8: - F#3/2
- delete_note s1@7/8: - A3/2
- delete_note s1@15/16: - B2/2
- delete_note s1@9/8: - F#3/2
- delete_note s1@9/8: - E3/2
- move s1@9/8: 9/8 -> 15/16
- delete_note s1@19/16: - D3/2

## bar 9
- split_bar: bar 9 at 0
- insert_note s1@0: + E2/2
- insert_note s1@1/16: + C#3/2
- insert_note s1@1/8: + D3/2
- insert_note s1@3/16: + E3/2
- insert_note s1@1/4: + D3/2
- insert_note s1@5/16: + C#3/2
- insert_note s1@3/8: + B2/2
- insert_note s1@7/16: + A2/2
- insert_note s1@1/2: + G3/2
- insert_note s1@9/16: + F#3/2
- insert_note s1@5/8: + E3/2
- insert_note s1@11/16: + D4/2
- insert_note s1@3/4: + C#4/2
- insert_note s1@13/16: + B3/2
- insert_note s1@7/8: + A3/2
- insert_note s1@15/16: + G3/2

## bar 10
- split_bar: bar 10 at 0
- insert_note s1@0: + F#3/2
- insert_note s1@1/16: + E3/2
- insert_note s1@1/8: + D3/2
- insert_note s1@3/16: + D4/2
- insert_note s1@1/4: + A3/2
- insert_note s1@5/16: + D4/2
- insert_note s1@3/8: + F#3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + D3/2
- insert_note s1@9/16: + E3/2
- insert_note s1@5/8: + F#3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + G3/2
- insert_note s1@13/16: + F#3/2
- insert_note s1@7/8: + E3/2
- insert_note s1@15/16: + D3/2

## bar 11
- insert_note s1@1/16: + D3/2
- accidental s1@3/16: 1 -> 0
- duration s1@3/16: 4 -> 2
- delete_note s1@5/16: - B3/2
- delete_note s1@7/16: - A3/2
- insert_note s1@5/8: + F3/2
- pitch s1@11/16: G3 -> E3
- accidental s1@11/16: 1 -> 0
- insert_note s1@13/16: + D3/2
- pitch s1@7/8: E3 -> G3
- pitch s1@15/16: F3 -> D3

## bar 12
- duration s1@0: 4 -> 2
- insert_note s1@1/16: + E3/2
- pitch s1@3/8: B3 -> E3
- insert_note s1@9/16: + E3/2
- move s1@11/16: 11/16 -> 5/8
- insert_note s1@7/8: + F#3/2
- accidental s1@1: 1 -> 0
- move s1@1: 1 -> 15/16
- delete_note s2@1/16: - C5/2
- delete_note s2@5/16: - C5/2
- delete_note s2@7/16: - C5/2
- delete_note s2@7/16: - D5/2
- rest s2@7/16: - rest/10

## bar 13
- split_bar: bar 13 at 0
- insert_note s1@0: + D#3/2
- insert_note s1@1/16: + F#3/2
- insert_note s1@1/8: + D#3/2
- insert_note s1@3/16: + F#3/2
- insert_note s1@1/4: + A3/2
- insert_note s1@5/16: + F#3/2
- insert_note s1@3/8: + A3/2
- insert_note s1@7/16: + F#3/2
- insert_note s1@1/2: + D#3/2
- insert_note s1@9/16: + F#3/2
- insert_note s1@5/8: + D#3/2
- insert_note s1@11/16: + F#3/2
- insert_note s1@3/4: + A3/2
- insert_note s1@13/16: + F#3/2
- insert_note s1@7/8: + A3/2
- insert_note s1@15/16: + F#3/2

## bar 14
- split_bar: bar 14 at 9/16
- pitch s1@0: C2 -> G3
- accidental s1@0: 1 -> 0
- duration s1@0: 4 -> 2
- insert_note s1@1/16: + F#3/2
- insert_note s1@1/8: + E3/2
- pitch s1@3/16: G2 -> G3
- pitch s1@1/4: A2 -> F3
- accidental s1@1/4: 0 -> 1
- duration s1@1/4: 4 -> 2
- pitch s1@5/16: E3 -> G3
- pitch s1@3/8: D3 -> A3
- pitch s1@7/16: E3 -> F3
- accidental s1@7/16: 0 -> 1
- insert_note s1@9/16: + F#3/2
- insert_note s1@5/8: + E3/2
- insert_note s1@11/16: + D3/2
- insert_note s1@3/4: + C3/2
- insert_note s1@13/16: + B2/2
- insert_note s1@7/8: + A2/2
- insert_note s1@15/16: + G2/2

## bar 15
- pitch s1@0: D3 -> F2
- accidental s1@0: 0 -> 1
- pitch s1@1/16: E3 -> C3
- pitch s1@1/8: F3 -> D3
- accidental s1@1/8: 1 -> 0
- pitch s1@3/16: C2 -> C3
- accidental s1@3/16: 1 -> 0
- pitch s1@3/8: A2 -> D3
- insert_note s1@7/16: + C3/2
- pitch s1@9/16: B2 -> F2
- accidental s1@9/16: 0 -> 1
- move s1@9/16: 9/16 -> 1/2
- insert_note s1@9/16: + C3/2
- pitch s1@11/16: A2 -> C3
- insert_note s1@3/4: + D3/2
- insert_note s1@13/16: + C3/2
- insert_note s1@7/8: + D3/2
- insert_note s1@15/16: + C3/2

## bar 16
- split_bar: bar 16 at 11/16
- insert_note s1@0: + G2/2
- insert_note s1@1/16: + B2/2
- insert_note s1@1/8: + F3/2
- move s1@5/8: 5/8 -> 3/16
- insert_note s1@1/4: + F3/2
- insert_note s1@5/16: + B2/2
- insert_note s1@3/8: + F3/2
- insert_note s1@7/16: + B2/2
- insert_note s1@9/16: + B2/2
- accidental s1@5/8: 1 -> 0
- insert_note s1@11/16: + E3/2
- pitch s1@3/4: F2 -> F3
- accidental s1@3/4: 1 -> 0
- insert_note s1@13/16: + B2/2
- insert_note s1@7/8: + F3/2
- insert_note s1@15/16: + B2/2

## bar 17
- pitch s1@0: D3 -> G2
- pitch s1@1/16: C2 -> C3
- pitch s1@3/16: D2 -> D3
- pitch s1@1/4: F3 -> E3
- accidental s1@1/4: 1 -> 0
- insert_note s1@5/16: + C3/2
- insert_note s1@3/8: + E3/2
- insert_note s1@7/16: + C3/2
- insert_note s1@1/2: + G2/2
- insert_note s1@9/16: + C3/2
- insert_note s1@5/8: + E3/2
- insert_note s1@11/16: + D3/2
- insert_note s1@3/4: + E3/2
- insert_note s1@13/16: + C3/2
- insert_note s1@7/8: + E3/2
- insert_note s1@15/16: + C3/2

## bar 18
- split_bar: bar 18 at 7/8
- pitch s1@0: C2 -> G2
- insert_note s1@1/16: + F#3/2
- pitch s1@1/8: C2 -> C4
- pitch s1@3/16: A2 -> B3
- pitch s1@1/4: A2 -> C4
- duration s1@1/4: 4 -> 2
- pitch s1@5/16: D3 -> F3
- accidental s1@5/16: 0 -> 1
- duration s1@5/16: 4 -> 2
- insert_note s1@3/8: + C4/2
- pitch s1@1/2: B3 -> G2
- insert_note s1@9/16: + F#3/2
- accidental s1@5/8: 1 -> 0
- pitch s1@11/16: D4 -> B3
- tie s1@11/16: start -> None
- pitch s1@3/4: D4 -> C4
- tie s1@3/4: stop -> None
- insert_note s1@13/16: + F#3/2
- pitch s1@7/8: C2 -> C4
- duration s1@7/8: 4 -> 2
- insert_note s1@15/16: + F#3/2

## bar 19
- split_bar: bar 19 at 0
- insert_note s1@0: + G2/2
- insert_note s1@1/16: + D3/2
- insert_note s1@1/8: + B3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@1/4: + B3/2
- insert_note s1@5/16: + G3/2
- insert_note s1@3/8: + F#3/2
- insert_note s1@7/16: + E3/2
- insert_note s1@1/2: + D3/2
- insert_note s1@9/16: + C3/2
- insert_note s1@5/8: + B2/2
- insert_note s1@11/16: + A2/2
- insert_note s1@3/4: + G2/2
- insert_note s1@13/16: + F#2/2
- insert_note s1@7/8: + E2/2
- insert_note s1@15/16: + D2/2

## bar 20
- pitch s1@0: B2 -> C2
- accidental s1@0: 0 -> 1
- delete_note s1@1/8: - B2/2
- pitch s1@3/16: C3 -> F3
- accidental s1@3/16: 0 -> 1
- pitch s1@1/4: D3 -> G3
- insert_note s1@3/8: + F#3/2
- insert_note s1@7/16: + G3/2
- insert_note s1@1/2: + C#2/2
- insert_note s1@9/16: + A2/2
- insert_note s1@13/16: + E3/2
- insert_note s1@7/8: + F#3/2
- insert_note s1@15/16: + G3/2

## bar 21
- split_bar: bar 21 at 0
- insert_note s1@0: + C2/2
- insert_note s1@1/16: + A2/2
- insert_note s1@1/8: + D3/2
- insert_note s1@3/16: + E3/2
- insert_note s1@1/4: + F#3/2
- insert_note s1@5/16: + D3/2
- insert_note s1@3/8: + E3/2
- insert_note s1@7/16: + F#3/2
- insert_note s1@1/2: + C2/2
- insert_note s1@9/16: + A2/2
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + E3/2
- insert_note s1@3/4: + F#3/2
- insert_note s1@13/16: + D3/2
- insert_note s1@7/8: + E3/2
- insert_note s1@15/16: + F#3/2

## bar 22
- split_bar: bar 22 at 1
- pitch s1@0: A3 -> C2
- pitch s1@1/16: F3 -> A2
- accidental s1@1/16: 1 -> 0
- pitch s1@3/16: E3 -> F3
- accidental s1@3/16: 0 -> 1
- pitch s1@1/4: G3 -> A3
- duration s1@1/4: 4 -> 2
- pitch s1@5/16: F3 -> C4
- pitch s1@3/8: A3 -> D4
- duration s1@3/8: 2 -> 4
- tie s1@3/8: None -> start
- pitch s1@1/2: G3 -> D4
- tie s1@1/2: None -> stop
- pitch s1@9/16: B3 -> A2
- pitch s1@5/8: A3 -> B2
- pitch s1@11/16: C4 -> C3
- pitch s1@3/4: B3 -> D3
- pitch s1@13/16: A3 -> E3
- pitch s1@7/8: C4 -> F3
- accidental s1@7/8: 0 -> 1
- pitch s1@15/16: B3 -> G3

## bar 23
- pitch s1@1/16: G3 -> F3
- accidental s1@1/16: 0 -> 1
- insert_note s1@1/8: + D3/2
- insert_note s1@3/16: + E3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + F#3/2
- insert_note s1@11/16: + G3/2
- insert_note s1@3/4: + A3/2
- insert_note s1@13/16: + B3/2
- insert_note s1@7/8: + C4/2

## bar 24
- accidental s1@0: 0 -> -1
- duration s1@1/4: 4 -> 2
- accidental s1@5/16: 1 -> 0
- insert_note s1@3/8: + B3/2
- accidental s1@7/16: 1 -> 0
- pitch s1@1/2: B3 -> C4
- pitch s1@9/16: B3 -> A3
- pitch s1@5/8: C4 -> F3
- pitch s1@11/16: C4 -> E3
- accidental s1@11/16: 1 -> 0
- pitch s1@3/4: C4 -> D3
- accidental s1@3/4: 1 -> 0
- pitch s1@13/16: A3 -> A2
- insert_note s1@7/8: + B2/2
- accidental s1@15/16: 1 -> 0
- rest s1@1: - rest/2

## bar 25
- merge_bar: bar 25 + bar 26
- split_bar: bar 25 at 7/4
- insert_note s1@0: + D2/2
- insert_note s1@1/16: + A2/2
- insert_note s1@1/8: + D3/2
- move s1@13/16: 13/16 -> 3/16
- pitch s1@1/4: B3 -> A3
- accidental s1@1/4: 1 -> 0
- insert_note s1@3/8: + C4/2
- pitch s1@7/16: E3 -> A3
- insert_note s1@9/16: + G3/2
- rest s1@5/8: - rest/2
- move s1@19/16: 19/16 -> 5/8
- insert_note s1@11/16: + C3/2
- insert_note s1@3/4: + B2/2
- pitch s1@13/16: A3 -> G2
- accidental s1@13/16: 1 -> 0
- insert_note s1@15/16: + B2/2

## bar 26
- insert_note s1@0: + D2/2
- insert_note s1@1/16: + G2/2
- duration s1@1/8: 4 -> 2
- pitch s1@3/16: C3 -> D3
- insert_note s1@1/4: + G3/2
- accidental s1@5/16: 1 -> 0
- insert_note s1@3/8: + B3/2
- insert_note s1@7/16: + G3/2
- insert_note s1@1/2: + C#4/2
- insert_note s1@9/16: + Bb3/2
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + Bb3/2
- insert_note s1@3/4: + Bb3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + G#3/2
- insert_note s1@15/16: + A3/2
