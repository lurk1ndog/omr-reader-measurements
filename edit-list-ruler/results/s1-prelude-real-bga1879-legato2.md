# Edit list: s1-prelude / real-bga1879 (legato2)

**PROVEN** · 97 edits · insert_note 24, delete_note 6, rest 12, pitch 32, accidental 9, duration 9, tie 2, chord 1, move 2

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [2, 10, 24, 33, 34, 35, 36] | pass |
| note_band | pass | pass |
| meter_fill | FAIL [2, 10, 24, 33, 34, 35, 36] | pass |

## bar 2
- duration s1@3/4: 1 -> 2
- duration s1@13/16: 1 -> 2

## bar 5
- insert_note s1@1/2: + E3/2
- accidental s1@5/8: -1 -> 1
- delete_note s1@15/16: - D3/2

## bar 7
- pitch s1@11/16: F3 -> A3
- accidental s1@11/16: 1 -> 0

## bar 10
- pitch s1@1/4: B3 -> A3
- duration s1@1/2: 1 -> 2
- pitch s1@9/16: G3 -> E3
- duration s1@9/16: 1 -> 2
- duration s1@5/8: 1 -> 2
- insert_note s1@11/16: + A3/2
- delete_note s1@1: - F#3/2

## bar 11
- insert_note s1@1/16: + D3/2
- accidental s1@1/8: 1 -> 0
- accidental s1@1/4: 1 -> 0
- delete_note s1@5/16: - G#3/2
- insert_note s1@9/16: + D3/2
- delete_note s1@13/16: - D3/2

## bar 14
- insert_note s1@13/16: + B2/2
- delete_note s1@1: - F#2/2

## bar 15
- delete_note s1@1/16: - D3/2
- insert_note s1@3/16: + C3/2

## bar 16
- pitch s1@1/16: D3 -> B2
- pitch s1@5/16: D3 -> B2
- pitch s1@7/16: D3 -> B2
- pitch s1@5/8: D3 -> F3

## bar 17
- pitch s1@0: A2 -> G2
- pitch s1@1/8: C3 -> E3

## bar 18
- pitch s1@0: B2 -> G2
- pitch s1@1/8: B3 -> C4

## bar 22
- pitch s1@1/4: B3 -> A3
- tie s1@3/8: None -> start
- tie s1@1/2: None -> stop

## bar 24
- duration s1@5/16: 1 -> 2
- duration s1@3/8: 1 -> 2
- duration s1@7/16: 1 -> 2

## bar 26
- pitch s1@1/8: D3 -> B2

## bar 29
- pitch s1@5/8: A3 -> B3

## bar 30
- pitch s1@0: E3 -> C3

## bar 31
- pitch s1@3/8: F3 -> D3
- accidental s1@3/8: 1 -> 0

## bar 33
- pitch s1@5/8: B3 -> A3
- insert_note s1@11/16: + A3/2
- pitch s1@13/16: F3 -> A3
- accidental s1@13/16: 1 -> 0
- insert_note s1@7/8: + D3/2
- duration s1@15/16: 4 -> 2

## bar 34
- insert_note s1@1/16: + A3/2
- insert_note s1@3/16: + A3/2
- rest s1@1/4: - rest/4
- pitch s1@1/4: B3 -> C4
- insert_note s1@3/8: + D3/2
- insert_note s1@7/16: + A3/2
- rest s1@1/2: - rest/2
- rest s1@9/16: - rest/2
- pitch s1@9/16: D4 -> A3
- insert_note s1@5/8: + C4/2
- insert_note s1@11/16: + A3/2
- rest s1@3/4: - rest/2
- pitch s1@13/16: C4 -> A3
- rest s1@7/8: - rest/2
- pitch s1@7/8: D4 -> B3
- pitch s1@15/16: C4 -> A3
- rest s1@1: - rest/2

## bar 35
- insert_note s1@1/16: + A3/2
- rest s1@1/4: - rest/2
- pitch s1@5/16: B3 -> A3
- insert_note s1@7/16: + A3/2
- rest s1@1/2: - rest/2
- insert_note s1@9/16: + A3/2
- rest s1@5/8: - rest/2
- insert_note s1@11/16: + A3/2
- rest s1@3/4: - rest/2
- insert_note s1@7/8: + G3/2
- insert_note s1@15/16: + A3/2
- rest s1@1: - rest/2

## bar 36
- insert_note s1@3/16: + A3/2
- rest s1@1/4: - rest/2
- insert_note s1@5/16: + A3/2
- insert_note s1@7/16: + A3/2

## bar 37
- pitch s1@7/16: G3 -> D3
- pitch s1@1/2: E3 -> G3

## bar 40
- pitch s1@9/16: B3 -> A3

## bar 41
- pitch s1@3/8: A4 -> F4
- accidental s1@3/8: 0 -> 1
- pitch s1@1/2: A4 -> F4
- accidental s1@1/2: 0 -> 1
- pitch s1@3/4: A4 -> F4
- accidental s1@3/4: 0 -> 1

## bar 42
- insert_note s1@0: + G2/32
- pitch s1@1: D2 -> B3
- chord s1@1: False -> True
- move s1@1: 1 -> 0
- pitch s1@1: A2 -> G4
- move s1@1: 1 -> 0
