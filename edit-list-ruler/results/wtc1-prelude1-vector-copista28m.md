# Edit list: wtc1-prelude1 / vector (copista28m)

**PROVEN** · 47 edits · insert_note 1, rest 20, duration 2, tie 6, chord 1, clef 3, move 14

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [3, 34] | pass |
| note_band | pass | pass |
| meter_fill | FAIL [3, 34] | pass |

## bar 1
- rest s1@0: - rest/2
- rest s1@7/16: - rest/2
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 2
- rest s1@0: - rest/2
- rest s1@7/16: - rest/2
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 3
- move s2@1/16: 1/16 -> 0

## bar 4
- rest s1@0: - rest/2
- rest s1@7/16: - rest/2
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
- rest s1@0: - rest/2
- rest s1@7/16: - rest/2
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2

## bar 12
- insert_note s1@7/16: + C#5/2
- move s1@9/16: 9/16 -> 1/2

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
- tie s2@1/16: None -> start
- move s2@1/2: 1/2 -> 1/4
- duration s2@1/4: 16 -> 8
- tie s2@1/4: None -> start
- move s2@1: 1 -> 1/2
- duration s2@1/2: 8 -> 16
- tie s2@1/2: None -> stop

## bar 35
- chord s2@0: True -> False
