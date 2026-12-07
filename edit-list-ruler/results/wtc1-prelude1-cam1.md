# Edit list: wtc1-prelude1 / cam1 (audiveris)

**PROVEN** · 169 edits · insert_note 57, delete_note 5, rest 18, pitch 16, duration 20, tie 8, chord 2, clef 3, move 40

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [1, 2, 4, 5, 6, 19, 25, 26, 28, 29] | pass |
| note_band | FAIL [1, 2, 4, 5, 6] | pass |
| meter_fill | FAIL [1, 2, 4, 5, 6, 19, 25, 26, 28, 29] | pass |

## bar 1
- insert_note s1@1/8: + G4/2
- insert_note s1@3/16: + C5/2
- insert_note s1@1/4: + E5/2
- insert_note s1@5/16: + G4/2
- insert_note s1@3/8: + C5/2
- insert_note s1@7/16: + E5/2
- move s1@0: 0 -> 1/2
- duration s1@1/2: 2 -> 4
- insert_note s1@5/8: + G4/2
- insert_note s1@11/16: + C5/2
- rest s1@1: - rest/2
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- move s2@1/2: 1/2 -> 1/16
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2
- insert_note s2@9/16: + E4/6 tie=start
- insert_note s2@3/4: + E4/8 tie=stop

## bar 2
- duration s1@0: 2 -> 4
- insert_note s1@1/8: + A4/2
- insert_note s1@3/16: + D5/2
- insert_note s1@1/4: + F5/2
- insert_note s1@5/16: + A4/2
- insert_note s1@3/8: + D5/2
- insert_note s1@7/16: + F5/2
- move s1@15/16: 15/16 -> 1/2
- insert_note s1@5/8: + A4/2
- insert_note s1@11/16: + D5/2
- move s1@13/16: 13/16 -> 3/4
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- move s2@1/2: 1/2 -> 1/16
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2
- insert_note s2@9/16: + D4/6 tie=start
- insert_note s2@3/4: + D4/8 tie=stop

## bar 4
- insert_note s1@1/8: + G4/2
- insert_note s1@3/16: + C5/2
- insert_note s1@1/4: + E5/2
- insert_note s1@5/16: + G4/2
- insert_note s1@3/8: + C5/2
- insert_note s1@7/16: + E5/2
- move s1@0: 0 -> 1/2
- duration s1@1/2: 2 -> 4
- insert_note s1@5/8: + G4/2
- insert_note s1@11/16: + C5/2
- rest s1@1: - rest/2
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- move s2@1/2: 1/2 -> 1/16
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2
- insert_note s2@9/16: + E4/6 tie=start
- insert_note s2@3/4: + E4/8 tie=stop

## bar 5
- insert_note s1@1/8: + A4/2
- insert_note s1@3/16: + E5/2
- insert_note s1@1/4: + A5/2
- insert_note s1@5/16: + A4/2
- insert_note s1@3/8: + E5/2
- insert_note s1@7/16: + A5/2
- move s1@0: 0 -> 1/2
- duration s1@1/2: 2 -> 4
- insert_note s1@5/8: + A4/2
- insert_note s1@11/16: + E5/2
- rest s1@1: - rest/2
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- move s2@1/2: 1/2 -> 1/16
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2
- insert_note s2@9/16: + E4/6 tie=start
- insert_note s2@3/4: + E4/8 tie=stop

## bar 6
- insert_note s1@1/8: + F#4/2
- insert_note s1@3/16: + A4/2
- insert_note s1@1/4: + D5/2
- insert_note s1@5/16: + F#4/2
- insert_note s1@3/8: + A4/2
- insert_note s1@7/16: + D5/2
- move s1@0: 0 -> 1/2
- duration s1@1/2: 2 -> 4
- insert_note s1@5/8: + F#4/2
- insert_note s1@11/16: + A4/2
- rest s1@1: - rest/4
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- move s2@1/2: 1/2 -> 1/16
- rest s2@1/2: + rest/2
- move s2@9/16: 9/16 -> 1/2
- insert_note s2@9/16: + D4/6 tie=start
- insert_note s2@3/4: + D4/8 tie=stop

