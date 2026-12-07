# Edit list: s1-prelude / real-cellofun-clean (legato2)

**PROVEN** · 89 edits · merge_bar 3, split_bar 2, insert_note 41, delete_note 4, pitch 22, accidental 9, duration 6, tie 2

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [43] | pass |
| bar_lengths | FAIL [31, 32, 33, 34, 35, 36, 37, 38, 'count'] | pass |
| note_band | FAIL [32, 33, 34, 37, 38, 42, 'count'] | pass |
| meter_fill | FAIL [31, 32, 33, 34, 35, 36, 37, 38] | pass |

## bar 2
- pitch s1@5/16: G3 -> E3
- pitch s1@7/16: G3 -> E3

## bar 6
- pitch s1@1/2: E3 -> C3
- accidental s1@1/2: 0 -> 1

## bar 8
- pitch s1@5/8: E3 -> G3
- pitch s1@11/16: D3 -> F3
- accidental s1@11/16: 0 -> 1

## bar 11
- pitch s1@15/16: F3 -> D3

## bar 12
- pitch s1@1/2: E3 -> C3
- pitch s1@9/16: G3 -> E3

## bar 16
- pitch s1@5/8: D3 -> F3
- pitch s1@11/16: C3 -> E3

## bar 22
- pitch s1@9/16: C3 -> A2

## bar 24
- pitch s1@1/2: A3 -> C4
- pitch s1@3/4: B2 -> D3

## bar 29
- pitch s1@1/2: F3 -> D3
- accidental s1@1/2: 1 -> 0

## bar 31
- split_bar: bar 31 at 1/2
- insert_note s1@1/4: + F#3/2
- insert_note s1@3/8: + D3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + E3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + E3/2

## bar 32
- merge_bar: bar 32 + bar 33
- split_bar: bar 32 at 5/8
- insert_note s1@0: + F#3/2
- insert_note s1@1/8: + D3/2
- insert_note s1@5/16: + A3/2
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@7/8: + E3/2

## bar 33
- merge_bar: bar 33 + bar 34
- merge_bar: bar 33 + bar 34
- insert_note s1@0: + F#3/2
- pitch s1@1/8: F3 -> D3
- accidental s1@1/8: 1 -> 0
- pitch s1@3/16: G3 -> A3
- insert_note s1@5/16: + A3/2
- tie s1@9/16: start -> None
- tie s1@5/8: stop -> None
- insert_note s1@11/16: + A3/2
- insert_note s1@7/8: + D3/2
- insert_note s1@15/16: + A3/2

## bar 34
- insert_note s1@1/16: + A3/2
- pitch s1@3/8: F3 -> D3
- accidental s1@3/8: 1 -> 0
- insert_note s1@7/16: + A3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 35
- insert_note s1@1/16: + A3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@7/16: + A3/2
- pitch s1@7/8: A3 -> G3

## bar 36
- insert_note s1@1/16: + A3/2
- duration s1@3/16: 4 -> 2
- duration s1@1/4: 4 -> 2
- duration s1@5/16: 4 -> 2
- insert_note s1@3/8: + F#3/2
- insert_note s1@1/2: + G3/2
- insert_note s1@5/8: + F#3/2
- insert_note s1@11/16: + A3/2
- pitch s1@13/16: F3 -> A3
- accidental s1@13/16: 1 -> 0
- insert_note s1@7/8: + E3/2
- insert_note s1@15/16: + A3/2

## bar 37
- insert_note s1@5/16: + D3/2
- insert_note s1@7/16: + D3/2
- insert_note s1@5/8: + G#3/2
- insert_note s1@11/16: + D3/2
- insert_note s1@3/4: + A3/2
- insert_note s1@13/16: + D3/2
- insert_note s1@7/8: + Bb3/2
- insert_note s1@15/16: + D3/2

## bar 39
- pitch s1@5/8: F3 -> D3
- accidental s1@5/8: 1 -> 0

## bar 41
- pitch s1@1/8: F3 -> D3
- accidental s1@1/8: 1 -> 0
- pitch s1@5/8: F3 -> D3
- accidental s1@5/8: 1 -> 0

## bar 42
- duration s1@0: 4 -> 32
- duration s1@0: 4 -> 32
- duration s1@0: 4 -> 32
- delete_note s1@1: - B3/4 tie=start
- delete_note s1@1: - B3/24 tie=stop
- delete_note s1@1: - G4/4 chord tie=start
- delete_note s1@1: - G4/24 chord tie=stop
