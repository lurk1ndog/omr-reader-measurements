# Edit list: s1-prelude / real-cellofun-edited (homr)

**PROVEN** · 13 edits · merge_bar 1, delete_note 3, pitch 1, accidental 2, duration 3, tie 2, move 1

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [43] | pass |
| bar_lengths | FAIL [33, 34, 'count'] | pass |
| note_band | FAIL [33, 34, 42, 'count'] | pass |
| meter_fill | FAIL [33, 34] | pass |

## bar 22
- tie s1@3/8: None -> start
- tie s1@1/2: None -> stop

## bar 33
- merge_bar: bar 33 + bar 34

## bar 37
- accidental s1@1/4: 1 -> 0
- pitch s1@7/8: A3 -> B3
- accidental s1@7/8: 1 -> -1

## bar 42
- duration s1@0: 4 -> 32
- duration s1@0: 4 -> 32
- move s1@1: 1 -> 0
- duration s1@0: 4 -> 32
- delete_note s1@1: - B3/4
- delete_note s1@1: - B3/24
- delete_note s1@1: - G4/24 chord
