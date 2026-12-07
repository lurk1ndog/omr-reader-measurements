# Edit list: wtc1-prelude1 / scan (copista28m)

**PROVEN** · 124 edits · merge_bar 2, insert_note 26, delete_note 24, rest 31, pitch 1, duration 6, tie 9, chord 1, move 24

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [37] | pass |
| bar_lengths | FAIL [31, 33, 34, 'count'] | pass |
| note_band | FAIL [32, 33, 35, 'count'] | pass |
| meter_fill | FAIL [31, 33, 34] | pass |

## bar 1
- rest s1@1/2: - rest/2
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 2
- rest s1@0: - rest/2
- rest s1@7/16: - rest/2
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 4
- rest s1@0: - rest/2
- insert_note s1@3/8: + C5/2
- rest s1@7/16: - rest/2
- move s1@1/2: 1/2 -> 7/16
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 5
- rest s1@0: - rest/2
- rest s1@7/16: - rest/2
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 6
- move s1@0: 0 -> 1/2
- duration s1@1/2: 2 -> 4
- rest s1@17/16: - rest/2
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 12
- insert_note s1@7/16: + C#5/2
- move s1@9/16: 9/16 -> 1/2

## bar 17
- rest s1@1/2: + rest/4
- move s1@3/4: 3/4 -> 5/8

## bar 18
- rest s1@1/2: + rest/4
- move s1@3/4: 3/4 -> 5/8

## bar 21
- rest s1@1/2: + rest/4
- move s1@3/4: 3/4 -> 5/8

## bar 24
- rest s1@1/2: + rest/4
- move s1@3/4: 3/4 -> 5/8

## bar 31
- merge_bar: bar 31 + bar 32
- rest s1@0: + rest/4
- insert_note s1@1/8: + G3/2
- insert_note s1@3/16: + B3/2
- insert_note s1@1/4: + F4/2
- insert_note s1@5/16: + G3/2
- insert_note s1@3/8: + B3/2
- insert_note s1@7/16: + F4/2
- rest s1@1/2: + rest/4
- insert_note s1@5/8: + G3/2
- insert_note s1@11/16: + B3/2
- insert_note s1@3/4: + F4/2
- insert_note s1@13/16: + G3/2
- insert_note s1@7/8: + B3/2
- insert_note s1@15/16: + F4/2
- duration s2@0: 4 -> 2
- move s2@1/8: 1/8 -> 1/16
- delete_note s2@1/4: - B1/2
- pitch s2@1/4: D2 -> D3
- duration s2@1/4: 2 -> 8
- tie s2@1/4: None -> stop
- move s2@1/16: 1/16 -> 1/2
- delete_note s2@1/2: - A2/2
- move s2@1/2: 1/2 -> 9/16
- duration s2@9/16: 8 -> 6
- tie s2@9/16: stop -> start
- delete_note s2@3/4: - B1/2
- delete_note s2@3/4: - D2/2
- delete_note s2@3/4: - A2/2
- rest s2@3/4: - rest/4
- rest s2@3/4: - rest/2
- delete_note s2@15/16: - B1/2
- delete_note s2@15/16: - D2/2
- delete_note s2@15/16: - A2/2
- delete_note s2@15/16: - B1/2
- delete_note s2@15/16: - D2/2
- rest s2@15/16: - rest/2
- delete_note s2@1: - D3/8
- duration s2@3/4: 6 -> 8
- tie s2@3/4: None -> stop
- delete_note s2@19/16: - A2/2

## bar 32
- merge_bar: bar 32 + bar 33
- rest s1@0: + rest/4
- insert_note s1@1/8: + G3/2
- insert_note s1@3/16: + Bb3/2
- insert_note s1@1/4: + E4/2
- insert_note s1@5/16: + G3/2
- insert_note s1@3/8: + Bb3/2
- insert_note s1@7/16: + E4/2
- rest s1@1/2: + rest/4
- insert_note s1@5/8: + G3/2
- insert_note s1@11/16: + Bb3/2
- insert_note s1@3/4: + E4/2
- insert_note s1@13/16: + G3/2
- insert_note s1@7/8: + Bb3/2
- insert_note s1@15/16: + E4/2
- duration s2@0: 4 -> 2
- rest s2@1/8: - rest/30
- delete_note s2@3/16: - B1/2
- delete_note s2@3/16: - Db2/2
- delete_note s2@3/16: - G2/2
- delete_note s2@3/16: - B1/2
- delete_note s2@3/16: - Db2/2
- delete_note s2@3/16: - G2/2
- rest s2@3/16: - rest/4
- rest s2@3/16: - rest/2
- delete_note s2@3/8: - B1/2
- delete_note s2@3/8: - Db2/2
- delete_note s2@3/8: - Gb2/2
- delete_note s2@3/8: - B1/2
- delete_note s2@3/8: - Db2/2
- delete_note s2@3/8: - G2/2
- move s2@0: 0 -> 1/16
- tie s2@1/16: None -> start
- move s2@5/4: 5/4 -> 1/4
- tie s2@1/4: None -> stop
- move s2@1/8: 1/8 -> 1/2
- move s2@5/8: 5/8 -> 9/16
- tie s2@9/16: None -> start
- move s2@1: 1 -> 3/4
- tie s2@3/4: None -> stop

## bar 33
- tie s2@1/4: both -> start

## bar 34
- tie s2@1/4: both -> start

## bar 35
- chord s2@0: True -> False