## bar 9
- duration s1@1/8: 8 -> 2
- insert_note s1@3/16: + G4/2
- delete_note s1@1/4: - G4/8
- delete_note s1@1/4: - E5/8 chord
- duration s1@5/8: 8 -> 2
- move s1@1/4: 1/4 -> 11/16
- duration s1@11/16: 8 -> 2

## bar 11
- duration s1@1/8: 8 -> 2
- insert_note s1@3/16: + G4/2
- delete_note s1@1/4: - G4/8
- duration s1@5/8: 8 -> 2
- move s1@1/4: 1/4 -> 11/16
- duration s1@11/16: 8 -> 2

## bar 14
- rest s1@1/2: + rest/4
- insert_note s1@5/8: + D4/2
- insert_note s1@11/16: + F4/2

## bar 16
- move s1@11/16: 11/16 -> 3/4
- move s2@1/2: 1/2 -> 9/16

## bar 19
- move s1@3/16: 3/16 -> 1/4
- move s1@5/8: 5/8 -> 3/4
- duration s2@1/16: 4 -> 6
- move s2@7/16: 7/16 -> 1/2
- duration s2@9/16: 4 -> 6

## bar 25
- move s1@3/16: 3/16 -> 1/4
- move s1@5/8: 5/8 -> 3/4
- duration s2@1/16: 4 -> 6
- move s2@7/16: 7/16 -> 1/2
- duration s2@9/16: 4 -> 6

## bar 26
- rest s1@0: + rest/4
- rest s1@1/2: + rest/4
- insert_note s1@5/8: + G3/2
- insert_note s1@11/16: + C4/2
- move s1@7/8: 7/8 -> 3/4
- move s2@5/8: 5/8 -> 1/2

## bar 27
- rest s2@0: - rest/32
- tie s2@1/16: None -> start
- tie s2@1/4: None -> stop
- tie s2@9/16: None -> start
- tie s2@3/4: None -> stop

## bar 28
- move s1@3/16: 3/16 -> 1/4
- move s1@5/8: 5/8 -> 3/4
- duration s2@1/16: 4 -> 6
- move s2@7/16: 7/16 -> 1/2
- duration s2@9/16: 4 -> 6

## bar 29
- move s1@3/16: 3/16 -> 1/4
- move s1@5/8: 5/8 -> 3/4
- duration s2@1/16: 4 -> 6
- move s2@7/16: 7/16 -> 1/2
- duration s2@9/16: 4 -> 6

## bar 30
- move s1@5/16: 5/16 -> 1/4
- duration s2@1/16: 8 -> 6

## bar 32
- clef s1@0: bass -> treble

## bar 33
- clef s1@0: treble -> bass
- tie s2@1/16: None -> start
- tie s2@1/4: None -> start
- tie s2@1/2: None -> stop

## bar 34
- clef s1@0: bass -> treble
- insert_note s1@1/8: + G4/2
- pitch s1@3/16: B2 -> B4
- pitch s1@1/4: D3 -> D5
- pitch s1@5/16: F3 -> F5
- pitch s1@3/8: A3 -> D5
- pitch s1@7/16: F3 -> B4
- pitch s1@1/2: D3 -> D5
- pitch s1@9/16: F3 -> B4
- pitch s1@5/8: D3 -> G4
- pitch s1@11/16: B2 -> B4
- pitch s1@3/4: D3 -> D4
- pitch s1@13/16: F2 -> F4
- delete_note s1@7/8: - A2/2
- pitch s1@7/8: G2 -> E4
- pitch s1@15/16: F2 -> D4
- tie s2@1/4: both -> start

## bar 35
- pitch s1@0: A2 -> E4
- chord s1@0: True -> False
- pitch s1@0: B2 -> G4
- pitch s1@0: E3 -> C5
- delete_note s1@0: - G2/32
- chord s2@0: True -> False
