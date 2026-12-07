# Edit list: wtc1-prelude1 / scan (copista2m)

**PROVEN** · 147 edits · merge_bar 4, split_bar 1, insert_note 37, delete_note 38, rest 32, duration 2, tie 1, chord 1, clef 1, move 30

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [38] | pass |
| bar_lengths | FAIL [1, 2, 4, 5, 10, 12, 31, 34, 35, 'count'] | pass |
| note_band | FAIL [31, 34, 35, 'count'] | pass |
| meter_fill | FAIL [1, 2, 4, 5, 10, 12, 31, 34, 35] | pass |

## bar 1
- rest s1@5/8: - rest/2
- move s1@11/16: 11/16 -> 5/8
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 2
- rest s1@0: - rest/2
- rest s1@5/8: - rest/2
- move s1@11/16: 11/16 -> 5/8
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 4
- rest s1@0: - rest/2
- rest s1@5/8: - rest/2
- move s1@11/16: 11/16 -> 5/8
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 5
- rest s1@0: - rest/2
- rest s1@5/8: - rest/2
- move s1@11/16: 11/16 -> 5/8
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 6
- move s1@0: 0 -> 1/2
- duration s1@1/2: 2 -> 4
- rest s1@1/2: - rest/2
- move s1@9/16: 9/16 -> 5/8
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 10
- insert_note s1@1/8: + D4/2
- move s1@1/4: 1/4 -> 3/16
- delete_note s2@1/4: - B3/6

## bar 11
- rest s1@1/2: + rest/4
- move s1@3/4: 3/4 -> 5/8

## bar 12
- rest s1@0: - rest/2
- rest s1@5/8: - rest/2
- move s1@11/16: 11/16 -> 5/8
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 14
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0

## bar 18
- rest s1@1/2: + rest/4
- move s1@3/4: 3/4 -> 5/8

## bar 31
- merge_bar: bar 31 + bar 32
- move s1@1: 1 -> 0
- move s2@1: 1 -> 0
- move s2@1: 1 -> 0

## bar 32
- clef s1@0: bass -> treble

## bar 33
- rest s1@0: + rest/4
- insert_note s1@1/8: + F3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@1/4: + C4/2
- insert_note s1@5/16: + F4/2
- insert_note s1@3/8: + C4/2
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + C4/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + F3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + F3/2
- insert_note s1@13/16: + D3/2
- insert_note s1@7/8: + F3/2
- insert_note s1@15/16: + D3/2
- rest s2@0: + rest/2
- insert_note s2@0: + C2/32
- insert_note s2@1/16: + C3/6 tie=start
- insert_note s2@1/4: + C3/8 tie=start
- insert_note s2@1/2: + C3/16 tie=stop

## bar 34
- rest s1@0: + rest/4
- insert_note s1@1/8: + G4/2
- insert_note s1@3/16: + B4/2
- insert_note s1@1/4: + D5/2
- insert_note s1@5/16: + F5/2
- insert_note s1@3/8: + D5/2
- insert_note s1@7/16: + B4/2
- insert_note s1@1/2: + D5/2
- insert_note s1@9/16: + B4/2
- insert_note s1@5/8: + G4/2
- insert_note s1@11/16: + B4/2
- insert_note s1@3/4: + D4/2
- insert_note s1@13/16: + F4/2
- insert_note s1@7/8: + E4/2
- insert_note s1@15/16: + D4/2
- rest s2@0: + rest/2
- insert_note s2@0: + C2/32
- insert_note s2@1/16: + B2/6 tie=start
- insert_note s2@1/4: + B2/8 tie=start
- insert_note s2@1/2: + B2/16 tie=stop

## bar 35
- split_bar: bar 35 at 0
- merge_bar: bar 35 + bar 36
- merge_bar: bar 35 + bar 36
- merge_bar: bar 35 + bar 36
- move s1@1: 1 -> 0
- delete_note s1@1/8: - F3/2
- delete_note s1@1/8: - A3/2
- delete_note s1@1/8: - C4/2
- delete_note s1@1/8: - F4/2
- delete_note s1@1/8: - C4/2
- delete_note s1@1/8: - A3/2
- delete_note s1@1/8: - C4/2
- delete_note s1@1/8: - A3/2
- delete_note s1@1/8: - F3/2
- delete_note s1@1/8: - A3/2
- delete_note s1@1/8: - F3/2
- delete_note s1@1/8: - D3/2
- delete_note s1@1/8: - F3/2
- delete_note s1@1/8: - D3/2
- rest s1@1/8: - rest/4
- rest s1@1/8: - rest/4
- delete_note s1@1/8: - D4/2
- delete_note s1@1/8: - D4/2
- delete_note s1@1/8: - E4/2
- delete_note s1@1/8: - F4/2
- delete_note s1@1/8: - G4/2
- delete_note s1@1/8: - G4/2
- delete_note s1@1/8: - B4/2
- delete_note s1@1/8: - B4/2
- delete_note s1@1/8: - B4/2
- delete_note s1@1/8: - B4/2
- delete_note s1@1/8: - D5/2
- delete_note s1@1/8: - D5/2
- delete_note s1@1/8: - D5/2
- delete_note s1@1/8: - F5/2
- move s1@1/8: 1/8 -> 0
- move s1@1/8: 1/8 -> 0
- chord s2@1: True -> False
- move s2@1: 1 -> 0
- rest s2@1: - rest/2
- rest s2@1: - rest/2
- delete_note s2@1: - A1/32
- delete_note s2@1: - C2/32
- delete_note s2@1: - C2/32
- delete_note s2@1: - B2/6 tie=start
- delete_note s2@15/16: - B2/8 tie=both
- delete_note s2@3/4: - C3/32
- delete_note s2@-1/16: - B2/16 tie=stop
- delete_note s2@-1/16: - C3/8 tie=both
- delete_note s2@0: - C3/6 tie=start
- move s2@-1/16: -1/16 -> 0
- duration s2@0: 16 -> 32
- tie s2@0: stop -> None
