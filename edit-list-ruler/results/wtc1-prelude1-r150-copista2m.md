# Edit list: wtc1-prelude1 / r150 (copista2m)

**PROVEN** · 52 edits · insert_note 2, delete_note 3, rest 17, duration 2, tie 7, chord 3, clef 3, move 15

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [1, 2, 5, 11, 12, 30, 35] | pass |
| note_band | FAIL [35] | pass |
| meter_fill | FAIL [1, 2, 5, 11, 12, 30, 35] | pass |

## bar 1
- move s1@0: 0 -> 1/2
- duration s1@1/2: 2 -> 4
- rest s1@1/2: - rest/2
- rest s1@1/2: - rest/4
- move s1@1/2: 1/2 -> 5/8
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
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

## bar 5
- rest s1@0: - rest/2
- rest s1@5/8: - rest/2
- move s1@11/16: 11/16 -> 5/8
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 6
- rest s1@0: - rest/2
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0

## bar 11
- move s2@1/16: 1/16 -> 0

## bar 12
- move s2@1/16: 1/16 -> 0

## bar 14
- tie s2@9/16: None -> start
- tie s2@3/4: None -> stop

## bar 15
- insert_note s1@7/16: + C5/2
- move s1@9/16: 9/16 -> 1/2

## bar 30
- tie s2@1/16: None -> start
- delete_note s2@1/4: - E3/6
- tie s2@1/4: None -> stop

## bar 32
- clef s1@0: bass -> treble

## bar 33
- clef s1@0: treble -> bass
- tie s2@1/4: both -> start

## bar 34
- clef s1@0: bass -> treble
- tie s2@1/4: stop -> start
- tie s2@1/2: None -> stop

## bar 35
- insert_note s1@0: + E4/32
- chord s1@0: False -> True
- chord s1@1: False -> True
- move s1@1: 1 -> 0
- rest s1@1: - rest/2
- delete_note s1@1: - E4/32
- rest s2@0: - rest/8
- rest s2@0: - rest/8
- delete_note s2@0: - A1/32
- chord s2@0: True -> False
- duration s2@0: 24 -> 32
