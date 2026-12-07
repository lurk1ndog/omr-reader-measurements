# Edit list: s1-prelude / real-klengel (copista2m)

**PROVEN** · 45 edits · merge_bar 1, insert_note 2, delete_note 16, rest 2, pitch 2, accidental 1, duration 5, tie 2, chord 1, grace 1, move 12

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [43] | pass |
| bar_lengths | FAIL [22, 'count'] | pass |
| note_band | FAIL [22, 39, 40, 42, 'count'] | pass |
| meter_fill | FAIL [22] | pass |

## bar 15
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 2
- move s1@1/6: 1/6 -> 1/8

## bar 22
- chord s1@0: True -> False
- move s1@0: 0 -> 1/16
- delete_note s1@1/8: - C2/2
- delete_note s1@3/16: - A2/2
- delete_note s1@3/16: - D3/2
- delete_note s1@1/4: - F#3/2
- delete_note s1@5/16: - B3/2
- delete_note s1@5/16: - B3/2
- delete_note s1@5/16: - C#4/2
- delete_note s1@3/8: - D4/4 tie=start
- delete_note s1@3/8: - D4/4 tie=both
- duration s1@3/8: 2 -> 4
- tie s1@3/8: stop -> start
- move s1@19/16: 19/16 -> 1/2
- tie s1@1/2: None -> stop
- delete_note s1@9/16: - A2/2
- move s1@3/4: 3/4 -> 9/16
- delete_note s1@5/8: - B2/2
- move s1@13/16: 13/16 -> 5/8
- delete_note s1@11/16: - C3/2
- move s1@7/8: 7/8 -> 11/16
- delete_note s1@3/4: - D3/2
- move s1@15/16: 15/16 -> 3/4
- delete_note s1@13/16: - E3/2
- move s1@1: 1 -> 13/16
- delete_note s1@7/8: - F#3/2
- move s1@17/16: 17/16 -> 7/8
- delete_note s1@15/16: - G3/2
- move s1@9/8: 9/8 -> 15/16

## bar 24
- accidental s1@1/4: -1 -> 0

## bar 27
- pitch s1@1/4: E3 -> G3
- pitch s1@5/16: D3 -> E3

## bar 28
- duration s1@1/2: 4/3 -> 2
- insert_note s1@9/16: + D3/2
- move s1@17/24: 17/24 -> 5/8

## bar 38
- insert_note s1@7/16: + D3/2
- move s1@9/16: 9/16 -> 1/2

## bar 39
- merge_bar: bar 39 + bar 40
- rest s1@1/2: - rest/16
- rest s1@1: - rest/16

## bar 42
- grace s1@0: True -> False
- duration s1@0: 2 -> 32
