# Edit list: wtc1-prelude1 / cam2 (audiveris)

**PROVEN** · 352 edits · merge_bar 1, split_bar 1, insert_note 78, delete_note 42, rest 34, pitch 20, duration 53, tie 36, chord 3, clef 3, move 81

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [1, 2, 4, 5, 6, 7, 9, 10, 11, 14, 15, 18] | pass |
| note_band | FAIL [1, 2, 4, 5, 6, 27, 31] | pass |
| meter_fill | FAIL [1, 2, 4, 5, 6, 7, 9, 10, 11, 14, 15, 18] | pass |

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
- insert_note s1@1/8: + A4/2
- insert_note s1@3/16: + D5/2
- move s1@11/16: 11/16 -> 1/4
- move s1@0: 0 -> 1/2
- duration s1@1/2: 2 -> 4
- insert_note s1@5/8: + A4/2
- insert_note s1@11/16: + D5/2
- move s1@9/8: 9/8 -> 3/4
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- move s2@0: 0 -> 1/16
- rest s2@1/2: + rest/2
- insert_note s2@1/2: + C4/16
- delete_note s2@1: - C4/16

## bar 3
- rest s1@0: + rest/4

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
- move s1@11/16: 11/16 -> 1/4
- move s1@0: 0 -> 1/2
- duration s1@1/2: 2 -> 4
- insert_note s1@5/8: + A4/2
- insert_note s1@11/16: + E5/2
- move s1@9/8: 9/8 -> 3/4
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- move s2@0: 0 -> 1/16
- rest s2@1/2: + rest/2
- insert_note s2@1/2: + C4/16
- delete_note s2@1: - C4/16

## bar 6
- duration s1@0: 2 -> 4
- insert_note s1@1/8: + F#4/2
- insert_note s1@3/16: + A4/2
- move s1@11/16: 11/16 -> 1/4
- rest s1@1/2: + rest/4
- insert_note s1@5/8: + F#4/2
- insert_note s1@11/16: + A4/2
- move s1@9/8: 9/8 -> 3/4
- rest s2@0: + rest/2
- move s2@1/16: 1/16 -> 0
- move s2@0: 0 -> 1/16
- rest s2@1/2: + rest/2
- insert_note s2@1/2: + C4/16
- delete_note s2@1: - C4/16

## bar 7
- rest s1@0: + rest/4
- rest s1@1/2: + rest/4
- insert_note s1@5/8: + G4/2
- insert_note s1@11/16: + D5/2
- move s1@7/8: 7/8 -> 3/4
- move s2@5/8: 5/8 -> 1/2

## bar 8
- duration s1@1/8: 8 -> 2
- insert_note s1@3/16: + G4/2
- delete_note s1@1/4: - G4/8
- delete_note s1@1/4: - E5/8 chord
- delete_note s1@1/4: - E5/8 chord
- duration s1@5/8: 8 -> 2
- move s1@1/4: 1/4 -> 11/16
- duration s1@11/16: 8 -> 2
- move s1@11/16: 11/16 -> 3/4
- move s2@1/2: 1/2 -> 9/16

## bar 9
- rest s1@0: + rest/4
- duration s1@1/8: 8 -> 2
- duration s1@3/16: 8 -> 2
- delete_note s1@3/16: - E5/8 chord
- duration s1@5/8: 8 -> 2
- duration s1@11/16: 8 -> 2
- delete_note s1@11/16: - E5/8 chord
- move s1@15/16: 15/16 -> 3/4
- duration s2@9/16: 12 -> 6

## bar 10
- duration s1@5/8: 8 -> 2
- insert_note s1@11/16: + F#4/2
- delete_note s1@3/4: - F#4/8
- delete_note s1@3/4: - E5/8 chord

## bar 11
- rest s1@0: + rest/4
- duration s1@1/8: 8 -> 2
- duration s1@3/16: 8 -> 2
- delete_note s1@3/16: - E5/8 chord
- duration s1@5/8: 8 -> 2
- duration s1@11/16: 8 -> 2
- delete_note s1@11/16: - E5/8 chord
- move s1@15/16: 15/16 -> 3/4
- duration s2@9/16: 12 -> 6

## bar 12
- rest s1@0: + rest/4
- duration s1@1/8: 8 -> 2
- duration s1@3/16: 8 -> 2
- delete_note s1@3/16: - E5/8 chord
- rest s1@1/2: + rest/4
- insert_note s1@5/8: + E4/2
- insert_note s1@11/16: + G4/2
- delete_note s2@0: - G3/16
- insert_note s2@1/2: + G3/16

## bar 13
- duration s1@1/8: 8 -> 2
- insert_note s1@3/16: + A4/2
- delete_note s1@1/4: - A4/8
- delete_note s1@1/4: - E5/8 chord
- delete_note s1@1/4: - E5/8 chord
- delete_note s1@1/4: - G5/8 chord
- delete_note s1@1/4: - G5/8 chord
- duration s1@5/8: 8 -> 2
- move s1@1/4: 1/4 -> 11/16
- duration s1@11/16: 8 -> 2

