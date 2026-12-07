# Edit list: wtc1-prelude1 / cam1 (copista2m)

**PROVEN** · 50 edits · merge_bar 2, insert_note 3, delete_note 1, rest 15, duration 1, tie 2, clef 3, move 23

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [37] | pass |
| bar_lengths | FAIL [2, 4, 5, 6, 11, 17, 31, 34, 'count'] | pass |
| note_band | FAIL [31, 34, 35, 'count'] | pass |
| meter_fill | FAIL [2, 4, 5, 6, 11, 17, 31, 34] | pass |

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
- rest s1@5/8: - rest/2
- move s1@11/16: 11/16 -> 5/8
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 6
- rest s1@0: - rest/2
- rest s1@5/8: - rest/2
- move s1@11/16: 11/16 -> 5/8
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 11
- insert_note s1@5/16: + D4/2
- move s1@7/16: 7/16 -> 3/8
- move s2@1/16: 1/16 -> 0

## bar 12
- insert_note s1@7/16: + C#5/2
- move s1@9/16: 9/16 -> 1/2

## bar 14
- insert_note s1@7/16: + B4/2
- move s1@9/16: 9/16 -> 1/2

## bar 17
- delete_note s2@1/4: - G3/6

## bar 31
- merge_bar: bar 31 + bar 32
- move s1@1: 1 -> 0
- move s2@1: 1 -> 0
- move s2@1: 1 -> 0

## bar 32
- clef s1@0: bass -> treble

## bar 33
- merge_bar: bar 33 + bar 34
- move s1@1: 1 -> 0
- clef s1@0: treble -> bass
- move s2@1: 1 -> 0
- move s2@1: 1 -> 0
- tie s2@1/4: both -> start

## bar 34
- clef s1@0: bass -> treble
- tie s2@1/4: both -> start

## bar 35
- move s2@1/4: 1/4 -> 0
- duration s2@0: 24 -> 32
