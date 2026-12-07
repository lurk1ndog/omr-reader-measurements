# Edit list: s1-prelude / real-klengel (copista28m)

**PROVEN** · 37 edits · merge_bar 2, insert_note 5, delete_note 16, rest 2, pitch 3, accidental 1, duration 2, grace 1, move 5

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [44] | pass |
| bar_lengths | FAIL ['count'] | pass |
| note_band | FAIL [40, 41, 42, 'count'] | pass |
| meter_fill | pass | pass |

## bar 4
- insert_note s1@1/16: + G3/2
- move s1@3/16: 3/16 -> 1/8

## bar 6
- insert_note s1@1/16: + G3/2
- move s1@3/16: 3/16 -> 1/8
- insert_note s1@9/16: + G3/2
- move s1@11/16: 11/16 -> 5/8

## bar 15
- duration s1@0: 4/3 -> 2
- insert_note s1@1/16: + C3/2
- move s1@5/24: 5/24 -> 1/8

## bar 20
- merge_bar: bar 20 + bar 21
- delete_note s1@1: - F4/4/3
- delete_note s1@1: - A3/4/3
- delete_note s1@1: - B4/4/3
- delete_note s1@1: - D5/2
- delete_note s1@1: - F5/2
- delete_note s1@1: - G5/2
- delete_note s1@1: - A#5/2
- delete_note s1@1: - B5/4 tie=start
- delete_note s1@1: - B5/2 tie=stop
- delete_note s1@1: - F4/2
- delete_note s1@1: - G4/2
- delete_note s1@1: - A4/2
- delete_note s1@1: - B4/2
- delete_note s1@1: - C5/2
- delete_note s1@1: - D5/2
- delete_note s1@1: - E5/2

## bar 22
- pitch s1@1/4: B3 -> A3

## bar 24
- accidental s1@1/4: -1 -> 0

## bar 27
- pitch s1@1/4: E3 -> G3
- pitch s1@5/16: D3 -> E3

## bar 39
- merge_bar: bar 39 + bar 40
- rest s1@1/2: - rest/16
- insert_note s1@5/8: + D3/2
- move s1@3/4: 3/4 -> 11/16
- rest s1@1: - rest/16

## bar 42
- grace s1@0: True -> False
- duration s1@0: 4 -> 32