## bar 14
- duration s1@1/8: 8 -> 2
- insert_note s1@3/16: + F4/2
- delete_note s1@1/4: - F4/8
- delete_note s1@1/4: - E5/8 chord
- rest s1@1/2: + rest/4
- move s1@1/4: 1/4 -> 5/8
- duration s1@5/8: 8 -> 2
- delete_note s1@5/8: - F4/8
- delete_note s1@5/8: - E5/8 chord
- insert_note s1@11/16: + F4/2

## bar 15
- duration s1@1/8: 8 -> 2
- insert_note s1@3/16: + G4/2
- delete_note s1@1/4: - G4/8
- rest s1@1/2: + rest/4
- move s1@1/4: 1/4 -> 5/8
- duration s1@5/8: 8 -> 2
- delete_note s1@5/8: - G4/8
- insert_note s1@11/16: + G4/2

## bar 16
- rest s1@0: + rest/4
- delete_note s1@1/8: - A3/2
- delete_note s1@1/8: - C4/2
- rest s1@1/2: + rest/4
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + C4/2
- move s2@0: 0 -> 1/16
- move s2@1/16: 1/16 -> 1/4
- duration s2@1/4: 6 -> 8
- tie s2@1/4: start -> stop
- insert_note s2@1/2: + E3/16
- move s2@1/4: 1/4 -> 9/16
- duration s2@9/16: 8 -> 6
- tie s2@9/16: stop -> start
- move s2@1/2: 1/2 -> 3/4
- delete_note s2@1/2: - E3/16

## bar 18
- rest s1@0: + rest/4
- rest s1@1/2: + rest/4
- insert_note s1@5/8: + G3/2
- insert_note s1@11/16: + B3/2
- move s1@7/8: 7/8 -> 3/4
- move s2@5/8: 5/8 -> 1/2

## bar 19
- move s1@11/16: 11/16 -> 3/4
- duration s2@1/16: 8 -> 6
- tie s2@1/16: None -> start
- tie s2@1/4: None -> stop
- duration s2@9/16: 4 -> 6

## bar 22
- move s1@0: 0 -> 1/8
- delete_note s1@1/8: - A3/2
- move s1@1/8: 1/8 -> 3/8
- move s1@3/16: 3/16 -> 7/16
- delete_note s1@3/8: - C4/2
- rest s1@1/2: + rest/4
- move s1@3/8: 3/8 -> 3/4
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + C4/2
- move s1@3/4: 3/4 -> 15/16
- delete_note s2@0: - F#2/16
- duration s2@1/16: 4 -> 6
- tie s2@1/16: None -> start
- tie s2@1/4: None -> stop
- insert_note s2@1/2: + F#2/16
- duration s2@9/16: 4 -> 6
- tie s2@9/16: None -> start
- tie s2@3/4: None -> stop

## bar 25
- duration s2@1/16: 8 -> 6
- tie s2@1/16: None -> start
- tie s2@1/4: None -> stop
- duration s2@9/16: 8 -> 6
- tie s2@9/16: None -> start
- tie s2@3/4: None -> stop

## bar 26
- move s1@7/16: 7/16 -> 1/2
- duration s2@1/16: 12 -> 6
- tie s2@1/16: None -> start
- tie s2@1/4: None -> stop
- move s2@1/4: 1/4 -> 1/2
- move s2@7/16: 7/16 -> 1/2
- tie s2@9/16: None -> start
- tie s2@3/4: None -> stop

## bar 27
- move s1@3/4: 3/4 -> 0
- move s1@0: 0 -> 1/8
- insert_note s1@1/4: + F4/2
- insert_note s1@5/16: + G3/2
- insert_note s1@3/8: + B3/2
- move s1@1/2: 1/2 -> 7/16
- rest s1@1/2: + rest/4
- move s1@1/8: 1/8 -> 13/16
- move s1@3/16: 3/16 -> 7/8
- insert_note s1@15/16: + F4/2
- duration s2@1/16: 12 -> 6
- tie s2@1/16: None -> start
- move s2@1/2: 1/2 -> 1/4
- tie s2@1/4: None -> stop
- move s2@3/4: 3/4 -> 1/2
- insert_note s2@9/16: + D3/6 tie=start
- duration s2@3/4: 12 -> 8
- tie s2@3/4: None -> stop

## bar 28
- duration s1@1/8: 4 -> 2
- duration s1@3/16: 4 -> 2
- move s1@5/16: 5/16 -> 1/4
- duration s2@1/16: 8 -> 6
- tie s2@1/16: None -> start
- tie s2@1/4: None -> stop
- duration s2@9/16: 8 -> 6
- tie s2@9/16: None -> start
- tie s2@3/4: None -> stop

