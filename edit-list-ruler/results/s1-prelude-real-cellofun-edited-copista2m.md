# Edit list: s1-prelude / real-cellofun-edited (copista2m)

**PROVEN** · 39 edits · merge_bar 1, insert_note 1, delete_note 3, rest 2, pitch 1, accidental 1, duration 20, tie 1, grace 1, move 8

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [43] | pass |
| bar_lengths | FAIL ['count'] | pass |
| note_band | FAIL [33, 34, 42, 'count'] | pass |
| meter_fill | pass | pass |

## bar 9
- duration s1@3/8: 4/3 -> 2
- move s1@23/48: 23/48 -> 7/16
- duration s1@7/16: 4/3 -> 2

## bar 16
- duration s1@0: 4/3 -> 2
- insert_note s1@1/16: + B2/2
- move s1@5/24: 5/24 -> 1/8

## bar 30
- grace s1@1/2: True -> False

## bar 33
- merge_bar: bar 33 + bar 34
- duration s1@3/8: 4/3 -> 2
- duration s1@7/16: 4/3 -> 2
- rest s1@1/2: - rest/52/3
- rest s1@1: - rest/16

## bar 34
- move s1@23/24: 23/24 -> 15/16
- duration s1@15/16: 4/3 -> 2

## bar 37
- duration s1@1/2: 4/3 -> 2
- duration s1@9/16: 4/3 -> 2
- move s1@17/24: 17/24 -> 5/8
- duration s1@5/8: 4/3 -> 2
- duration s1@11/16: 4/3 -> 2
- pitch s1@7/8: A3 -> B3
- accidental s1@7/8: 1 -> -1

## bar 41
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- duration s1@1/8: 4/3 -> 2
- move s1@13/48: 13/48 -> 3/16
- duration s1@3/16: 4/3 -> 2
- duration s1@1/2: 4/3 -> 2
- duration s1@9/16: 4/3 -> 2
- move s1@2/3: 2/3 -> 5/8
- move s1@17/24: 17/24 -> 11/16
- duration s1@11/16: 4/3 -> 2

## bar 42
- duration s1@0: 2 -> 32
- duration s1@0: 2 -> 32
- move s1@1: 1 -> 0
- duration s1@0: 4 -> 32
- tie s1@0: start -> None
- delete_note s1@1: - B3/2 tie=start
- delete_note s1@1: - B3/24 tie=stop
- delete_note s1@1: - G4/24 chord tie=stop
