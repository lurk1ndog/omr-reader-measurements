# Edit list: s1-prelude / real-cellofun-clean (homr)

**PROVEN** · 18 edits · merge_bar 1, insert_note 2, delete_note 3, pitch 1, accidental 5, duration 3, tie 2, move 1

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [43] | pass |
| bar_lengths | FAIL [24, 33, 34, 'count'] | pass |
| note_band | FAIL [33, 34, 42, 'count'] | pass |
| meter_fill | FAIL [24, 33, 34] | pass |

## bar 22
- tie s1@3/8: None -> start
- tie s1@1/2: None -> stop

## bar 24
- accidental s1@5/16: 1 -> 0
- accidental s1@7/16: 1 -> 0
- accidental s1@1/2: 1 -> 0
- insert_note s1@7/8: + B2/2
- insert_note s1@15/16: + C3/2

## bar 33
- merge_bar: bar 33 + bar 34

## bar 37
- pitch s1@7/8: A3 -> B3
- accidental s1@7/8: 1 -> -1

## bar 38
- accidental s1@5/8: -1 -> 0

## bar 42
- duration s1@0: 4 -> 32
- duration s1@0: 4 -> 32
- move s1@1: 1 -> 0
- duration s1@0: 4 -> 32
- delete_note s1@1: - B3/4
- delete_note s1@1: - B3/24
- delete_note s1@1: - G4/24 chord
