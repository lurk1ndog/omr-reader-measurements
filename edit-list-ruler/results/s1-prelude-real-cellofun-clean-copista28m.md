# Edit list: s1-prelude / real-cellofun-clean (copista28m)

**PROVEN** · 26 edits · merge_bar 1, insert_note 3, delete_note 5, rest 3, pitch 1, accidental 1, duration 3, tie 1, move 8

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [43] | pass |
| bar_lengths | FAIL ['count'] | pass |
| note_band | FAIL [33, 34, 42, 'count'] | pass |
| meter_fill | pass | pass |

## bar 16
- insert_note s1@13/16: + B2/2
- move s1@15/16: 15/16 -> 7/8

## bar 31
- rest s1@1/16: - rest/30

## bar 33
- merge_bar: bar 33 + bar 34
- move s1@3/8: 3/8 -> 7/16
- rest s1@1/2: - rest/18
- rest s1@1: - rest/16

## bar 35
- move s1@9/16: 9/16 -> 5/8
- move s1@13/16: 13/16 -> 3/4

## bar 36
- delete_note s1@13/16: - E3/2
- insert_note s1@7/8: + E3/2
- move s1@1: 1 -> 15/16

## bar 37
- insert_note s1@5/8: + G#3/2
- delete_note s1@11/16: - G#3/2
- move s1@3/4: 3/4 -> 11/16
- move s1@11/16: 11/16 -> 3/4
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
