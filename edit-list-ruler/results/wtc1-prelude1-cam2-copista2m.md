# Edit list: wtc1-prelude1 / cam2 (copista2m)

**PROVEN** · 56 edits · insert_note 1, delete_note 1, rest 24, tie 7, chord 1, clef 3, move 19

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [1, 2, 4, 5, 6, 35] | pass |
| note_band | FAIL [35] | pass |
| meter_fill | FAIL [1, 2, 4, 5, 6, 35] | pass |

## bar 1
- rest s1@0: - rest/2
- rest s1@5/8: - rest/2
- move s1@11/16: 11/16 -> 5/8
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
- rest s1@0: - rest/2
- rest s1@5/8: - rest/2
- move s1@11/16: 11/16 -> 5/8
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 8
- rest s1@1/2: + rest/4
- move s1@3/4: 3/4 -> 5/8

## bar 9
- rest s1@1/2: + rest/4
- move s1@3/4: 3/4 -> 5/8

## bar 10
- tie s2@1/16: None -> start
- tie s2@1/4: None -> stop

## bar 12
- insert_note s1@7/16: + C#5/2
- move s1@9/16: 9/16 -> 1/2

## bar 13
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 30
- tie s2@9/16: None -> start
- tie s2@3/4: None -> stop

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
- chord s2@0: True -> False
- rest s2@0: - rest/2
- delete_note s2@0: - A1/32
