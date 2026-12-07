# Edit list: s1-prelude / real-cellofun-edited (audiveris)

**PROVEN** · 69 edits · merge_bar 1, insert_note 54, delete_note 3, pitch 1, accidental 1, duration 3, tie 4, move 2

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [43] | pass |
| bar_lengths | FAIL [31, 32, 33, 34, 35, 36, 37, 38, 'count'] | pass |
| note_band | FAIL [31, 32, 33, 34, 35, 36, 37, 38, 42, 'count'] | pass |
| meter_fill | FAIL [31, 32, 33, 34, 35, 36, 37, 38] | pass |

## bar 31
- insert_note s1@5/16: + A3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 32
- insert_note s1@1/16: + A3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@5/16: + A3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 33
- merge_bar: bar 33 + bar 34
- insert_note s1@1/16: + A3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@5/16: + A3/2
- insert_note s1@7/16: + A3/2
- move s1@5/4: 5/4 -> 1/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 34
- insert_note s1@1/16: + A3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@5/16: + A3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 35
- insert_note s1@1/16: + A3/2
- insert_note s1@3/16: + A3/2
- tie s1@5/16: start -> None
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
- tie s1@0: start -> None
- insert_note s1@1/16: + A3/2
- tie s1@1/4: start -> None
- insert_note s1@5/16: + A3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 37
- insert_note s1@5/16: + D3/2
- insert_note s1@7/16: + D3/2
- insert_note s1@9/16: + D3/2
- insert_note s1@11/16: + D3/2
- insert_note s1@13/16: + D3/2
- pitch s1@7/8: A3 -> B3
- accidental s1@7/8: 1 -> -1
- insert_note s1@15/16: + D3/2

## bar 42
- duration s1@0: 4 -> 32
- duration s1@0: 4 -> 32
- move s1@1: 1 -> 0
- duration s1@0: 4 -> 32
- tie s1@0: start -> None
- delete_note s1@1: - B3/4 tie=start
- delete_note s1@1: - B3/24 tie=stop
- delete_note s1@1: - G4/24 chord tie=stop
