# Edit list: s1-prelude / real-becker (copista28m)

**PROVEN** · 13 edits · insert_note 2, delete_note 4, accidental 1, chord 3, move 3

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [42] | pass |
| note_band | pass | pass |
| meter_fill | FAIL [42] | pass |

## bar 11
- accidental s1@7/8: 0 -> 1

## bar 28
- insert_note s1@9/16: + D3/2
- move s1@11/16: 11/16 -> 5/8

## bar 40
- chord s1@1/4: True -> False
- delete_note s1@1/4: - B#3/2
- delete_note s1@5/16: - C#4/2 chord
- chord s1@3/8: True -> False
- delete_note s1@3/8: - D4/2

## bar 42
- insert_note s1@0: + G2/32
- chord s1@1: False -> True
- move s1@1: 1 -> 0
- move s1@1: 1 -> 0
- delete_note s1@2: - G2/32
