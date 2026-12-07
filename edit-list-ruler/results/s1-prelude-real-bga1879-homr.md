# Edit list: s1-prelude / real-bga1879 (homr)

**PROVEN** · 10 edits · insert_note 2, pitch 1, duration 2, tie 2, chord 1, move 2

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [36, 42] | pass |
| note_band | pass | pass |
| meter_fill | FAIL [36] | pass |

## bar 22
- pitch s1@1/4: B3 -> A3
- tie s1@3/8: None -> start
- tie s1@1/2: None -> stop

## bar 36
- insert_note s1@5/16: + A3/2

## bar 42
- insert_note s1@0: + G2/32
- chord s1@1: False -> True
- move s1@1: 1 -> 0
- duration s1@0: 16 -> 32
- move s1@1: 1 -> 0
- duration s1@0: 16 -> 32
