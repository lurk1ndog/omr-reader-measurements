# Edit list: wtc1-prelude1 / jpeg60 (copista2m)

**PROVEN** · 33 edits · delete_note 1, rest 13, tie 5, chord 1, clef 3, move 10

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [4, 5, 6] | pass |
| note_band | pass | pass |
| meter_fill | FAIL [4, 5, 6] | pass |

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

## bar 18
- tie s2@1/16: None -> start
- tie s2@1/4: None -> stop

## bar 20
- rest s1@1/2: + rest/4
- move s1@3/4: 3/4 -> 5/8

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
- delete_note s2@0: - G1/32
