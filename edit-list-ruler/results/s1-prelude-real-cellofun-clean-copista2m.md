# Edit list: s1-prelude / real-cellofun-clean (copista2m)

**PROVEN** · 13 edits · merge_bar 1, delete_note 3, rest 2, pitch 1, accidental 1, duration 3, tie 1, move 1

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [43] | pass |
| bar_lengths | FAIL ['count'] | pass |
| note_band | FAIL [33, 34, 42, 'count'] | pass |
| meter_fill | pass | pass |

## bar 33
- merge_bar: bar 33 + bar 34
- rest s1@1/2: - rest/16
- rest s1@1: - rest/16

## bar 37
- pitch s1@7/8: A3 -> B3
- accidental s1@7/8: 1 -> -1

## bar 42
- duration s1@0: 4 -> 32
- duration s1@0: 2 -> 32
- move s1@1: 1 -> 0
- duration s1@0: 4 -> 32
- tie s1@0: start -> None
- delete_note s1@1: - B3/4 tie=start
- delete_note s1@1: - B3/24 tie=stop
- delete_note s1@1: - G4/24 chord tie=stop
