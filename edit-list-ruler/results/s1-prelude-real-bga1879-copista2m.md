# Edit list: s1-prelude / real-bga1879 (copista2m)

**PROVEN** · 11 edits · insert_note 2, pitch 1, duration 2, tie 2, chord 1, move 3

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | pass | pass |
| note_band | pass | pass |
| meter_fill | pass | pass |

## bar 6
- insert_note s1@9/16: + G3/2
- move s1@11/16: 11/16 -> 5/8

## bar 8
- insert_note s1@9/16: + B2/2
- move s1@11/16: 11/16 -> 5/8

## bar 22
- pitch s1@1/4: B3 -> A3
- move s1@3/8: 3/8 -> 5/16
- duration s1@3/8: 2 -> 4
- tie s1@3/8: None -> start
- tie s1@1/2: None -> stop

## bar 42
- chord s1@0: False -> True
- duration s1@0: 16 -> 32