## bar 29
- delete_note s1@1/16: - C4/2
- delete_note s1@3/16: - G4/2
- move s1@5/16: 5/16 -> 0
- move s1@0: 0 -> 1/8
- insert_note s1@3/16: + C4/2
- move s1@0: 0 -> 1/4
- move s1@1/4: 1/4 -> 7/16
- rest s1@1/2: + rest/4
- move s1@5/8: 5/8 -> 13/16
- move s1@11/16: 11/16 -> 7/8
- insert_note s1@15/16: + G4/2
- duration s2@1/16: 8 -> 6
- tie s2@1/16: None -> start
- move s2@7/16: 7/16 -> 1/4
- tie s2@1/4: None -> stop
- move s2@11/16: 11/16 -> 1/2
- duration s2@9/16: 4 -> 6
- tie s2@9/16: None -> start
- move s2@7/8: 7/8 -> 3/4
- tie s2@3/4: None -> stop

## bar 30
- split_bar: bar 30 at 5/8
- rest s1@0: + rest/4
- insert_note s1@5/8: + G3/2
- insert_note s1@11/16: + C4/2
- insert_note s1@3/4: + F4/2
- insert_note s1@13/16: + G3/2
- insert_note s1@7/8: + C4/2
- insert_note s1@15/16: + F4/2
- insert_note s2@3/4: + D3/8 tie=stop

## bar 31
- merge_bar: bar 31 + bar 32
- move s1@1: 1 -> 0
- move s1@0: 0 -> 1/8
- pitch s1@3/16: C4 -> B3
- pitch s1@3/8: C4 -> B3
- move s1@31/16: 31/16 -> 1/2
- insert_note s1@5/8: + G3/2
- insert_note s1@11/16: + B3/2
- move s1@29/16: 29/16 -> 3/4
- rest s2@0: + rest/2
- insert_note s2@0: + G2/16
- move s2@3/16: 3/16 -> 1/16
- duration s2@1/16: 8 -> 6
- tie s2@1/16: stop -> start
- insert_note s2@1/4: + D3/8 tie=stop
- rest s2@1/2: + rest/2
- move s2@1: 1 -> 1/2
- move s2@1: 1 -> 9/16
- delete_note s2@1: - G2/16

## bar 32
- clef s1@0: bass -> treble
- move s1@3/16: 3/16 -> 1/4
- rest s1@1/2: + rest/4
- move s1@5/8: 5/8 -> 3/4
- pitch s2@0: C2 -> C3
- move s2@0: 0 -> 1/16
- duration s2@1/16: 16 -> 6
- tie s2@1/16: None -> start
- move s2@1/16: 1/16 -> 1/4
- duration s2@1/4: 4 -> 8
- tie s2@1/4: start -> stop
- move s2@3/4: 3/4 -> 1/2
- pitch s2@1/2: C3 -> C2
- duration s2@1/2: 8 -> 16
- tie s2@1/2: stop -> None
- move s2@13/16: 13/16 -> 9/16
- duration s2@9/16: 4 -> 6

## bar 33
- clef s1@0: treble -> bass
- chord s1@1/8: True -> False
- duration s1@1/8: 8 -> 2
- delete_note s1@1/8: - A2/8
- delete_note s1@-1/16: - A3/8
- insert_note s1@3/16: + A3/2
- delete_note s1@1/4: - D3/2
- move s1@3/16: 3/16 -> 5/8
- delete_note s1@5/8: - F3/2
- move s1@5/8: 5/8 -> 11/16
- move s1@11/16: 11/16 -> 3/4
- pitch s1@7/8: F2 -> F3
- duration s1@7/8: 16 -> 2
- insert_note s1@15/16: + D3/2
- insert_note s2@0: + C2/32
- duration s2@1/16: 4 -> 6
- tie s2@1/4: stop -> start
- tie s2@1/2: None -> stop
- delete_note s2@1/2: - E3/16 chord

## bar 34
- rest s1@0: + rest/4
- delete_note s1@1/8: - B2/2
- pitch s1@1/8: D3 -> G4
- clef s1@1/8: bass -> treble
- pitch s1@3/16: F3 -> B4
- pitch s1@1/4: A3 -> D5
- pitch s1@5/16: F3 -> F5
- pitch s1@3/8: D3 -> D5
- pitch s1@7/16: F3 -> B4
- pitch s1@1/2: D3 -> D5
- pitch s1@9/16: B2 -> B4
- delete_note s1@5/8: - D3/2
- pitch s1@5/8: F2 -> G4
- pitch s1@11/16: A2 -> B4
- pitch s1@3/4: G2 -> D4
- pitch s1@13/16: F2 -> F4
- insert_note s1@7/8: + E4/2
- insert_note s1@15/16: + D4/2
- tie s2@1/16: None -> start
- move s2@3/8: 3/8 -> 1/4
- tie s2@1/4: None -> start
- tie s2@1/2: None -> stop

## bar 35
- pitch s1@0: A2 -> E4
- chord s1@0: True -> False
- pitch s1@0: B2 -> G4
- pitch s1@0: E3 -> C5
- delete_note s1@0: - G2/32
- chord s2@0: True -> False
