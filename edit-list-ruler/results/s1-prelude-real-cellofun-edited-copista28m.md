# Edit list: s1-prelude / real-cellofun-edited (copista28m)

**PROVEN** · 35 edits · merge_bar 1, insert_note 6, delete_note 6, rest 6, pitch 1, accidental 1, duration 5, tie 1, move 8

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [43] | pass |
| bar_lengths | FAIL [38, 'count'] | pass |
| note_band | FAIL [33, 34, 42, 'count'] | pass |
| meter_fill | FAIL [38] | pass |

## bar 4
- insert_note s1@1/16: + G3/2
- move s1@3/16: 3/16 -> 1/8

## bar 16
- duration s1@0: 4/3 -> 2
- insert_note s1@1/16: + B2/2
- move s1@5/24: 5/24 -> 1/8
- insert_note s1@13/16: + B2/2
- move s1@15/16: 15/16 -> 7/8

## bar 32
- move s1@7/16: 7/16 -> 3/8
- move s1@7/16: 7/16 -> 1/2

## bar 33
- merge_bar: bar 33 + bar 34
- rest s1@1/2: - rest/16
- rest s1@1: - rest/16

## bar 34
- rest s1@1/8: - rest/4
- move s1@1/8: 1/8 -> 1/4
- insert_note s1@1/2: + B3/2
- rest s1@9/16: - rest/4
- delete_note s1@9/16: - B3/2
- insert_note s1@3/4: + D4/2
- delete_note s1@13/16: - D4/2
- duration s1@15/16: 4/3 -> 2
- rest s1@1: - rest/2/3

## bar 37
- rest s1@1/8: - rest/4
- insert_note s1@1/2: + G3/2
- delete_note s1@9/16: - G3/4/3
- move s1@31/48: 31/48 -> 5/8
- pitch s1@7/8: A3 -> B3
- accidental s1@7/8: 1 -> -1

## bar 42
- duration s1@0: 4 -> 32
- duration s1@0: 4 -> 32
- move s1@1: 1 -> 0
- duration s1@0: 4 -> 32
- tie s1@0: start -> None
- delete_note s1@1: - B3/4 tie=start
- delete_note s1@1: - B3/24 tie=stop
- delete_note s1@1: - G4/24 chord tie=stop
