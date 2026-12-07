# Edit list: egmont / r300 (copista2m)

**PROVEN** · 4466 edits · merge_bar 3, split_bar 2, insert_note 505, delete_note 33, rest 1521, pitch 62, accidental 106, duration 128, tie 1459, chord 17, clef 9, move 536, time_signature 85

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [348] | pass |
| bar_lengths | FAIL [1, 9, 15, 16, 17, 18, 19, 20, 32, 33, 34, 35] | pass |
| note_band | FAIL [2, 3, 4, 5, 6, 7, 8, 12, 13, 25, 26, 27] | pass |
| meter_fill | FAIL [1, 9, 15, 16, 17, 18, 19, 20, 32, 33, 34, 35] | FAIL [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12] |

## bar 1
- accidental s7@0: -1 -> 0
- accidental s7@3/2: -1 -> 0
- chord s7@3/2: False -> True
- move s7@3/2: 3/2 -> 0
- duration s9@0: 48 -> 32
- time_signature : [3, 2] -> [3, 4]

## bar 2
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- rest s3@0: - rest/48
- rest s4@0: - rest/48
- rest s5@0: - rest/48
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- insert_note s12@11/8: + F3/4 chord
- time_signature : [3, 2] -> [3, 4]

## bar 3
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- rest s3@0: - rest/48
- rest s4@0: - rest/48
- rest s5@0: - rest/48
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- time_signature : [3, 2] -> [3, 4]

## bar 4
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- rest s3@0: - rest/48
- rest s4@0: - rest/48
- rest s5@0: - rest/48
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- rest s10@1: + rest/8
- move s10@3/2: 3/2 -> 5/4
- time_signature : [3, 2] -> [3, 4]

## bar 5
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- rest s4@0: - rest/48
- rest s5@0: - rest/48
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s9@0: - rest/48
- time_signature : [3, 2] -> [3, 4]

## bar 6
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s4@1/4: None -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32
- time_signature : [6, 4] -> [3, 4]

## bar 7
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32
- time_signature : [6, 4] -> [3, 4]

## bar 8
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s11@1/4: None -> start
- time_signature : [6, 4] -> [3, 4]

## bar 9
- accidental s7@0: -1 -> 0
- accidental s7@3/2: -1 -> 0
- chord s7@3/2: False -> True
- move s7@3/2: 3/2 -> 0
- time_signature : [6, 4] -> [3, 4]

## bar 10
- tie s4@0: None -> stop
- insert_note s7@0: + D5/16
- accidental s7@1/2: -1 -> 0
- move s7@1/2: 1/2 -> 0
- insert_note s7@1/2: + D5/16
- accidental s7@1: -1 -> 0
- move s7@1: 1 -> 1/2
- insert_note s7@11/8: + D5/4
- accidental s7@3/2: -1 -> 0
- move s7@3/2: 3/2 -> 11/8
- insert_note s8@0: + C4/16
- move s8@1/2: 1/2 -> 0
- insert_note s8@1/2: + C4/16
- move s8@1: 1 -> 1/2
- time_signature : [6, 4] -> [3, 4]

## bar 11
- insert_note s6@0: + D5/16
- move s6@1/2: 1/2 -> 0
- insert_note s8@1/2: + G4/16
- move s8@1: 1 -> 1/2
- time_signature : [6, 4] -> [3, 4]

## bar 12
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- duration s3@1: 16 -> 8
- insert_note s3@5/4: + Db5/8 tie=start
- tie s4@5/4: None -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32
- time_signature : [3, 2] -> [3, 4]

## bar 13
- rest s2@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32
- time_signature : [3, 2] -> [3, 4]

## bar 14
- rest s2@0: - rest/32
- insert_note s3@5/4: + C5/8
- rest s3@3/2: - rest/8
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- time_signature : [3, 2] -> [3, 4]

## bar 15
- rest s2@0: - rest/32
- insert_note s4@0: + Eb4/8
- move s4@1/4: 1/4 -> 0
- rest s4@1/2: + rest/16
- move s4@3/2: 3/2 -> 1
- insert_note s6@1/2: + C4/16
- move s6@1: 1 -> 1/2
- insert_note s6@1: + C4/16
- move s6@3/2: 3/2 -> 1
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- move s11@1/2: 1/2 -> 3/8
- move s14@7/8: 7/8 -> 11/8
- rest s14@11/8: - rest/4
- time_signature : [3, 2] -> [3, 4]

## bar 16
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- tie s4@1/2: None -> stop
- rest s4@1/2: - rest/16
- insert_note s6@1/2: + C4/16
- move s6@1: 1 -> 1/2
- insert_note s6@1: + C4/16
- move s6@3/2: 3/2 -> 1
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- move s11@1/2: 1/2 -> 3/8
- rest s11@1: - rest/16
- insert_note s12@1: + F3/16
- insert_note s12@1: + Ab3/16 chord
- rest s12@3/2: - rest/16
- time_signature : [3, 2] -> [3, 4]

## bar 17
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- insert_note s4@1: + Ab4/16
- rest s4@3/2: - rest/16
- rest s6@0: - rest/32
- rest s7@1: - rest/16
- rest s8@1/2: - rest/32
- rest s11@0: - rest/16
- rest s11@3/2: - rest/16
- accidental s12@1: -1 -> 0
- time_signature : [3, 2] -> [3, 4]

## bar 18
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s6@0: - rest/32
- rest s7@1/2: - rest/16
- rest s8@1/2: - rest/32
- move s11@7/16: 7/16 -> 3/8
- rest s11@3/2: - rest/16
- duration s12@0: 4/3 -> 2
- duration s12@0: 4/3 -> 2
- duration s12@1/16: 4/3 -> 2
- duration s12@1/16: 4/3 -> 2
- duration s12@1/8: 4/3 -> 2
- duration s12@1/8: 4/3 -> 2
- move s12@7/16: 7/16 -> 3/8
- move s12@7/16: 7/16 -> 3/8
- time_signature : [3, 2] -> [3, 4]

## bar 19
- rest s3@0: - rest/32
- rest s7@1: - rest/16
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- insert_note s10@3/4: + C5/4
- move s10@1: 1 -> 7/8
- rest s11@0: - rest/16
- rest s11@1: - rest/16
- rest s11@3/2: - rest/16
- time_signature : [3, 2] -> [3, 4]

## bar 20
- rest s1@0: - rest/32
- rest s6@0: - rest/32
- rest s7@1: - rest/16
- rest s8@0: - rest/32
- rest s8@0: - rest/16
- rest s9@0: - rest/32
- rest s11@0: - rest/16
- rest s11@1: - rest/16
- rest s11@3/2: - rest/16
- insert_note s12@1: + E3/16
- insert_note s12@1: + Bb3/16 chord
- rest s12@3/2: - rest/16
- time_signature : [3, 2] -> [3, 4]

## bar 21
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s4@0: - rest/32
- insert_note s5@1/2: + E3/16
- chord s5@1: False -> True
- move s5@1: 1 -> 1/2
- move s5@3/2: 3/2 -> 1
- move s5@3/2: 3/2 -> 1
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- time_signature : [3, 2] -> [3, 4]

## bar 22
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- duration s4@1/2: 8/3 -> 4
- duration s4@1/2: 8/3 -> 4
- duration s4@5/8: 8/3 -> 4
- chord s4@3/4: False -> True
- move s4@3/4: 3/4 -> 5/8
- duration s4@5/8: 8/3 -> 4
- move s4@5/6: 5/6 -> 3/4
- insert_note s4@3/4: + Bb4/4 chord
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- move s12@7/8: 7/8 -> 11/8
- move s12@7/8: 7/8 -> 11/8
- time_signature : [3, 2] -> [3, 4]

## bar 23
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- move s12@7/8: 7/8 -> 11/8
- move s12@7/8: 7/8 -> 11/8
- time_signature : [3, 2] -> [3, 4]

## bar 24
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- time_signature : [3, 2] -> [3, 4]

## bar 25
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s14@0: - rest/24

## bar 26
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s14@0: - rest/24

## bar 27
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s14@0: - rest/24

## bar 28
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s11@1/2: None -> start
- tie s11@5/8: None -> stop
- tie s12@1/2: None -> start
- tie s12@5/8: None -> stop
- tie s13@1/2: None -> start

## bar 29
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: both -> start
- tie s11@0: None -> start
- tie s11@1/8: None -> stop
- tie s12@0: None -> start
- tie s12@1/8: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: stop -> start

## bar 30
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: both -> start
- tie s11@0: None -> start
- tie s11@1/8: None -> stop
- tie s12@0: None -> start
- tie s12@1/8: None -> stop
- tie s13@0: None -> start
- rest s14@0: - rest/24

## bar 31
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@1/2: None -> start
- tie s11@1/2: None -> start
- tie s11@5/8: None -> stop
- tie s12@1/2: None -> start
- tie s12@5/8: None -> stop
- tie s13@1/4: None -> stop
- tie s13@1/2: None -> start
- rest s14@0: - rest/24

## bar 32
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> stop
- insert_note s11@1/8: + C5/4
- move s11@3/8: 3/8 -> 1/4
- tie s11@1/2: None -> start
- tie s11@1/2: None -> start
- tie s11@5/8: None -> stop
- tie s11@5/8: None -> stop
- tie s12@1/2: None -> start
- tie s12@5/8: None -> stop
- tie s13@1/2: None -> start

## bar 33
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: stop -> start
- tie s11@0: None -> start
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: stop -> start

## bar 34
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s11@0: None -> start
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s13@0: None -> start
- insert_note s13@1/4: + E3/8
- accidental s13@3/4: 0 -> -1
- move s13@3/4: 3/4 -> 1/2
- rest s14@0: - rest/32

## bar 35
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s11@0: None -> stop
- tie s11@0: None -> stop
- tie s12@0: None -> stop
- tie s13@0: None -> stop
- rest s14@0: - rest/32

## bar 36
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- tie s5@1/2: None -> start
- clef s6@0: treble -> bass
- rest s6@0: - rest/32
- pitch s6@1/2: A3 -> C2
- accidental s6@1/2: -1 -> 0
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@1/2: None -> start
- tie s14@1/2: None -> start

## bar 37
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- pitch s6@0: A3 -> C2
- accidental s6@0: -1 -> 0
- tie s6@0: both -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: both -> start
- tie s12@0: stop -> start
- tie s12@3/8: None -> stop
- tie s12@5/8: None -> stop

## bar 38
- tie s1@1/2: None -> start
- rest s2@0: - rest/32
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- insert_note s5@0: + F2/8 tie=stop
- move s5@1/4: 1/4 -> 0
- tie s5@1/2: None -> start
- tie s5@1/2: None -> start
- pitch s6@0: A3 -> C2
- accidental s6@0: -1 -> 0
- pitch s6@1/2: A3 -> C2
- accidental s6@1/2: -1 -> 0
- pitch s6@1/2: A4 -> C3
- accidental s6@1/2: -1 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@1/4: + rest/8
- move s10@3/4: 3/4 -> 1/2
- tie s14@1/2: None -> start

## bar 39
- tie s1@0: None -> start
- rest s2@0: - rest/32
- tie s3@0: None -> start
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s5@0: None -> start
- tie s5@0: None -> start
- pitch s6@0: A3 -> C2
- accidental s6@0: -1 -> 0
- tie s6@0: stop -> start
- pitch s6@0: A4 -> C3
- accidental s6@0: -1 -> 0
- tie s6@0: stop -> start
- tie s7@0: stop -> start
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- tie s12@0: stop -> start
- tie s12@3/8: None -> stop
- tie s13@0: stop -> start
- tie s13@3/8: None -> stop
- tie s14@0: None -> start

## bar 40
- rest s2@0: - rest/32
- tie s3@0: None -> stop
- tie s4@0: None -> stop
- tie s5@0: None -> stop
- tie s5@0: None -> stop
- insert_note s5@1/2: + F2/8 tie=start
- move s5@3/4: 3/4 -> 1/2
- tie s5@1/2: None -> start
- tie s6@0: None -> stop
- tie s6@0: None -> stop
- accidental s7@0: -1 -> 0
- tie s7@0: None -> stop
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@1/2: None -> start
- tie s14@1/2: None -> start

## bar 41
- rest s1@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- insert_note s5@0: + Bb2/24 tie=stop
- move s5@3/4: 3/4 -> 0
- tie s5@0: None -> start
- tie s6@0: both -> start
- rest s6@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: both -> start
- tie s12@0: stop -> start
- tie s12@3/8: None -> stop

## bar 42
- insert_note s5@0: + F2/8 tie=stop
- move s5@1/4: 1/4 -> 0
- tie s5@0: None -> stop
- clef s6@0: treble -> bass
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@3/8: None -> stop

## bar 43
- rest s1@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- clef s6@0: bass -> treble
- rest s7@0: - rest/32
- rest s9@0: - rest/32

## bar 44
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s9@0: - rest/32

## bar 45
- rest s1@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 46
- rest s1@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 47
- rest s1@0: - rest/32
- tie s3@1/4: None -> stop
- tie s3@1/4: None -> stop
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 48
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 49
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s3@1/4: None -> stop
- rest s5@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: stop -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 50
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s11@5/8: None -> stop

## bar 51
- tie s1@1/4: None -> stop
- tie s3@1/4: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@3/8: None -> stop
- tie s11@5/8: None -> stop
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 52
- tie s1@1/4: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: both -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 53
- tie s3@1/4: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: stop -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 54
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s11@5/8: None -> stop

## bar 55
- tie s3@1/4: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@3/8: None -> stop
- tie s11@5/8: None -> stop
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s13@1/8: None -> stop
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 56
- tie s1@1/4: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@5/8: None -> stop
- tie s12@0: both -> start
- tie s13@0: None -> start
- tie s13@1/8: None -> stop
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 57
- tie s1@1/4: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@5/8: None -> stop
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: None -> start
- tie s13@1/8: None -> stop
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 58
- tie s3@1/2: None -> start
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- insert_note s5@1/2: + F2/8 tie=start
- move s5@3/4: 3/4 -> 1/2
- tie s9@1/2: None -> start
- tie s10@1/2: None -> start
- tie s11@1/2: None -> start
- tie s12@0: stop -> None
- tie s12@1/2: None -> start
- tie s13@1/2: None -> start
- tie s13@5/8: None -> stop

## bar 59
- tie s1@0: both -> start
- tie s2@0: both -> start
- tie s4@0: both -> start
- insert_note s5@0: + F2/24 tie=start
- move s5@3/4: 3/4 -> 0
- tie s5@0: both -> start
- tie s6@0: both -> start
- tie s6@0: both -> start
- tie s7@0: both -> start
- tie s7@0: both -> start
- tie s8@0: stop -> start
- tie s8@0: both -> start
- tie s9@0: None -> start
- tie s9@1/12: None -> stop
- tie s10@0: None -> start
- tie s10@1/4: None -> stop
- tie s10@1/2: None -> stop
- tie s11@0: None -> start
- tie s11@1/4: None -> stop
- tie s12@0: None -> start
- tie s12@1/4: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: both -> start

## bar 60
- tie s1@0: both -> start
- tie s2@0: both -> start
- tie s3@0: both -> start
- tie s3@0: both -> start
- tie s4@0: both -> start
- tie s4@0: both -> start
- insert_note s5@0: + F2/24 tie=start
- move s5@3/4: 3/4 -> 0
- tie s5@0: both -> start
- tie s6@0: both -> start
- tie s6@0: both -> start
- tie s7@0: both -> start
- tie s7@0: both -> start
- tie s8@0: both -> start
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s10@1/4: None -> stop
- tie s11@0: None -> start
- tie s11@1/4: None -> stop
- tie s12@0: None -> start
- tie s12@1/4: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: both -> start

## bar 61
- insert_note s5@0: + F2/8 tie=stop
- move s5@1/4: 1/4 -> 0
- insert_note s5@1/4: + F2/8
- move s5@1/2: 1/2 -> 1/4
- insert_note s5@1/2: + Ab2/8
- move s5@3/4: 3/4 -> 1/2
- tie s7@0: stop -> None
- tie s8@0: stop -> None
- tie s8@0: stop -> None
- tie s10@1/2: None -> stop

## bar 62
- tie s4@1/2: None -> start
- insert_note s5@0: + C3/8
- move s5@1/4: 1/4 -> 0
- insert_note s7@0: + E5/8
- accidental s7@1/4: -1 -> 0
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/2: + E5/8 tie=start
- accidental s7@3/4: -1 -> 0
- move s7@3/4: 3/4 -> 1/2
- tie s7@1/2: start -> None
- tie s9@1/2: None -> start
- tie s10@1/2: None -> start
- tie s11@1/2: None -> start
- tie s12@1/2: None -> start
- tie s13@1/2: None -> start

## bar 63
- tie s1@0: both -> start
- tie s2@0: both -> start
- tie s3@0: both -> start
- tie s3@0: both -> start
- tie s4@0: both -> start
- tie s5@0: both -> start
- tie s5@0: both -> start
- tie s6@0: both -> start
- tie s6@0: both -> start
- accidental s7@0: -1 -> 0
- tie s7@0: both -> start
- tie s8@0: stop -> start
- tie s8@0: both -> start
- tie s9@0: None -> start
- tie s9@1/12: None -> stop
- tie s10@0: None -> start
- tie s10@1/4: None -> stop
- tie s10@1/2: None -> stop
- tie s11@0: None -> start
- tie s11@1/4: None -> stop
- tie s12@0: None -> start
- pitch s12@1/8: C3 -> D3
- accidental s12@1/8: 0 -> -1
- pitch s12@3/8: C3 -> D3
- accidental s12@3/8: 0 -> -1
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: both -> start

## bar 64
- tie s1@0: both -> start
- tie s2@0: both -> start
- tie s3@0: both -> start
- tie s3@0: both -> start
- tie s4@0: both -> start
- tie s4@0: both -> start
- tie s5@0: both -> start
- tie s5@0: both -> start
- tie s6@0: both -> start
- tie s6@0: both -> start
- tie s7@0: both -> start
- accidental s7@0: -1 -> 0
- tie s7@0: both -> start
- tie s8@0: both -> start
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s10@1/2: None -> stop
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s12@1/4: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: both -> start

## bar 65
- tie s5@0: stop -> None
- tie s5@0: stop -> None
- accidental s7@0: -1 -> 0
- accidental s7@1/4: -1 -> 0
- chord s7@1/4: False -> True
- insert_note s7@1/2: + E5/8
- accidental s7@3/4: -1 -> 0
- move s7@3/4: 3/4 -> 1/2
- tie s8@0: stop -> None
- tie s8@0: stop -> None
- tie s14@0: stop -> None

## bar 66
- insert_note s7@0: + D5/8
- accidental s7@1/4: -1 -> 0
- move s7@1/4: 1/4 -> 0

## bar 67
- insert_note s7@0: + D5/8
- accidental s7@1/4: -1 -> 0
- move s7@1/4: 1/4 -> 0

## bar 68
- insert_note s7@0: + D5/8
- accidental s7@1/4: -1 -> 0
- move s7@1/4: 1/4 -> 0
- insert_note s14@1/8: + F3/4
- move s14@3/8: 3/8 -> 1/4

## bar 69
- tie s3@0: None -> stop
- tie s4@0: None -> stop
- insert_note s7@0: + D5/8
- accidental s7@1/4: -1 -> 0
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + D5/8
- accidental s7@1/2: -1 -> 0
- move s7@1/2: 1/2 -> 1/4
- insert_note s7@1/2: + D5/8
- accidental s7@3/4: -1 -> 0
- move s7@3/4: 3/4 -> 1/2

## bar 70
- insert_note s7@0: + D5/8
- accidental s7@1/4: -1 -> 0
- move s7@1/4: 1/4 -> 0

## bar 71
- insert_note s7@0: + D5/8
- accidental s7@1/4: -1 -> 0
- move s7@1/4: 1/4 -> 0

## bar 72
- insert_note s7@0: + D5/8
- accidental s7@1/4: -1 -> 0
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/2: + D5/8
- accidental s7@3/4: -1 -> 0
- move s7@3/4: 3/4 -> 1/2

## bar 73
- insert_note s7@0: + F5/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + F5/8
- move s7@1/2: 1/2 -> 1/4
- insert_note s7@1/2: + F5/8
- move s7@3/4: 3/4 -> 1/2
- insert_note s8@1/4: + C4/8
- move s8@1/2: 1/2 -> 1/4
- accidental s10@1/2: 1 -> 0

## bar 74
- tie s2@0: None -> stop
- insert_note s6@0: + D5/24
- accidental s6@3/4: -1 -> 0
- move s6@3/4: 3/4 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 75
- rest s6@0: - rest/32
- tie s12@5/8: None -> stop

## bar 76
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 77
- insert_note s6@0: + D5/24
- accidental s6@3/4: -1 -> 0
- move s6@3/4: 3/4 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 78
- insert_note s6@0: + D5/24
- accidental s6@3/4: -1 -> 0
- move s6@3/4: 3/4 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s12@0: start -> None
- tie s12@5/8: stop -> None

## bar 79
- rest s6@0: - rest/32

## bar 80
- insert_note s6@0: + D5/24
- accidental s6@3/4: -1 -> 0
- move s6@3/4: 3/4 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 81
- rest s1@1/4: + rest/8
- move s1@3/4: 3/4 -> 1/2
- rest s5@1/4: + rest/8
- move s5@3/4: 3/4 -> 1/2
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 82
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 83
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 84
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- tie s4@0: None -> start
- tie s4@1/4: None -> stop
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 85
- rest s2@0: - rest/32
- rest s6@0: - rest/32
- tie s7@0: stop -> None
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 86
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 87
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 88
- rest s2@0: - rest/32
- tie s4@0: None -> start
- tie s4@1/4: None -> stop
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 89
- rest s2@0: - rest/32
- rest s6@0: - rest/32
- tie s7@0: stop -> None
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 90
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 91
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 92
- tie s1@0: None -> start
- tie s2@0: None -> start
- insert_note s3@0: + C#5/24 tie=start
- chord s3@3/4: False -> True
- move s3@3/4: 3/4 -> 0
- tie s3@0: None -> start
- tie s5@0: None -> start
- insert_note s5@0: + E3/24 chord tie=start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s14@0: - rest/32

## bar 93
- tie s1@0: None -> start
- tie s2@0: None -> start
- tie s2@1/4: None -> stop
- tie s2@1/2: None -> stop
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s3@1/4: None -> stop
- tie s3@1/2: None -> stop
- tie s4@0: both -> start
- tie s4@0: both -> start
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s5@1/4: None -> stop
- tie s5@1/2: None -> stop
- tie s5@1/2: None -> stop
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- tie s12@0: both -> start
- tie s13@0: both -> start
- rest s14@0: - rest/32

## bar 94
- tie s1@0: None -> start
- tie s2@0: None -> start
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s4@0: both -> start
- tie s4@0: both -> start
- tie s5@0: None -> start
- tie s5@0: None -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- tie s12@0: both -> start
- tie s13@0: both -> start
- rest s14@0: - rest/32

## bar 95
- tie s1@0: None -> start
- tie s2@0: None -> start
- tie s2@1/4: None -> stop
- tie s2@1/2: None -> stop
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s3@1/4: None -> stop
- tie s3@1/2: None -> stop
- tie s4@0: stop -> start
- tie s4@0: stop -> start
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s5@1/4: None -> stop
- tie s5@1/2: None -> stop
- tie s5@1/2: None -> stop
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- tie s12@0: stop -> start
- tie s13@0: stop -> start
- rest s14@0: - rest/32

## bar 96
- tie s1@0: None -> start
- tie s2@0: None -> start
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s5@0: None -> start
- tie s5@0: None -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s14@0: - rest/32

## bar 97
- tie s4@0: stop -> start
- tie s4@0: stop -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- tie s12@0: stop -> start
- tie s13@0: stop -> start
- rest s14@0: - rest/32

## bar 98
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- insert_note s10@1/3: + Bb5/8/3
- move s10@1/2: 1/2 -> 5/12
- insert_note s11@1/3: + Bb4/8/3
- move s11@1/2: 1/2 -> 5/12

## bar 99
- insert_note s6@0: + D5/24
- accidental s6@3/4: -1 -> 0
- move s6@3/4: 3/4 -> 0
- rest s8@0: - rest/32
- insert_note s11@1/3: + Eb4/8/3
- chord s11@5/12: False -> True
- move s11@5/12: 5/12 -> 1/3
- move s11@1/2: 1/2 -> 5/12
- move s11@1/2: 1/2 -> 5/12
- insert_note s11@7/12: + Eb4/8/3
- chord s11@2/3: False -> True
- move s11@2/3: 2/3 -> 7/12
- move s11@3/4: 3/4 -> 2/3
- move s11@3/4: 3/4 -> 2/3

## bar 100
- tie s2@1/2: None -> start
- tie s4@1/2: None -> start
- insert_note s5@0: + Ab3/8 tie=stop
- move s5@1/4: 1/4 -> 0
- tie s5@1/2: None -> start
- tie s7@1/2: None -> start
- tie s7@1/2: None -> start
- tie s10@1/2: None -> start
- tie s10@7/12: None -> stop
- tie s11@1/2: None -> start
- tie s11@7/12: None -> stop
- insert_note s12@1/12: + C3/8/3
- move s12@1/4: 1/4 -> 1/6
- tie s12@1/2: None -> start
- insert_note s12@7/12: + C3/8/3 tie=stop
- move s12@3/4: 3/4 -> 2/3

## bar 101
- tie s3@1/2: None -> start
- tie s3@1/2: None -> start
- tie s5@1/2: None -> start
- insert_note s6@0: + C5/24
- move s6@3/4: 3/4 -> 0
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + D5/8
- move s7@1/2: 1/2 -> 1/4
- insert_note s7@1/2: + D5/8 tie=start
- move s7@3/4: 3/4 -> 1/2
- tie s8@0: None -> stop
- tie s8@0: None -> stop
- tie s10@1/2: None -> start
- tie s10@7/12: None -> stop
- insert_note s11@1/3: + F4/8/3
- move s11@1/2: 1/2 -> 5/12
- tie s11@1/2: None -> start
- insert_note s11@7/12: + F4/8/3 tie=stop
- move s11@3/4: 3/4 -> 2/3
- insert_note s12@1/3: + F3/8/3
- move s12@1/2: 1/2 -> 5/12
- tie s12@1/2: None -> start
- insert_note s12@7/12: + F3/8/3 tie=stop
- move s12@3/4: 3/4 -> 2/3

## bar 102
- tie s1@1/2: None -> start
- tie s2@1/2: None -> start
- tie s3@1/2: None -> start
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- tie s5@1/2: None -> start
- tie s5@1/2: None -> start
- insert_note s6@0: + C5/24
- move s6@3/4: 3/4 -> 0
- insert_note s7@0: + D5/8 tie=stop
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + D5/8
- move s7@1/2: 1/2 -> 1/4
- insert_note s7@1/2: + D5/8 tie=start
- move s7@3/4: 3/4 -> 1/2
- tie s7@1/2: None -> start
- tie s10@1/2: None -> start
- insert_note s10@7/12: + Db5/8/3 tie=stop
- move s10@3/4: 3/4 -> 2/3
- insert_note s11@1/12: + F4/8/3
- move s11@1/4: 1/4 -> 1/6
- insert_note s11@1/3: + Db4/8/3
- move s11@1/2: 1/2 -> 5/12
- tie s11@1/2: None -> start
- insert_note s11@7/12: + Db4/8/3 tie=stop
- move s11@3/4: 3/4 -> 2/3
- insert_note s12@1/12: + Db3/8/3
- move s12@1/4: 1/4 -> 1/6
- insert_note s12@1/3: + Db3/8/3
- move s12@1/2: 1/2 -> 5/12
- tie s12@1/2: None -> start
- insert_note s12@7/12: + Db3/8/3 tie=stop
- move s12@3/4: 3/4 -> 2/3

## bar 103
- tie s1@0: None -> stop
- tie s2@0: None -> stop
- tie s3@0: None -> stop
- tie s4@0: None -> stop
- tie s4@0: None -> stop
- tie s5@0: None -> stop
- rest s6@0: - rest/32
- insert_note s7@0: + D5/8 tie=stop
- accidental s7@1/4: -1 -> 0
- move s7@1/4: 1/4 -> 0
- tie s7@0: None -> stop
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 104
- tie s1@0: None -> stop
- tie s5@0: None -> stop
- tie s10@0: None -> stop

## bar 105
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32

## bar 106
- tie s1@0: None -> stop

## bar 107
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s12@0: - rest/32

## bar 108
- tie s4@0: None -> stop

## bar 109
- rest s12@0: - rest/32

## bar 110
- insert_note s4@0: + F5/16 tie=stop
- move s4@1/2: 1/2 -> 0
- insert_note s4@1/2: + A4/8
- move s4@3/4: 3/4 -> 1/2
- insert_note s5@0: + Eb4/16
- move s5@1/2: 1/2 -> 0
- insert_note s5@1/2: + G3/8
- move s5@3/4: 3/4 -> 1/2
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/16

## bar 111
- insert_note s4@0: + F5/16
- move s4@1/2: 1/2 -> 0
- insert_note s4@1/2: + A4/8
- move s4@3/4: 3/4 -> 1/2
- insert_note s5@0: + Eb4/16
- move s5@1/2: 1/2 -> 0
- insert_note s5@1/2: + G3/8
- move s5@3/4: 3/4 -> 1/2
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/24

## bar 112
- insert_note s4@0: + F5/16
- move s4@1/2: 1/2 -> 0
- insert_note s4@1/2: + Bb4/8
- move s4@3/4: 3/4 -> 1/2
- insert_note s5@0: + Eb4/16
- move s5@1/2: 1/2 -> 0
- insert_note s5@1/2: + Ab3/8
- move s5@3/4: 3/4 -> 1/2
- chord s11@0: True -> False
- delete_note s11@0: - Eb4/24

## bar 113
- insert_note s4@0: + F5/16
- move s4@1/2: 1/2 -> 0
- insert_note s4@1/2: + A4/8
- move s4@3/4: 3/4 -> 1/2
- insert_note s5@0: + Eb4/16
- move s5@1/2: 1/2 -> 0
- insert_note s5@1/2: + G3/8
- move s5@3/4: 3/4 -> 1/2
- rest s6@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/24

## bar 114
- insert_note s4@0: + F5/16
- move s4@1/2: 1/2 -> 0
- insert_note s4@1/2: + Bb4/8
- move s4@3/4: 3/4 -> 1/2
- insert_note s5@0: + Eb4/16
- move s5@1/2: 1/2 -> 0
- insert_note s5@1/2: + Ab3/8
- move s5@3/4: 3/4 -> 1/2

## bar 115
- insert_note s4@0: + F5/16
- move s4@1/2: 1/2 -> 0
- insert_note s5@0: + Eb4/16
- move s5@1/2: 1/2 -> 0
- insert_note s5@1/2: + G3/8
- move s5@3/4: 3/4 -> 1/2
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/16

## bar 117
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- tie s5@0: both -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s13@0: - rest/32

## bar 118
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- tie s4@0: None -> start
- insert_note s4@1/2: + D5/8
- rest s4@3/4: - rest/8
- tie s5@0: both -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s13@0: - rest/32

## bar 119
- rest s1@1/4: + rest/8
- move s1@3/4: 3/4 -> 1/2
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s13@0: - rest/32

## bar 120
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- tie s5@0: None -> start
- rest s5@1/4: - rest/16
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s11@0: - rest/16

## bar 121
- rest s2@0: - rest/32
- tie s3@1/2: None -> stop
- rest s4@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/16
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 122
- tie s3@0: None -> start
- tie s5@0: both -> start
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- tie s10@0: None -> start
- tie s10@0: None -> start
- tie s11@0: None -> start
- rest s11@0: - rest/16
- tie s12@0: None -> start
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start

## bar 123
- insert_note s5@1/2: + Eb3/8
- move s5@3/4: 3/4 -> 1/2
- rest s6@0: - rest/32
- insert_note s7@1/2: + C5/8
- move s7@3/4: 3/4 -> 1/2
- rest s8@0: - rest/32
- tie s10@0: None -> stop
- tie s10@0: None -> stop
- tie s11@0: None -> stop
- tie s12@0: None -> stop
- tie s12@0: None -> stop

## bar 124
- tie s4@0: None -> start
- rest s6@0: - rest/32
- insert_note s7@0: + C5/8 tie=start
- move s7@1/4: 1/4 -> 0
- rest s8@0: - rest/32
- chord s10@0: False -> True

## bar 125
- rest s3@0: - rest/32
- tie s5@0: both -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s13@0: - rest/32

## bar 126
- rest s3@0: - rest/32
- tie s4@0: None -> start
- insert_note s4@1/2: + D5/8 tie=stop
- rest s4@3/4: - rest/8
- tie s5@0: both -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s13@0: - rest/32

## bar 127
- pitch s1@1/2: D6 -> E6
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s13@0: - rest/32

## bar 128
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s13@0: None -> stop

## bar 129
- rest s4@0: - rest/32
- tie s5@0: stop -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s13@0: - rest/32

## bar 130
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s3@0: None -> start
- tie s4@1/2: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start

## bar 131
- insert_note s7@1/2: + D5/8
- accidental s7@3/4: -1 -> 0
- move s7@3/4: 3/4 -> 1/2
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> stop
- tie s11@0: None -> stop
- tie s12@0: None -> stop

## bar 132
- tie s5@0: None -> stop
- insert_note s7@0: + D5/8 tie=start
- accidental s7@1/4: -1 -> 0
- move s7@1/4: 1/4 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 133
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- insert_note s4@1/2: + G5/8 tie=stop
- rest s4@3/4: - rest/8
- tie s5@0: both -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 134
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- tie s4@0: None -> start
- insert_note s4@1/2: + Eb5/8
- rest s4@3/4: - rest/8
- tie s5@0: both -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 135
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- tie s4@0: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 136
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s13@1/4: + rest/8
- move s13@3/4: 3/4 -> 1/2
- rest s14@1/4: + rest/8
- move s14@3/4: 3/4 -> 1/2

## bar 137
- rest s2@0: - rest/32
- insert_note s3@1/2: + A5/8
- rest s3@3/4: - rest/8
- rest s4@0: - rest/32
- tie s5@0: both -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 138
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s3@0: None -> start
- tie s5@0: stop -> start
- tie s6@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start

## bar 139
- accidental s5@0: -1 -> 0
- tie s5@0: None -> stop
- insert_note s5@1/2: + F2/8
- move s5@3/4: 3/4 -> 1/2
- tie s6@0: None -> stop
- tie s6@0: None -> stop
- insert_note s7@1/2: + D5/8 tie=stop
- move s7@3/4: 3/4 -> 1/2
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> stop
- tie s11@0: None -> stop
- tie s12@0: None -> stop

## bar 140
- insert_note s7@0: + D5/8 tie=start
- move s7@1/4: 1/4 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 141
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- insert_note s4@1/2: + G5/8
- rest s4@3/4: - rest/8
- tie s5@0: both -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 142
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- tie s4@0: None -> start
- insert_note s4@1/2: + Eb5/8
- rest s4@3/4: - rest/8
- tie s5@0: both -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 143
- rest s2@0: - rest/32
- tie s3@1/2: None -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 144
- rest s2@0: - rest/32
- tie s3@0: None -> start
- tie s3@1/4: None -> stop
- tie s4@1/2: None -> stop
- tie s4@1/2: None -> stop
- tie s5@0: both -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 145
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s6@0: - rest/32
- tie s7@1/2: None -> start
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 146
- rest s1@0: - rest/32
- tie s3@0: stop -> start
- tie s3@0: stop -> start
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- pitch s7@0: F4 -> E4
- tie s7@0: None -> start
- tie s7@0: stop -> start
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32

## bar 147
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 148
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s3@1/2: None -> start
- tie s3@1/2: None -> start
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32

## bar 149
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s3@0: None -> stop
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- tie s11@1/2: None -> start
- tie s12@1/2: None -> start
- tie s13@1/2: None -> start
- tie s14@1/2: None -> start

## bar 150
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s3@0: both -> start
- tie s3@0: both -> start
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- tie s7@0: both -> start
- tie s7@0: both -> start
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s10@3/8: None -> stop
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s12@1/8: None -> stop
- tie s12@1/4: None -> stop
- tie s13@0: None -> start
- tie s14@0: None -> start

## bar 151
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s3@0: both -> start
- tie s3@0: both -> start
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- tie s7@0: both -> start
- tie s7@0: both -> start
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s10@3/8: None -> stop
- rest s11@0: - rest/32
- tie s12@0: None -> start
- tie s12@1/4: None -> stop
- tie s13@0: None -> start
- tie s14@0: None -> start

## bar 152
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/32
- tie s13@1/4: None -> stop

## bar 153
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s5@0: None -> stop
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32

## bar 154
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 155
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@1/4: None -> stop
- tie s10@5/8: None -> stop
- rest s11@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 156
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s4@0: stop -> None
- tie s5@0: stop -> None
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 157
- rest s2@0: - rest/32
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 158
- rest s2@0: - rest/32
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 159
- rest s2@0: - rest/32
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@1/4: None -> stop
- rest s11@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 160
- tie s1@0: stop -> start
- rest s2@0: - rest/32
- tie s3@0: stop -> start
- tie s4@0: stop -> start
- tie s4@0: stop -> start
- tie s5@0: stop -> start
- tie s5@0: stop -> start
- tie s7@0: stop -> start
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s10@1/2: None -> stop
- rest s11@0: - rest/32
- tie s12@0: None -> start
- insert_note s12@3/8: + G3/4
- move s12@5/8: 5/8 -> 1/2
- tie s12@1/2: None -> stop
- rest s14@0: - rest/32

## bar 161
- rest s2@0: - rest/32
- rest s6@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s10@1/4: None -> stop
- tie s10@1/2: None -> stop
- rest s11@0: - rest/32
- tie s12@0: None -> start
- tie s12@1/2: None -> stop
- tie s13@0: None -> start
- rest s14@0: - rest/32

## bar 162
- tie s1@1/2: None -> start
- rest s2@0: - rest/32
- insert_note s3@1/2: + F5/8
- move s3@3/4: 3/4 -> 1/2
- tie s4@0: stop -> None
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- tie s5@1/2: None -> start
- tie s5@1/2: None -> start
- rest s6@0: - rest/32
- tie s7@0: stop -> None
- insert_note s7@1/2: + D5/8
- rest s7@3/4: - rest/8
- rest s9@0: - rest/32
- tie s11@1/2: None -> start
- tie s11@5/8: None -> stop
- tie s12@1/2: None -> start
- tie s12@5/8: None -> stop
- tie s13@1/2: None -> start
- tie s14@1/2: None -> start

## bar 163
- tie s1@0: None -> start
- tie s1@1/4: None -> stop
- rest s2@0: - rest/32
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s3@1/4: None -> stop
- tie s3@1/4: None -> stop
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s4@1/4: None -> stop
- tie s4@1/4: None -> stop
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s5@1/4: None -> stop
- tie s5@1/4: None -> stop
- tie s6@0: None -> start
- tie s6@0: None -> start
- tie s6@1/4: None -> stop
- tie s6@1/4: None -> stop
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: both -> start
- tie s11@0: None -> start
- tie s11@1/8: None -> stop
- tie s12@0: None -> start
- tie s12@1/8: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start

## bar 164
- rest s2@0: - rest/32
- tie s5@1/4: None -> stop
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: both -> start
- tie s11@0: None -> start
- tie s11@1/8: None -> stop
- tie s12@0: None -> start
- tie s12@1/8: None -> stop
- tie s13@0: None -> start

## bar 165
- rest s2@0: - rest/32
- rest s9@0: - rest/32
- tie s11@1/2: None -> start
- tie s11@5/8: None -> stop
- tie s12@1/2: None -> start
- tie s12@5/8: None -> stop
- tie s13@1/2: None -> start

## bar 166
- rest s2@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s11@1/2: None -> start
- tie s11@1/2: None -> start
- tie s11@5/8: None -> stop
- tie s11@5/8: None -> stop
- tie s12@1/2: None -> start
- tie s12@5/8: None -> stop
- tie s13@1/2: None -> start

## bar 167
- rest s2@0: - rest/32
- tie s4@1/4: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: stop -> start
- tie s11@0: None -> start
- tie s11@0: None -> start
- tie s11@1/8: None -> stop
- tie s11@1/8: None -> stop
- tie s12@0: None -> start
- tie s12@1/8: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop

## bar 168
- rest s2@0: - rest/32
- tie s4@1/4: None -> stop
- tie s5@1/4: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@0: None -> start
- tie s11@1/8: None -> stop
- tie s11@1/8: None -> stop
- tie s12@0: None -> start
- tie s12@1/8: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop

## bar 169
- rest s2@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 170
- rest s2@0: - rest/32
- clef s6@1/2: treble -> bass
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@1/2: None -> start
- tie s14@1/2: None -> start

## bar 171
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s5@0: - rest/32
- tie s6@0: both -> start
- tie s6@0: both -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: both -> start
- tie s12@0: stop -> start
- tie s12@3/8: None -> stop
- tie s13@0: stop -> start
- tie s14@0: None -> start

## bar 172
- tie s1@1/2: None -> start
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- insert_note s5@1/2: + F3/8 tie=start
- move s5@3/4: 3/4 -> 1/2
- tie s5@1/2: None -> start
- insert_note s7@1/2: + D5/8 tie=start
- move s7@3/4: 3/4 -> 1/2
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s14@0: None -> stop

## bar 173
- tie s1@0: None -> start
- tie s2@0: both -> start
- tie s3@0: None -> start
- tie s4@0: None -> start
- tie s4@0: None -> start
- insert_note s5@0: + Bb3/24 tie=start
- move s5@3/4: 3/4 -> 0
- tie s5@0: None -> start
- rest s6@0: - rest/32
- insert_note s7@0: + D5/24 tie=start
- move s7@3/4: 3/4 -> 0
- tie s7@0: both -> start
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: stop -> start
- tie s10@3/8: None -> stop
- tie s11@0: stop -> start
- tie s11@3/8: None -> stop
- tie s12@0: both -> start
- tie s13@0: both -> start
- rest s14@0: - rest/32

## bar 174
- tie s2@0: stop -> None
- tie s4@0: None -> stop
- tie s4@0: None -> stop
- insert_note s5@0: + F3/8 tie=stop
- move s5@1/4: 1/4 -> 0
- tie s5@0: None -> stop
- insert_note s7@0: + D5/8 tie=stop
- move s7@1/4: 1/4 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@1/2: None -> start
- tie s13@0: stop -> None
- tie s14@1/2: None -> start

## bar 175
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- tie s6@0: stop -> start
- tie s6@0: stop -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: stop -> start
- tie s12@0: stop -> start
- tie s12@3/8: None -> stop
- tie s13@0: stop -> start
- tie s14@0: None -> start

## bar 176
- insert_note s5@0: + F2/8
- move s5@1/4: 1/4 -> 0
- tie s6@0: None -> stop
- tie s6@0: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@3/8: None -> stop
- tie s11@0: None -> stop
- tie s12@5/8: None -> stop
- tie s14@0: None -> stop

## bar 177
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- clef s6@0: bass -> treble
- rest s7@0: - rest/32
- rest s8@0: - rest/32

## bar 178
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32

## bar 179
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 180
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 181
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s3@1/4: None -> stop
- tie s3@1/4: None -> stop
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 182
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s12@0: stop -> start
- tie s13@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 183
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s3@1/4: None -> stop
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s13@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 184
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s9@0: - rest/32
- tie s11@5/8: None -> stop

## bar 185
- tie s1@1/4: None -> stop
- tie s3@1/4: None -> stop
- rest s7@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@3/8: None -> stop
- tie s11@5/8: None -> stop
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 186
- tie s1@1/4: None -> stop
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: both -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 187
- tie s3@1/4: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: stop -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 188
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s11@5/8: None -> stop

## bar 189
- tie s3@1/4: None -> stop
- rest s7@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@3/8: None -> stop
- tie s11@5/8: None -> stop
- tie s12@0: None -> start
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s13@1/8: None -> stop
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 190
- tie s1@1/4: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@5/8: None -> stop
- tie s13@0: None -> start
- tie s13@1/8: None -> stop
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 191
- tie s1@1/4: None -> stop
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@5/8: None -> stop
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: None -> start
- tie s13@1/8: None -> stop
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 192
- tie s3@1/2: None -> start
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- insert_note s5@1/2: + F2/8 tie=start
- move s5@3/4: 3/4 -> 1/2
- tie s7@1/2: None -> start
- rest s8@1/4: + rest/8
- move s8@3/4: 3/4 -> 1/2
- move s8@3/4: 3/4 -> 1/2
- tie s9@1/2: None -> start
- tie s11@1/2: None -> start
- tie s12@0: stop -> None
- tie s12@1/2: None -> start
- tie s13@1/2: None -> start
- tie s13@5/8: None -> stop

## bar 193
- tie s1@0: both -> start
- tie s2@0: both -> start
- tie s3@0: None -> start
- tie s4@0: both -> start
- insert_note s5@0: + F2/24 tie=start
- move s5@3/4: 3/4 -> 0
- tie s5@0: both -> start
- tie s6@0: both -> start
- tie s6@0: both -> start
- tie s7@0: both -> start
- insert_note s7@0: + F5/24 chord tie=start
- tie s8@0: both -> start
- tie s8@0: both -> start
- tie s9@0: None -> start
- tie s9@1/12: None -> stop
- tie s10@0: None -> start
- tie s10@1/2: None -> stop
- tie s11@0: None -> start
- tie s11@1/4: None -> stop
- tie s12@0: None -> start
- tie s12@1/4: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: both -> start

## bar 194
- tie s1@0: both -> start
- tie s2@0: both -> start
- tie s3@0: both -> start
- tie s4@0: both -> start
- tie s4@0: both -> start
- insert_note s5@0: + F2/24 tie=start
- move s5@3/4: 3/4 -> 0
- tie s5@0: both -> start
- tie s6@0: both -> start
- tie s6@0: both -> start
- tie s7@0: both -> start
- tie s8@0: both -> start
- tie s8@0: both -> start
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s10@1/4: None -> stop
- tie s11@0: None -> start
- tie s11@1/4: None -> stop
- tie s12@0: None -> start
- tie s12@1/4: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: both -> start

## bar 195
- insert_note s5@0: + F2/8 tie=stop
- move s5@1/4: 1/4 -> 0
- insert_note s5@1/4: + F2/8
- move s5@1/2: 1/2 -> 1/4
- insert_note s5@1/2: + Ab2/8
- move s5@3/4: 3/4 -> 1/2
- tie s7@0: stop -> None
- tie s8@0: stop -> None
- tie s8@0: stop -> None
- tie s10@1/2: None -> stop

## bar 196
- tie s1@0: None -> stop
- tie s1@1/2: None -> start
- tie s2@1/2: None -> start
- tie s3@1/2: None -> start
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- insert_note s5@0: + C3/8
- move s5@1/4: 1/4 -> 0
- tie s5@1/2: None -> start
- tie s5@1/2: None -> start
- tie s6@1/2: None -> start
- tie s6@1/2: None -> start
- insert_note s7@0: + E5/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/2: + E5/8 tie=start
- move s7@3/4: 3/4 -> 1/2
- tie s8@1/2: None -> start
- tie s8@1/2: None -> start
- tie s9@1/2: None -> start
- tie s10@1/2: None -> start
- tie s11@1/2: None -> start
- tie s12@1/2: None -> start
- tie s13@1/2: None -> start
- tie s14@1/2: None -> start

## bar 197
- tie s9@0: None -> start
- tie s9@1/12: None -> stop
- tie s10@0: None -> start
- tie s10@1/4: None -> stop
- tie s10@1/2: None -> stop
- tie s11@0: None -> start
- tie s11@1/4: None -> stop
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s13@1/4: None -> stop

## bar 198
- tie s1@0: both -> start
- tie s2@0: both -> start
- tie s3@0: both -> start
- tie s3@0: both -> start
- tie s4@0: both -> start
- tie s4@0: both -> start
- tie s5@0: both -> start
- tie s5@0: both -> start
- tie s6@0: both -> start
- tie s6@0: both -> start
- tie s7@0: both -> start
- tie s7@0: both -> start
- tie s8@0: both -> start
- tie s8@0: both -> start
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s10@1/2: None -> stop
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s12@1/4: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: both -> start

## bar 199
- tie s5@0: stop -> None
- tie s5@0: stop -> None
- insert_note s7@1/2: + E5/8
- move s7@3/4: 3/4 -> 1/2
- tie s8@0: stop -> None
- tie s8@0: stop -> None
- insert_note s11@1/4: + G3/8
- move s11@3/4: 3/4 -> 1/2
- tie s14@0: stop -> None

## bar 200
- insert_note s5@1/2: + F2/8
- move s5@3/4: 3/4 -> 1/2
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- tie s10@1/2: None -> start
- tie s11@1/2: None -> start
- tie s14@1/2: None -> start

## bar 201
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- insert_note s5@0: + Bb2/16
- move s5@1/2: 1/2 -> 0
- insert_note s5@1/2: + Bb2/8
- move s5@3/4: 3/4 -> 1/2
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s10@0: None -> stop
- tie s13@0: stop -> None

## bar 202
- tie s1@1/2: None -> start
- rest s2@0: - rest/32
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- insert_note s5@0: + F2/8
- move s5@1/4: 1/4 -> 0
- tie s5@1/2: None -> start
- tie s5@1/2: None -> start
- rest s6@0: - rest/32
- insert_note s7@1/2: + D5/8 tie=start
- move s7@3/4: 3/4 -> 1/2
- rest s8@0: - rest/32
- tie s11@0: None -> stop
- tie s11@1/2: None -> start
- tie s14@0: None -> stop

## bar 203
- tie s1@0: None -> stop
- tie s1@1/2: None -> stop
- rest s2@0: - rest/32
- tie s4@1/2: None -> stop
- insert_note s7@0: + D5/16 tie=stop
- move s7@1/2: 1/2 -> 0
- insert_note s7@1/2: + D5/8
- move s7@3/4: 3/4 -> 1/2
- rest s8@0: - rest/32
- tie s13@0: stop -> None
- rest s14@0: - rest/32

## bar 204
- rest s2@0: - rest/32
- tie s3@0: None -> stop
- tie s4@0: None -> stop
- tie s5@0: None -> stop
- insert_note s5@1/2: + F2/8
- move s5@3/4: 3/4 -> 1/2
- rest s6@0: - rest/32
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- rest s8@0: - rest/32
- tie s10@1/2: None -> start
- tie s11@1/2: None -> start
- tie s12@1/2: None -> start
- tie s13@1/2: None -> start
- tie s14@1/2: None -> start

## bar 205
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- insert_note s5@0: + Bb2/16
- move s5@1/2: 1/2 -> 0
- insert_note s5@1/2: + Bb2/8
- move s5@3/4: 3/4 -> 1/2
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s12@0: None -> stop

## bar 206
- tie s1@1/2: None -> stop
- tie s3@1/2: None -> stop
- insert_note s5@0: + F2/8
- move s5@1/4: 1/4 -> 0
- insert_note s8@1/2: + C4/8
- move s8@3/4: 3/4 -> 1/2
- tie s11@0: None -> stop
- tie s14@0: None -> stop

## bar 207
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- insert_note s8@0: + C4/8
- move s8@1/4: 1/4 -> 0
- tie s11@1/2: None -> stop

## bar 208
- insert_note s7@0: + C5/8
- move s7@1/4: 1/4 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s12@1/4: + rest/4
- move s12@1/2: 1/2 -> 3/8

## bar 209
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0

## bar 210
- insert_note s5@1/2: + Ab3/8
- move s5@3/4: 3/4 -> 1/2
- insert_note s7@1/4: + C5/8
- move s7@1/2: 1/2 -> 1/4
- insert_note s7@1/2: + C5/8
- move s7@3/4: 3/4 -> 1/2
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 211
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- insert_note s8@0: + C4/8
- move s8@1/4: 1/4 -> 0

## bar 212
- insert_note s7@0: + C5/8
- move s7@1/4: 1/4 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 213
- insert_note s7@0: + D5/8
- accidental s7@1/4: -1 -> 0
- move s7@1/4: 1/4 -> 0
- insert_note s8@0: + C4/8
- move s8@1/4: 1/4 -> 0

## bar 214
- rest s6@0: - rest/32

## bar 215
- insert_note s6@0: + D5/24 tie=start
- accidental s6@3/4: -1 -> 0
- move s6@3/4: 3/4 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s10@1/2: None -> stop
- tie s10@5/8: None -> stop
- tie s11@0: None -> start
- tie s11@1/8: None -> stop
- tie s11@1/8: None -> stop
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start

## bar 216
- tie s3@0: stop -> None
- tie s3@0: stop -> None
- tie s4@0: stop -> None
- insert_note s6@0: + D5/24 tie=stop
- accidental s6@3/4: -1 -> 0
- move s6@3/4: 3/4 -> 0
- tie s7@0: stop -> None
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 217
- tie s3@0: None -> stop
- insert_note s6@0: + G4/8
- move s6@1/4: 1/4 -> 0

## bar 218
- insert_note s7@0: + D5/24
- accidental s7@3/4: -1 -> 0
- move s7@3/4: 3/4 -> 0
- insert_note s8@0: + C4/8
- move s8@1/4: 1/4 -> 0

## bar 219
- insert_note s6@0: + D5/24
- accidental s6@3/4: -1 -> 0
- move s6@3/4: 3/4 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 221
- accidental s5@0: 0 -> -1

## bar 222
- insert_note s7@0: + D5/24
- accidental s7@3/4: -1 -> 0
- move s7@3/4: 3/4 -> 0
- insert_note s8@0: + C4/8
- move s8@1/4: 1/4 -> 0

## bar 223
- insert_note s6@0: + D5/24
- accidental s6@3/4: -1 -> 0
- move s6@3/4: 3/4 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s12@0: start -> None
- tie s12@5/8: stop -> None

## bar 224
- rest s1@1/4: + rest/8
- move s1@3/4: 3/4 -> 1/2
- rest s2@1/4: + rest/8
- move s2@3/4: 3/4 -> 1/2
- insert_note s7@0: + F5/8
- move s7@1/4: 1/4 -> 0
- rest s10@1/4: + rest/8
- move s10@3/4: 3/4 -> 1/2
- rest s11@1/4: + rest/8
- move s11@3/4: 3/4 -> 1/2
- rest s13@1/4: + rest/8
- move s13@3/4: 3/4 -> 1/2
- rest s14@1/4: + rest/8
- move s14@3/4: 3/4 -> 1/2

## bar 225
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 226
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 227
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s4@0: None -> stop
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s12@0: - rest/32
- rest s14@0: - rest/32

## bar 228
- insert_note s3@1/2: + Db5/8
- rest s3@3/4: - rest/8
- tie s4@0: None -> stop
- insert_note s5@0: + Db4/24
- move s5@3/4: 3/4 -> 0
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 229
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 230
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 231
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s14@0: - rest/32

## bar 232
- insert_note s3@1/2: + Db5/8
- rest s3@3/4: - rest/8
- insert_note s5@0: + Db4/24
- move s5@3/4: 3/4 -> 0
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 233
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 234
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- accidental s10@0: -1 -> -2
- accidental s10@1/4: -1 -> -2

## bar 235
- tie s3@0: None -> start
- tie s3@0: None -> start
- rest s4@0: - rest/32
- tie s5@0: None -> start
- tie s5@0: None -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s14@0: - rest/32

## bar 236
- tie s1@0: both -> start
- tie s2@0: both -> start
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s3@1/4: None -> stop
- tie s3@1/4: None -> stop
- tie s3@1/2: None -> stop
- accidental s3@1/2: -1 -> 0
- tie s3@1/2: None -> stop
- rest s4@0: - rest/32
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s5@1/4: None -> stop
- tie s5@1/2: None -> stop
- tie s5@1/2: None -> stop
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: both -> start
- rest s14@0: - rest/32

## bar 237
- tie s1@0: both -> start
- tie s2@0: both -> start
- tie s3@0: None -> start
- tie s3@0: None -> start
- rest s4@0: - rest/32
- tie s5@0: None -> start
- tie s5@0: None -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: both -> start
- rest s14@0: - rest/32

## bar 238
- tie s1@0: both -> start
- tie s2@0: both -> start
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s3@1/4: None -> stop
- tie s3@1/2: None -> stop
- tie s3@1/2: None -> stop
- rest s4@0: - rest/32
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s5@1/4: None -> stop
- tie s5@1/2: None -> stop
- tie s5@1/2: None -> stop
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: both -> start
- rest s14@0: - rest/32

## bar 239
- tie s1@0: stop -> start
- tie s2@0: stop -> start
- tie s3@0: None -> start
- tie s3@0: None -> start
- rest s4@0: - rest/32
- tie s5@0: None -> start
- tie s5@0: None -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- tie s12@0: stop -> start
- tie s12@0: both -> start
- tie s13@0: both -> start
- rest s14@0: - rest/32

## bar 240
- rest s6@0: - rest/32
- tie s7@0: None -> stop
- rest s8@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- pitch s12@0: E3 -> D3
- accidental s12@0: -1 -> 0
- tie s12@0: None -> stop
- tie s13@0: stop -> None
- rest s14@0: - rest/32

## bar 241
- rest s6@0: - rest/32
- insert_note s7@0: + C5/24
- move s7@3/4: 3/4 -> 0
- insert_note s12@1/12: + Gb4/8/3
- move s12@1/4: 1/4 -> 1/6
- insert_note s12@1/3: + Gb4/8/3
- move s12@1/2: 1/2 -> 5/12

## bar 242
- tie s4@0: None -> stop
- tie s6@0: None -> stop
- insert_note s7@0: + F5/24
- move s7@3/4: 3/4 -> 0
- tie s8@0: None -> stop
- insert_note s10@1/3: + C6/8/3
- move s10@1/2: 1/2 -> 5/12
- insert_note s10@7/12: + C6/8/3
- move s10@3/4: 3/4 -> 2/3

## bar 243
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- tie s5@1/2: None -> start
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- insert_note s8@0: + C4/8
- move s8@1/4: 1/4 -> 0
- tie s10@1/2: None -> start
- tie s10@7/12: None -> stop
- tie s11@1/2: None -> start
- tie s11@7/12: None -> stop
- tie s12@1/2: None -> start
- tie s12@7/12: None -> stop

## bar 244
- tie s1@0: stop -> None
- rest s2@0: - rest/32
- tie s3@0: stop -> None
- tie s3@1/2: None -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@1/2: None -> start
- tie s10@7/12: None -> stop
- tie s11@1/2: None -> start
- tie s11@7/12: None -> stop
- tie s12@1/2: None -> start
- tie s12@7/12: None -> stop

## bar 245
- tie s1@0: stop -> None
- tie s2@1/2: None -> start
- tie s4@1/2: None -> start
- tie s5@0: stop -> None
- tie s5@1/2: None -> start
- rest s6@0: - rest/32
- insert_note s7@0: + C5/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + C5/8
- move s7@1/2: 1/2 -> 1/4
- insert_note s7@1/2: + C5/8 tie=start
- move s7@3/4: 3/4 -> 1/2
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@1/2: None -> start
- tie s10@7/12: None -> stop
- tie s11@1/2: None -> start
- tie s11@7/12: None -> stop
- tie s12@1/2: None -> start
- tie s12@7/12: None -> stop

## bar 246
- pitch s1@1/4: D6 -> E6
- tie s3@0: stop -> None
- tie s5@0: stop -> None
- tie s6@0: None -> stop
- insert_note s6@1/4: + G4/8
- move s6@1/2: 1/2 -> 1/4
- insert_note s6@1/2: + G4/8
- move s6@3/4: 3/4 -> 1/2
- insert_note s7@0: + C5/8 tie=stop
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + C5/8
- move s7@1/2: 1/2 -> 1/4
- insert_note s7@1/2: + C5/8
- move s7@3/4: 3/4 -> 1/2
- insert_note s10@1/12: + Gb5/8/3
- move s10@1/4: 1/4 -> 1/6
- tie s10@1/2: None -> stop
- insert_note s11@1/12: + Gb4/8/3
- move s11@1/4: 1/4 -> 1/6
- insert_note s11@1/3: + Eb4/8/3
- move s11@1/2: 1/2 -> 5/12

## bar 247
- tie s1@0: None -> start
- tie s2@0: None -> start
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s6@0: None -> start
- tie s6@0: None -> start
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- insert_note s8@0: + C4/8
- move s8@1/4: 1/4 -> 0
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s10@3/8: None -> stop
- tie s11@0: None -> start
- duration s12@0: 8 -> 4
- insert_note s12@1/8: + F3/4
- move s12@1/8: 1/8 -> 1/4
- insert_note s12@1/4: + Ab3/4 chord
- delete_note s12@3/4: - F3/4
- delete_note s12@3/4: - Ab3/4 chord
- tie s13@0: None -> start
- tie s13@1/8: None -> stop
- tie s14@0: None -> start

## bar 248
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- tie s5@0: None -> stop
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@3/8: None -> stop
- tie s10@1/2: None -> stop
- tie s10@5/8: None -> stop

## bar 249
- tie s1@0: None -> start
- tie s2@0: None -> start
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s6@0: None -> start
- tie s6@0: None -> start
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- tie s8@0: None -> start
- tie s8@0: None -> start
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s13@0: None -> start
- rest s14@0: - rest/8
- tie s14@0: None -> start

## bar 250
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@1/8: None -> stop
- tie s10@1/4: None -> stop
- tie s10@3/8: None -> stop
- tie s10@1/2: None -> stop
- rest s12@3/4: - rest/16
- rest s12@3/4: - rest/8
- rest s13@0: - rest/8

## bar 251
- tie s1@0: None -> start
- tie s2@0: None -> start
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s6@0: None -> start
- tie s6@0: None -> start
- tie s7@0: None -> start
- tie s7@0: None -> start
- tie s8@0: None -> start
- tie s8@0: None -> start
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s11@0: None -> start
- rest s12@3/4: - rest/16
- rest s12@3/4: - rest/8
- tie s13@0: None -> start
- rest s14@0: - rest/8
- tie s14@0: None -> start

## bar 252
- tie s1@1/4: None -> stop
- tie s2@1/4: None -> stop
- tie s3@1/4: None -> stop
- tie s3@1/4: None -> stop
- tie s4@1/4: None -> stop
- tie s6@1/4: None -> stop
- tie s7@1/4: None -> stop
- tie s9@1/4: None -> stop
- tie s10@1/8: None -> stop

## bar 253
- tie s4@0: None -> stop
- insert_note s5@1/2: + C4/8
- chord s5@3/4: False -> True
- move s5@3/4: 3/4 -> 1/2
- insert_note s6@0: + G4/24
- move s6@3/4: 3/4 -> 0
- insert_note s7@0: + C5/24
- move s7@3/4: 3/4 -> 0
- tie s8@0: None -> stop
- rest s8@1/4: + rest/8
- move s8@3/4: 3/4 -> 1/2
- rest s9@1/4: + rest/8
- move s9@3/4: 3/4 -> 1/2

## bar 254
- insert_note s6@0: + G4/24
- move s6@3/4: 3/4 -> 0
- insert_note s7@0: + C5/24
- move s7@3/4: 3/4 -> 0
- delete_note s12@0: - F4/16 chord
- delete_note s14@0: - Eb2/16

## bar 255
- tie s2@0: None -> stop
- insert_note s7@0: + D5/24
- move s7@3/4: 3/4 -> 0
- rest s8@1/4: + rest/8
- move s8@3/4: 3/4 -> 1/2
- rest s14@0: - rest/8

## bar 256
- insert_note s6@0: + G4/24
- move s6@3/4: 3/4 -> 0
- insert_note s7@0: + C5/24
- move s7@3/4: 3/4 -> 0
- duration s12@0: 16 -> 24
- rest s12@3/4: - rest/16
- rest s12@3/4: - rest/8
- rest s14@0: - rest/8

## bar 257
- insert_note s7@0: + D5/24
- move s7@3/4: 3/4 -> 0
- rest s8@1/4: + rest/8
- move s8@3/4: 3/4 -> 1/2
- rest s9@1/4: + rest/8
- move s9@3/4: 3/4 -> 1/2
- delete_note s14@0: - F2/16

## bar 258
- insert_note s6@0: + G4/24
- move s6@3/4: 3/4 -> 0
- insert_note s7@0: + C5/24
- move s7@3/4: 3/4 -> 0
- rest s8@1/4: + rest/8
- move s8@3/4: 3/4 -> 1/2
- duration s12@0: 16 -> 24
- rest s12@3/4: - rest/8
- rest s14@0: - rest/8

## bar 259
- insert_note s5@0: + Db4/8
- move s5@1/4: 1/4 -> 0
- insert_note s5@1/4: + Db4/8
- move s5@1/2: 1/2 -> 1/4
- insert_note s5@5/8: + Db4/4
- move s5@3/4: 3/4 -> 5/8
- insert_note s6@0: + C5/8
- move s6@1/4: 1/4 -> 0
- insert_note s6@1/4: + C5/8
- move s6@1/2: 1/2 -> 1/4
- insert_note s6@5/8: + C5/4
- move s6@3/4: 3/4 -> 5/8
- insert_note s7@0: + F5/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + F5/8
- move s7@1/2: 1/2 -> 1/4
- insert_note s7@5/8: + F5/4
- move s7@3/4: 3/4 -> 5/8
- rest s8@0: - rest/32
- rest s9@0: - rest/32

## bar 260
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- insert_note s4@5/8: + G4/4
- move s4@3/4: 3/4 -> 5/8
- insert_note s5@0: + Db4/8
- move s5@1/4: 1/4 -> 0
- insert_note s5@1/4: + Db4/8
- move s5@1/2: 1/2 -> 1/4
- insert_note s5@5/8: + Db4/4
- move s5@3/4: 3/4 -> 5/8
- insert_note s6@0: + C5/8
- move s6@1/4: 1/4 -> 0
- insert_note s6@1/4: + C5/8
- move s6@1/2: 1/2 -> 1/4
- insert_note s6@5/8: + C5/4
- move s6@3/4: 3/4 -> 5/8
- insert_note s7@0: + F5/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + F5/8
- move s7@1/2: 1/2 -> 1/4
- insert_note s7@5/8: + F5/4
- move s7@3/4: 3/4 -> 5/8
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 261
- split_bar: bar 261 at 1/4
- rest s3@0: - rest/32
- insert_note s4@1/4: + F4/8
- insert_note s4@1/4: + Ab4/8 chord
- rest s4@1/2: + rest/4
- insert_note s4@5/8: + F4/4
- insert_note s4@5/8: + Ab4/4 chord
- insert_note s5@0: + C4/8
- move s5@1/4: 1/4 -> 0
- insert_note s5@1/4: + C4/8
- insert_note s5@1/4: + C4/8
- rest s5@1/2: + rest/4
- insert_note s5@5/8: + C4/4
- insert_note s5@5/8: + C4/4
- insert_note s6@0: + G4/8
- move s6@1/4: 1/4 -> 0
- insert_note s6@1/4: + G4/8
- insert_note s6@1/4: + G4/8
- rest s6@1/2: + rest/4
- insert_note s6@5/8: + G4/4
- insert_note s6@5/8: + G4/4
- insert_note s7@0: + F5/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + F5/8
- insert_note s7@1/4: + F5/8
- rest s7@1/2: + rest/4
- insert_note s7@5/8: + F5/4
- insert_note s7@5/8: + F5/4
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 262
- merge_bar: bar 262 + bar 263
- rest s3@3/4: - rest/32
- move s4@3/8: 3/8 -> 1/4
- duration s4@1/4: 4 -> 8
- move s4@1/2: 1/2 -> 1/4
- duration s4@1/4: 4 -> 8
- move s4@1/4: 1/4 -> 1/2
- duration s4@1/2: 4 -> 8
- delete_note s4@9/8: - F4/8
- delete_note s4@9/8: - F4/8
- rest s4@9/8: - rest/8
- delete_note s4@9/8: - Ab4/8 chord
- delete_note s4@9/8: - Ab4/8 chord
- move s5@3/8: 3/8 -> 0
- duration s5@0: 4 -> 8
- move s5@1/2: 1/2 -> 1/4
- move s5@1/2: 1/2 -> 1/4
- move s5@3/8: 3/8 -> 1/2
- duration s5@1/2: 4 -> 8
- rest s5@3/4: - rest/8
- move s6@3/8: 3/8 -> 0
- duration s6@0: 4 -> 8
- move s6@1/2: 1/2 -> 1/4
- move s6@1/2: 1/2 -> 1/4
- move s6@3/8: 3/8 -> 1/2
- duration s6@1/2: 4 -> 8
- rest s6@3/4: - rest/8
- move s7@3/8: 3/8 -> 0
- duration s7@0: 4 -> 8
- move s7@1/2: 1/2 -> 1/4
- move s7@1/2: 1/2 -> 1/4
- move s7@3/8: 3/8 -> 1/2
- duration s7@1/2: 4 -> 8
- rest s7@3/4: - rest/8
- rest s8@3/4: - rest/32
- rest s9@3/4: - rest/32
- rest s10@3/4: - rest/32
- rest s11@3/4: - rest/32
- rest s12@3/4: - rest/32
- rest s13@3/4: - rest/32
- rest s14@3/4: - rest/32

## bar 263
- rest s3@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s14@0: - rest/32

## bar 264
- rest s3@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s14@0: - rest/32

## bar 265
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s10@0: None -> stop
- rest s14@0: - rest/32

## bar 266
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s13@0: None -> stop
- rest s14@0: - rest/32

## bar 267
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- tie s5@0: None -> stop
- insert_note s6@0: + C5/8
- move s6@1/4: 1/4 -> 0
- insert_note s6@1/4: + C5/8
- move s6@1/2: 1/2 -> 1/4
- insert_note s6@5/8: + C5/4
- move s6@3/4: 3/4 -> 5/8
- insert_note s7@0: + G4/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + G4/8
- move s7@1/2: 1/2 -> 1/4
- insert_note s7@5/8: + G4/4
- move s7@3/4: 3/4 -> 5/8
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 268
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- insert_note s6@0: + C5/8
- move s6@1/4: 1/4 -> 0
- insert_note s6@1/4: + C5/8
- move s6@1/2: 1/2 -> 1/4
- insert_note s6@5/8: + C5/4
- move s6@3/4: 3/4 -> 5/8
- insert_note s7@0: + G4/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + G4/8
- move s7@1/2: 1/2 -> 1/4
- insert_note s7@5/8: + G4/4
- move s7@3/4: 3/4 -> 5/8
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 269
- split_bar: bar 269 at 1/4
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- insert_note s4@1/4: + D4/8
- insert_note s4@1/4: + G4/8 chord
- rest s4@1/2: + rest/4
- insert_note s4@5/8: + D4/4
- insert_note s4@5/8: + G4/4 chord
- insert_note s5@0: + A3/8
- move s5@1/4: 1/4 -> 0
- insert_note s5@1/4: + A3/8
- insert_note s5@1/4: + A3/8
- rest s5@1/2: + rest/4
- insert_note s5@5/8: + A3/4
- insert_note s5@5/8: + A3/4
- insert_note s6@0: + C5/8
- move s6@1/4: 1/4 -> 0
- insert_note s6@1/4: + C5/8
- insert_note s6@1/4: + C5/8
- rest s6@1/2: + rest/4
- insert_note s6@5/8: + C5/4
- insert_note s6@5/8: + C5/4
- insert_note s7@0: + C5/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + C5/8
- insert_note s7@1/4: + C5/8
- rest s7@1/2: + rest/4
- insert_note s7@5/8: + C5/4
- insert_note s7@5/8: + C5/4
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 270
- merge_bar: bar 270 + bar 271
- rest s1@3/4: - rest/32
- rest s2@3/4: - rest/32
- rest s3@3/4: - rest/32
- move s4@3/8: 3/8 -> 1/4
- duration s4@1/4: 4 -> 8
- move s4@1/2: 1/2 -> 1/4
- duration s4@1/4: 4 -> 8
- move s4@1/4: 1/4 -> 1/2
- duration s4@1/2: 4 -> 8
- delete_note s4@9/8: - D4/8
- delete_note s4@9/8: - D4/8
- rest s4@9/8: - rest/8
- delete_note s4@9/8: - G4/8 chord
- delete_note s4@9/8: - G4/8 chord
- move s5@3/8: 3/8 -> 0
- duration s5@0: 4 -> 8
- move s5@1/2: 1/2 -> 1/4
- move s5@1/2: 1/2 -> 1/4
- move s5@3/8: 3/8 -> 1/2
- duration s5@1/2: 4 -> 8
- rest s5@3/4: - rest/8
- move s6@3/8: 3/8 -> 0
- duration s6@0: 4 -> 8
- move s6@1/2: 1/2 -> 1/4
- move s6@1/2: 1/2 -> 1/4
- move s6@3/8: 3/8 -> 1/2
- duration s6@1/2: 4 -> 8
- rest s6@3/4: - rest/8
- move s7@3/8: 3/8 -> 0
- duration s7@0: 4 -> 8
- move s7@1/2: 1/2 -> 1/4
- move s7@1/2: 1/2 -> 1/4
- move s7@3/8: 3/8 -> 1/2
- duration s7@1/2: 4 -> 8
- rest s7@3/4: - rest/8
- rest s8@3/4: - rest/32
- rest s9@3/4: - rest/32
- rest s12@3/4: - rest/32
- rest s13@3/4: - rest/32
- rest s14@3/4: - rest/32

## bar 271
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s14@0: - rest/32

## bar 272
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s14@0: - rest/32

## bar 273
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s14@0: - rest/32

## bar 274
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- insert_note s13@1/4: + E3/8
- move s13@3/4: 3/4 -> 1/2
- rest s14@0: - rest/32

## bar 275
- rest s4@0: - rest/32
- rest s5@0: - rest/32
- rest s7@0: - rest/32

## bar 276
- rest s4@0: - rest/32
- rest s7@0: - rest/32

## bar 277
- rest s4@0: - rest/32
- rest s7@0: - rest/32

## bar 279
- rest s1@0: - rest/32
- rest s3@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 280
- rest s1@0: - rest/32
- rest s3@0: - rest/32
- tie s4@0: both -> start
- tie s5@0: stop -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 281
- rest s1@0: - rest/32
- rest s3@0: - rest/32
- tie s4@0: both -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 282
- rest s1@0: - rest/32
- rest s3@0: - rest/32
- tie s4@0: both -> start
- tie s4@0: stop -> start
- tie s5@0: stop -> start
- tie s5@0: both -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 283
- rest s1@0: - rest/32
- tie s4@0: both -> start
- tie s5@0: both -> start
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 284
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 285
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- rest s14@0: - rest/32

## bar 286
- merge_bar: bar 286 + bar 287
- rest s1@0: - rest/32
- delete_note s4@3/4: - Bb4/24
- rest s6@0: - rest/32
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s12@0: - rest/32
- rest s13@0: - rest/32
- delete_note s13@-1/4: - Db3/24
- rest s14@0: - rest/32
- delete_note s14@-1/4: - D3/24

## bar 287
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s4@0: None -> start
- tie s4@0: None -> start
- rest s5@0: - rest/32
- tie s6@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- rest s11@1: - rest/8
- tie s12@0: None -> start
- tie s12@1/16: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 288
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s4@0: None -> start
- tie s4@0: None -> start
- rest s5@0: - rest/32
- tie s6@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s9@0: both -> start
- tie s11@0: None -> start
- tie s11@1/2: None -> stop
- tie s12@0: None -> start
- tie s12@1/2: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 289
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s4@0: None -> start
- tie s4@0: None -> start
- rest s5@0: - rest/32
- tie s6@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s9@0: both -> start
- tie s11@0: None -> start
- tie s11@0: None -> start
- tie s11@1/2: None -> stop
- tie s11@1/2: None -> stop
- tie s12@0: None -> start
- tie s12@1/2: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 290
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s6@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s9@0: both -> start
- tie s11@0: None -> start
- tie s11@0: None -> start
- tie s11@1/2: None -> stop
- tie s11@1/2: None -> stop
- tie s12@0: None -> start
- tie s12@1/2: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 291
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s3@1/2: None -> stop
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s4@1/2: None -> stop
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s5@1/2: None -> stop
- tie s5@1/2: None -> stop
- tie s6@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s9@0: stop -> start
- tie s10@0: None -> start
- tie s10@1/8: None -> stop
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- duration s11@5/16: 4 -> 2
- duration s11@13/16: 4 -> 2
- tie s12@0: None -> start
- tie s12@1/16: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 292
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s4@1/2: None -> stop
- tie s4@1/2: None -> stop
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s5@1/2: None -> stop
- tie s5@1/2: None -> stop
- tie s6@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s10@0: None -> start
- tie s10@1/8: None -> stop
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- tie s12@0: None -> start
- tie s12@1/16: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 293
- rest s1@0: - rest/32
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s4@1/2: None -> stop
- tie s5@0: None -> start
- tie s5@0: None -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s9@0: both -> start
- tie s10@0: None -> start
- tie s10@1/16: None -> stop
- tie s10@1/8: None -> stop
- tie s11@0: None -> start
- tie s11@1/8: None -> stop
- tie s12@0: None -> start
- tie s12@1/4: None -> stop
- accidental s12@5/8: -1 -> 0
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start
- insert_note s14@3/8: + C3/4
- move s14@5/8: 5/8 -> 1/2
- time_signature : [4, 4] -> [3, 4]

## bar 294
- tie s1@1/2: stop -> None
- tie s2@0: stop -> start
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s3@3/8: None -> stop
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s4@1/4: None -> stop
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s5@1/8: None -> stop
- tie s5@1/4: None -> stop
- tie s5@1/4: None -> stop
- tie s6@0: stop -> start
- tie s6@0: stop -> start
- tie s6@1/4: None -> stop
- rest s7@0: - rest/32
- tie s8@0: None -> start
- tie s8@0: None -> start
- duration s9@0: 32 -> 30
- tie s9@0: stop -> start
- tie s10@0: None -> start
- tie s10@1/16: None -> stop
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- tie s12@0: None -> start
- tie s12@1/16: None -> stop
- tie s13@0: None -> start
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 295
- tie s1@1/2: stop -> None
- tie s3@1/2: stop -> None
- pitch s5@5/8: F4 -> G4
- insert_note s8@5/8: + G4/4
- move s8@3/4: 3/4 -> 5/8
- insert_note s8@3/4: + E4/4
- move s8@7/8: 7/8 -> 3/4
- insert_note s8@7/8: + G4/4
- move s8@1: 1 -> 7/8
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s10@1/16: None -> stop
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- chord s12@1/2: True -> False
- tie s12@1/2: stop -> None
- delete_note s12@1/2: - F#4/16
- tie s13@5/8: None -> stop
- tie s14@1/2: stop -> None
- time_signature : [4, 4] -> [3, 4]

## bar 296
- tie s1@1/2: stop -> None
- tie s3@1/2: stop -> None
- insert_note s8@5/8: + G4/4
- move s8@3/4: 3/4 -> 5/8
- insert_note s8@3/4: + E4/4
- move s8@7/8: 7/8 -> 3/4
- insert_note s8@7/8: + G4/4
- move s8@1: 1 -> 7/8
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s10@1/16: None -> stop
- duration s10@5/16: 4 -> 2
- duration s10@9/16: 4 -> 2
- duration s10@5/8: 4 -> 2
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- tie s12@1/2: stop -> None
- tie s14@1/2: stop -> None
- time_signature : [4, 4] -> [3, 4]

## bar 297
- insert_note s8@1/8: + G4/4
- move s8@1/4: 1/4 -> 1/8
- insert_note s8@1/4: + E4/4
- move s8@3/8: 3/8 -> 1/4
- insert_note s8@3/8: + G4/4
- move s8@1/2: 1/2 -> 3/8
- insert_note s8@5/8: + G4/4
- move s8@3/4: 3/4 -> 5/8
- insert_note s8@3/4: + E4/4
- move s8@7/8: 7/8 -> 3/4
- insert_note s8@7/8: + G4/4
- move s8@1: 1 -> 7/8
- tie s9@0: None -> stop
- duration s10@9/16: 4 -> 2
- duration s10@5/8: 4 -> 2
- time_signature : [4, 4] -> [3, 4]

## bar 298
- insert_note s8@1/8: + G4/4
- move s8@1/4: 1/4 -> 1/8
- insert_note s8@1/4: + E4/4
- move s8@3/8: 3/8 -> 1/4
- insert_note s8@3/8: + G4/4
- move s8@1/2: 1/2 -> 3/8
- insert_note s8@5/8: + G4/4
- move s8@3/4: 3/4 -> 5/8
- insert_note s8@3/4: + E4/4
- move s8@7/8: 7/8 -> 3/4
- insert_note s8@7/8: + G4/4
- move s8@1: 1 -> 7/8
- duration s10@1/16: 4 -> 2
- duration s10@1/8: 4 -> 2
- duration s10@5/16: 4 -> 2
- duration s10@1/2: 4 -> 2
- duration s10@9/16: 4 -> 2
- duration s10@13/16: 4 -> 2
- rest s12@1/2: - rest/8
- duration s12@1/2: 8 -> 16
- time_signature : [4, 4] -> [3, 4]

## bar 299
- insert_note s3@1/8: + G5/4
- move s3@1/4: 1/4 -> 1/8
- insert_note s3@1/4: + F5/4
- move s3@3/8: 3/8 -> 1/4
- insert_note s3@3/8: + E5/4
- move s3@1/2: 1/2 -> 3/8
- insert_note s3@1/2: + F5/4
- move s3@5/8: 5/8 -> 1/2
- insert_note s3@5/8: + E5/4
- move s3@3/4: 3/4 -> 5/8
- insert_note s3@3/4: + D5/4
- move s3@7/8: 7/8 -> 3/4
- insert_note s3@7/8: + C#5/4
- move s3@1: 1 -> 7/8
- insert_note s4@7/8: + D#5/4
- move s4@1: 1 -> 7/8
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + D5/4
- move s7@3/8: 3/8 -> 1/4
- insert_note s7@3/8: + D5/4
- move s7@1/2: 1/2 -> 3/8
- insert_note s7@1/2: + D5/8
- move s7@3/4: 3/4 -> 1/2
- insert_note s7@3/4: + D5/4
- move s7@7/8: 7/8 -> 3/4
- insert_note s7@7/8: + D5/4
- move s7@1: 1 -> 7/8
- time_signature : [4, 4] -> [3, 4]

## bar 300
- accidental s1@1/4: 0 -> -1
- accidental s1@1/2: 0 -> -1
- accidental s2@1/4: 0 -> -1
- accidental s2@1/2: 0 -> -1
- insert_note s3@0: + D5/4
- move s3@1/8: 1/8 -> 0
- tie s3@1/8: None -> stop
- accidental s3@1/4: 0 -> -1
- accidental s3@1/4: 0 -> -1
- accidental s3@1/2: 0 -> -1
- accidental s3@1/2: 0 -> -1
- insert_note s4@0: + E5/4
- move s4@1/8: 1/8 -> 0
- insert_note s4@1/8: + D5/4
- move s4@1/4: 1/4 -> 1/8
- insert_note s4@1/4: + C5/4
- move s4@3/8: 3/8 -> 1/4
- insert_note s4@3/8: + B4/4
- move s4@1/2: 1/2 -> 3/8
- insert_note s4@1/2: + C5/4
- move s4@5/8: 5/8 -> 1/2
- insert_note s4@5/8: + A4/4
- move s4@3/4: 3/4 -> 5/8
- insert_note s4@3/4: + D5/4
- move s4@7/8: 7/8 -> 3/4
- insert_note s4@7/8: + D5/4
- move s4@1: 1 -> 7/8
- tie s5@1/4: None -> stop
- insert_note s7@0: + E5/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + E5/4
- move s7@3/8: 3/8 -> 1/4
- insert_note s7@3/8: + E5/4
- move s7@1/2: 1/2 -> 3/8
- insert_note s7@1/2: + E5/8
- move s7@3/4: 3/4 -> 1/2
- insert_note s7@3/4: + E5/4
- move s7@7/8: 7/8 -> 3/4
- insert_note s7@7/8: + E5/4
- move s7@1: 1 -> 7/8
- accidental s10@5/16: 0 -> -1
- accidental s10@1/2: 0 -> -1
- accidental s10@9/16: 0 -> -1
- accidental s11@5/16: 0 -> -1
- tie s13@1/4: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 301
- tie s1@0: None -> start
- pitch s1@1/2: D6 -> F6
- pitch s1@5/8: D6 -> E6
- tie s3@1/2: stop -> None
- insert_note s5@0: + F4/16 tie=start
- chord s5@1/2: False -> True
- move s5@1/2: 1/2 -> 0
- tie s5@0: None -> start
- move s5@1: 1 -> 1/2
- duration s5@1/2: 16 -> 4
- tie s5@1/2: None -> stop
- insert_note s5@1/2: + A4/4 chord tie=stop
- insert_note s5@5/8: + C4/4
- insert_note s5@5/8: + G4/4 chord
- insert_note s5@3/4: + A3/4
- insert_note s5@3/4: + F4/4 chord
- insert_note s5@7/8: + C4/4
- insert_note s5@7/8: + G4/4 chord
- tie s6@1/2: stop -> None
- insert_note s8@5/8: + G4/4
- move s8@3/4: 3/4 -> 5/8
- insert_note s8@3/4: + E4/4
- move s8@7/8: 7/8 -> 3/4
- insert_note s8@7/8: + G4/4
- move s8@1: 1 -> 7/8
- tie s10@0: None -> start
- duration s10@1/16: 4 -> 2
- duration s10@1/4: 4 -> 2
- duration s10@5/16: 4 -> 2
- duration s10@3/8: 4 -> 2
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- tie s12@0: None -> start
- tie s12@1/16: None -> stop
- tie s14@1/2: stop -> None
- time_signature : [4, 4] -> [3, 4]

## bar 302
- tie s1@1/2: stop -> None
- tie s3@1/2: stop -> None
- insert_note s8@5/8: + G4/4
- move s8@3/4: 3/4 -> 5/8
- insert_note s8@3/4: + E4/4
- move s8@7/8: 7/8 -> 3/4
- insert_note s8@7/8: + G4/4
- move s8@1: 1 -> 7/8
- tie s10@0: None -> start
- tie s10@1/16: None -> stop
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- tie s12@1/2: stop -> None
- tie s14@1/2: stop -> None
- time_signature : [4, 4] -> [3, 4]

## bar 303
- insert_note s8@1/8: + G4/4
- move s8@1/4: 1/4 -> 1/8
- insert_note s8@1/4: + E4/4
- move s8@3/8: 3/8 -> 1/4
- insert_note s8@3/8: + G4/4
- move s8@1/2: 1/2 -> 3/8
- insert_note s8@5/8: + G4/4
- move s8@3/4: 3/4 -> 5/8
- insert_note s8@3/4: + E4/4
- move s8@7/8: 7/8 -> 3/4
- insert_note s8@7/8: + G4/4
- move s8@1: 1 -> 7/8
- duration s9@1/2: 4/3 -> 2
- duration s9@9/16: 8/3 -> 2
- duration s10@9/16: 4 -> 2
- time_signature : [4, 4] -> [3, 4]

## bar 304
- insert_note s8@1/8: + G4/4
- move s8@1/4: 1/4 -> 1/8
- insert_note s8@1/4: + E4/4
- move s8@3/8: 3/8 -> 1/4
- insert_note s8@3/8: + G4/4
- move s8@1/2: 1/2 -> 3/8
- insert_note s8@5/8: + G4/4
- move s8@3/4: 3/4 -> 5/8
- insert_note s8@3/4: + E4/4
- move s8@7/8: 7/8 -> 3/4
- insert_note s8@7/8: + G4/4
- move s8@1: 1 -> 7/8
- duration s9@1/8: 8/3 -> 2
- duration s9@3/16: 4 -> 2
- duration s9@1/4: 16/3 -> 8
- duration s9@5/8: 8/3 -> 2
- duration s9@11/16: 4/3 -> 2
- time_signature : [4, 4] -> [3, 4]

## bar 305
- insert_note s3@1/8: + G5/4
- move s3@1/4: 1/4 -> 1/8
- insert_note s3@1/4: + F5/4
- move s3@3/8: 3/8 -> 1/4
- insert_note s3@3/8: + E5/4
- move s3@1/2: 1/2 -> 3/8
- insert_note s3@1/2: + F5/4
- move s3@5/8: 5/8 -> 1/2
- insert_note s3@5/8: + E5/4
- move s3@3/4: 3/4 -> 5/8
- insert_note s3@3/4: + D5/4
- move s3@7/8: 7/8 -> 3/4
- insert_note s3@7/8: + C#5/4
- move s3@1: 1 -> 7/8
- insert_note s4@7/8: + D#5/4
- move s4@1: 1 -> 7/8
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + D5/4
- move s7@3/8: 3/8 -> 1/4
- insert_note s7@3/8: + D5/4
- move s7@1/2: 1/2 -> 3/8
- insert_note s7@1/2: + D5/8
- move s7@3/4: 3/4 -> 1/2
- insert_note s7@3/4: + D5/4
- move s7@7/8: 7/8 -> 3/4
- insert_note s7@7/8: + D5/4
- move s7@1: 1 -> 7/8
- time_signature : [4, 4] -> [3, 4]

## bar 306
- accidental s1@1/4: 0 -> -1
- accidental s1@1/2: 0 -> -1
- accidental s2@1/4: 0 -> -1
- accidental s2@1/2: 0 -> -1
- insert_note s3@0: + D5/4
- move s3@1/8: 1/8 -> 0
- pitch s3@1/4: B5 -> B4
- accidental s3@1/4: 0 -> -1
- pitch s3@3/8: B4 -> B5
- move s3@3/8: 3/8 -> 1/4
- pitch s3@3/8: A5 -> A4
- pitch s3@3/8: A4 -> A5
- pitch s3@5/8: G5 -> B4
- accidental s3@5/8: 0 -> -1
- move s3@5/8: 5/8 -> 1/2
- accidental s3@1/2: 0 -> -1
- pitch s3@5/8: B4 -> G4
- pitch s3@5/8: C6 -> G5
- pitch s3@3/4: G4 -> C5
- pitch s3@1: C5 -> C6
- move s3@1: 1 -> 7/8
- insert_note s4@0: + E5/4
- move s4@1/8: 1/8 -> 0
- insert_note s4@1/8: + D5/4
- move s4@1/4: 1/4 -> 1/8
- insert_note s4@1/4: + C5/4
- move s4@3/8: 3/8 -> 1/4
- insert_note s4@3/8: + B4/4
- move s4@1/2: 1/2 -> 3/8
- insert_note s4@1/2: + C5/4
- move s4@5/8: 5/8 -> 1/2
- insert_note s4@5/8: + A4/4
- move s4@3/4: 3/4 -> 5/8
- insert_note s4@3/4: + D5/4
- move s4@7/8: 7/8 -> 3/4
- insert_note s4@7/8: + D5/4
- move s4@1: 1 -> 7/8
- insert_note s7@0: + E5/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/4: + E5/4
- move s7@3/8: 3/8 -> 1/4
- insert_note s7@3/8: + E5/4
- move s7@1/2: 1/2 -> 3/8
- insert_note s7@1/2: + E5/8
- move s7@3/4: 3/4 -> 1/2
- insert_note s7@3/4: + E5/4
- move s7@7/8: 7/8 -> 3/4
- insert_note s7@7/8: + E5/4
- move s7@1: 1 -> 7/8
- duration s8@3/8: 8/3 -> 4
- chord s8@1/2: False -> True
- move s8@1/2: 1/2 -> 3/8
- move s8@5/8: 5/8 -> 1/2
- duration s8@1/2: 16/3 -> 8
- move s8@17/24: 17/24 -> 1/2
- duration s8@1/2: 16/3 -> 8
- accidental s10@1/4: 0 -> -1
- accidental s10@5/16: 0 -> -1
- accidental s10@1/2: 0 -> -1
- accidental s10@9/16: 0 -> -1
- accidental s11@5/16: 0 -> -1
- time_signature : [4, 4] -> [3, 4]

## bar 307
- insert_note s4@0: + G4/8
- move s4@1/4: 1/4 -> 0
- insert_note s5@0: + F4/8
- move s5@1/4: 1/4 -> 0
- insert_note s5@1/4: + Eb4/8
- move s5@1/2: 1/2 -> 1/4
- insert_note s5@1/2: + D4/8
- move s5@3/4: 3/4 -> 1/2
- insert_note s5@3/4: + F#4/8
- move s5@1: 1 -> 3/4
- insert_note s6@0: + C5/12
- move s6@3/8: 3/8 -> 0
- insert_note s7@0: + D5/12
- move s7@3/8: 3/8 -> 0
- tie s12@3/4: None -> stop
- pitch s13@0: B3 -> F4
- accidental s13@0: -1 -> 0
- clef s13@0: bass -> tenor
- pitch s13@1/4: A3 -> E4
- pitch s13@1/2: G3 -> D4
- pitch s13@3/4: B3 -> F4
- time_signature : [4, 4] -> [3, 4]

## bar 308
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s4@0: - rest/32
- insert_note s5@0: + G4/8
- pitch s5@1/4: C4 -> G4
- move s5@1/4: 1/4 -> 0
- clef s5@0: bass -> tenor
- insert_note s5@1/4: + Db4/8
- pitch s5@1/2: G3 -> D4
- move s5@1/2: 1/2 -> 1/4
- insert_note s5@1/2: + C4/8
- pitch s5@3/4: F3 -> C4
- move s5@3/4: 3/4 -> 1/2
- insert_note s5@3/4: + E4/8
- pitch s5@1: A3 -> E4
- move s5@1: 1 -> 3/4
- insert_note s6@0: + D5/12
- move s6@3/8: 3/8 -> 0
- insert_note s7@0: + E5/12
- move s7@3/8: 3/8 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/32
- pitch s13@0: C4 -> G4
- pitch s13@1/4: G3 -> D4
- pitch s13@1/2: F3 -> C4
- pitch s13@3/4: A3 -> E4
- rest s14@0: - rest/32
- time_signature : [4, 4] -> [3, 4]

## bar 309
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- pitch s5@0: B3 -> F4
- pitch s5@1/4: A3 -> E4
- pitch s5@1/2: G3 -> D4
- pitch s5@3/4: B3 -> F4
- insert_note s6@0: + C5/12
- move s6@3/8: 3/8 -> 0
- insert_note s7@0: + D5/12
- move s7@3/8: 3/8 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/32
- pitch s13@0: B3 -> F4
- pitch s13@1/4: A3 -> E4
- pitch s13@1/2: G3 -> D4
- pitch s13@3/4: B3 -> F4
- rest s14@0: - rest/32
- time_signature : [4, 4] -> [3, 4]

## bar 310
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- insert_note s6@0: + D5/12
- move s6@3/8: 3/8 -> 0
- insert_note s7@0: + E5/12
- move s7@3/8: 3/8 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s11@0: - rest/32
- rest s14@0: - rest/32
- time_signature : [4, 4] -> [3, 4]

## bar 311
- rest s1@0: - rest/32
- insert_note s2@2/3: + Bb5/4/3
- move s2@3/4: 3/4 -> 17/24
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- insert_note s6@0: + C5/12
- move s6@3/8: 3/8 -> 0
- insert_note s7@0: + D5/12
- move s7@3/8: 3/8 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- accidental s13@1/2: -1 -> 0
- rest s14@0: - rest/32
- time_signature : [4, 4] -> [3, 4]

## bar 312
- rest s1@0: - rest/32
- insert_note s2@2/3: + A5/4/3
- move s2@3/4: 3/4 -> 17/24
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- insert_note s6@0: + D5/12
- move s6@3/8: 3/8 -> 0
- insert_note s7@0: + E5/12
- move s7@3/8: 3/8 -> 0
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- clef s13@0: bass -> tenor
- rest s14@0: - rest/32
- time_signature : [4, 4] -> [3, 4]

## bar 313
- insert_note s5@2/3: + Bb3/4/3
- move s5@3/4: 3/4 -> 17/24
- insert_note s6@0: + C5/12
- move s6@3/8: 3/8 -> 0
- insert_note s6@1/2: + C5/4
- move s6@5/8: 5/8 -> 1/2
- insert_note s7@0: + D5/12
- move s7@3/8: 3/8 -> 0
- insert_note s7@1/2: + D5/4
- move s7@5/8: 5/8 -> 1/2
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- clef s13@0: tenor -> bass
- insert_note s14@1/2: + D3/8
- move s14@1: 1 -> 3/4
- time_signature : [4, 4] -> [3, 4]

## bar 314
- insert_note s6@0: + D5/12
- move s6@3/8: 3/8 -> 0
- insert_note s6@1/2: + D5/4
- move s6@5/8: 5/8 -> 1/2
- insert_note s7@0: + E5/12
- move s7@3/8: 3/8 -> 0
- insert_note s7@1/2: + E5/4
- move s7@5/8: 5/8 -> 1/2
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- tie s12@1/4: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 315
- accidental s5@1/2: -1 -> 0
- insert_note s6@0: + C5/4
- move s6@1/8: 1/8 -> 0
- insert_note s6@1/8: + C5/4
- move s6@1/4: 1/4 -> 1/8
- insert_note s6@1/2: + C5/4
- move s6@5/8: 5/8 -> 1/2
- insert_note s6@5/8: + C5/4
- move s6@3/4: 3/4 -> 5/8
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- accidental s10@5/6: 0 -> 1
- accidental s10@11/12: 0 -> 1
- accidental s11@5/6: 0 -> 1
- accidental s11@11/12: 0 -> 1
- time_signature : [4, 4] -> [3, 4]

## bar 316
- accidental s1@1/2: -1 -> 0
- tie s5@1/4: None -> stop
- insert_note s6@0: + D5/4
- move s6@1/8: 1/8 -> 0
- insert_note s6@1/8: + D5/4
- move s6@1/4: 1/4 -> 1/8
- insert_note s6@1/2: + D5/4
- move s6@5/8: 5/8 -> 1/2
- insert_note s6@5/8: + D5/4
- move s6@3/4: 3/4 -> 5/8
- accidental s10@3/4: 1 -> 0
- duration s10@3/4: 4 -> 8/3
- duration s10@5/6: 4 -> 8/3
- duration s10@11/12: 4 -> 8/3
- tie s12@1/2: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 317
- insert_note s4@0: + G4/16
- move s4@1/2: 1/2 -> 0
- insert_note s4@1/2: + A4/16
- move s4@1: 1 -> 1/2
- insert_note s5@0: + F3/16
- move s5@1/2: 1/2 -> 0
- accidental s10@0: 1 -> 0
- accidental s10@1/12: 1 -> 0
- accidental s10@1/6: 1 -> 0
- accidental s10@1/4: 1 -> 0
- accidental s10@1/3: 1 -> 0
- accidental s10@5/12: 1 -> 0
- time_signature : [4, 4] -> [3, 4]

## bar 318
- insert_note s4@0: + B4/16
- move s4@1/2: 1/2 -> 0
- insert_note s4@1/2: + C5/16
- move s4@1: 1 -> 1/2
- time_signature : [4, 4] -> [3, 4]

## bar 319
- tie s1@0: None -> start
- tie s2@0: None -> start
- tie s3@0: None -> start
- tie s3@0: None -> start
- insert_note s4@0: + C#5/8
- move s4@1/4: 1/4 -> 0
- insert_note s4@1/4: + D5/24 tie=start
- move s4@1: 1 -> 1/4
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s6@0: None -> start
- tie s6@0: None -> start
- tie s8@0: None -> start
- tie s8@0: None -> start
- tie s8@1/8: None -> stop
- tie s8@1/8: None -> stop
- tie s8@1/4: None -> start
- tie s8@1/4: None -> start
- move s8@5/12: 5/12 -> 3/8
- duration s8@3/8: 8/3 -> 4
- tie s8@3/8: None -> stop
- move s8@11/24: 11/24 -> 3/8
- duration s8@3/8: 8/3 -> 4
- tie s8@3/8: None -> stop
- tie s9@0: None -> start
- accidental s10@0: -1 -> 0
- tie s10@0: None -> start
- accidental s10@1/12: -1 -> 0
- tie s10@1/12: None -> stop
- accidental s10@1/6: -1 -> 0
- tie s10@1/4: None -> start
- tie s10@1/3: None -> stop
- tie s11@0: None -> start
- tie s11@1/12: None -> stop
- tie s11@1/4: None -> start
- tie s11@1/3: None -> stop
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 320
- tie s1@0: stop -> None
- tie s2@0: stop -> None
- tie s3@0: stop -> None
- insert_note s4@0: + D5/32 tie=stop
- move s4@1: 1 -> 0
- tie s6@0: stop -> None
- tie s6@0: stop -> None
- duration s9@0: 64/3 -> 30
- tie s9@0: None -> stop
- delete_note s9@15/16: - D5/8/3
- delete_note s9@15/16: - C5/4
- rest s9@15/16: - rest/4
- duration s10@1/2: 4 -> 8/3
- insert_note s10@7/12: + C7/8/3
- pitch s10@17/24: A6 -> C7
- move s10@17/24: 17/24 -> 2/3
- pitch s10@3/4: A6 -> C7
- duration s10@3/4: 4 -> 8/3
- insert_note s10@5/6: + C7/8/3
- pitch s10@11/12: A6 -> C7
- rest s10@1: - rest/4/3
- tie s12@0: stop -> None
- tie s14@0: stop -> None
- time_signature : [4, 4] -> [3, 4]

## bar 321
- time_signature : [4, 4] -> [3, 4]

## bar 322
- time_signature : [4, 4] -> [3, 4]

## bar 323
- insert_note s3@0: + F5/12
- move s3@3/8: 3/8 -> 0
- insert_note s3@3/8: + F5/4
- move s3@1/2: 1/2 -> 3/8
- insert_note s3@1/2: + G5/12
- move s3@7/8: 7/8 -> 1/2
- insert_note s3@7/8: + G5/4
- move s3@1: 1 -> 7/8
- insert_note s4@0: + G4/12
- move s4@3/8: 3/8 -> 0
- insert_note s4@3/8: + G4/4
- move s4@1/2: 1/2 -> 3/8
- insert_note s4@1/2: + A4/12
- move s4@7/8: 7/8 -> 1/2
- insert_note s4@7/8: + A4/4
- move s4@1: 1 -> 7/8
- insert_note s5@0: + F3/12
- move s5@3/8: 3/8 -> 0
- insert_note s5@3/8: + F3/4
- move s5@1/2: 1/2 -> 3/8
- time_signature : [4, 4] -> [3, 4]

## bar 324
- insert_note s3@0: + A5/12
- move s3@3/8: 3/8 -> 0
- insert_note s3@3/8: + A5/4
- move s3@1/2: 1/2 -> 3/8
- insert_note s3@1/2: + Bb5/12
- move s3@7/8: 7/8 -> 1/2
- insert_note s3@7/8: + Bb5/4
- move s3@1: 1 -> 7/8
- insert_note s4@0: + B4/12
- move s4@3/8: 3/8 -> 0
- insert_note s4@3/8: + B4/4
- move s4@1/2: 1/2 -> 3/8
- insert_note s4@1/2: + C5/12
- move s4@7/8: 7/8 -> 1/2
- insert_note s4@7/8: + C5/4
- move s4@1: 1 -> 7/8
- time_signature : [4, 4] -> [3, 4]

## bar 325
- tie s1@1/4: None -> start
- tie s2@1/4: None -> start
- tie s3@0: None -> stop
- tie s3@1/4: None -> start
- tie s3@1/4: None -> start
- insert_note s4@0: + C#5/8
- move s4@1/4: 1/4 -> 0
- insert_note s4@1/4: + D5/24 tie=start
- move s4@1: 1 -> 1/4
- tie s4@1/4: None -> start
- tie s5@0: None -> stop
- tie s5@0: None -> stop
- tie s5@1/4: None -> start
- tie s5@1/4: None -> start
- tie s6@1/4: None -> start
- tie s6@1/4: None -> start
- tie s7@1/4: None -> start
- tie s8@1/4: None -> start
- tie s8@1/4: None -> start
- tie s8@3/8: None -> stop
- tie s8@3/8: None -> stop
- tie s9@1/4: None -> start
- delete_note s9@1/2: - E5/4
- delete_note s9@1/2: - E5/4
- rest s9@1/2: - rest/8
- accidental s10@0: -1 -> 0
- accidental s10@1/12: -1 -> 0
- accidental s10@1/6: -1 -> 0
- duration s10@1/4: 4 -> 8/3
- tie s10@1/4: None -> start
- insert_note s10@1/3: + C7/8/3 tie=stop
- duration s10@5/12: 4 -> 8/3
- pitch s10@1/2: A6 -> C7
- duration s10@1/2: 4 -> 8/3
- insert_note s10@7/12: + C7/8/3
- move s10@17/24: 17/24 -> 2/3
- pitch s10@11/12: B6 -> C7
- accidental s10@11/12: -1 -> 0
- tie s11@1/4: None -> start
- tie s11@1/3: None -> stop
- tie s12@1/4: None -> start
- tie s13@0: None -> stop
- tie s13@1/4: None -> start
- tie s14@1/4: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 326
- tie s2@0: None -> start
- tie s3@0: None -> start
- tie s3@0: None -> start
- insert_note s4@0: + D5/32 tie=stop
- move s4@1: 1 -> 0
- tie s4@0: None -> stop
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s6@0: None -> start
- tie s6@0: None -> start
- tie s7@0: None -> start
- tie s8@0: None -> start
- tie s8@0: None -> start
- tie s8@1/8: None -> stop
- tie s8@1/8: None -> stop
- duration s9@0: 32 -> 30
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s10@1/12: None -> stop
- pitch s10@1/6: A6 -> C7
- pitch s10@5/12: A6 -> C7
- pitch s10@1/2: A6 -> C7
- pitch s10@7/12: A6 -> C7
- pitch s10@2/3: A6 -> C7
- pitch s10@3/4: A6 -> C7
- pitch s10@5/6: A6 -> C7
- pitch s10@11/12: A6 -> C7
- tie s11@0: None -> start
- tie s11@1/12: None -> stop
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 327
- tie s1@0: stop -> None
- tie s6@0: None -> stop
- tie s9@0: None -> stop
- tie s11@3/4: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 328
- tie s11@3/4: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 329
- tie s1@1/2: None -> start
- tie s3@1/2: None -> start
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- tie s6@3/4: None -> stop
- insert_note s7@0: + D5/24
- move s7@3/4: 3/4 -> 0
- tie s9@1/2: None -> start
- tie s10@1/2: None -> start
- tie s10@7/12: None -> stop
- tie s11@1/2: None -> start
- tie s11@7/12: None -> stop
- tie s12@0: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 330
- tie s2@0: None -> start
- tie s2@1/4: None -> stop
- tie s2@1/2: None -> stop
- tie s5@0: None -> start
- tie s5@1/4: None -> stop
- tie s6@0: None -> start
- tie s6@1/4: None -> stop
- rest s7@0: - rest/32
- tie s8@0: None -> start
- tie s8@0: None -> start
- insert_note s8@1/2: + E4/8
- move s8@3/4: 3/4 -> 1/2
- rest s9@0: - rest/32
- tie s10@0: None -> start
- tie s10@1/12: None -> stop
- duration s10@1/4: 4 -> 8/3
- duration s10@1/3: 4 -> 8/3
- tie s11@0: None -> start
- tie s11@1/12: None -> stop
- duration s11@1/4: 4 -> 8/3
- duration s11@1/3: 4 -> 8/3
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s13@1/2: None -> stop
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 331
- tie s1@0: stop -> None
- tie s2@0: None -> stop
- tie s3@0: stop -> None
- tie s3@0: stop -> None
- tie s4@0: stop -> None
- tie s5@0: None -> stop
- insert_note s7@0: + D5/24
- move s7@3/4: 3/4 -> 0
- tie s9@0: None -> stop
- tie s9@1/2: None -> start
- tie s10@1/2: None -> start
- tie s10@7/12: None -> stop
- tie s11@1/2: None -> start
- tie s11@1/2: None -> start
- tie s11@7/12: None -> stop
- tie s11@7/12: None -> stop
- tie s13@0: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 332
- tie s1@0: both -> start
- tie s2@0: None -> start
- tie s2@1/4: None -> stop
- tie s3@0: both -> start
- tie s3@0: both -> start
- tie s4@0: both -> start
- tie s4@0: both -> start
- tie s5@0: None -> start
- tie s5@1/4: None -> stop
- tie s6@0: None -> start
- rest s7@0: - rest/32
- tie s8@0: None -> start
- tie s8@0: None -> start
- insert_note s8@1/2: + E4/8
- move s8@3/4: 3/4 -> 1/2
- rest s9@0: - rest/32
- delete_note s10@0: - D5/8
- duration s10@0: 24 -> 16
- tie s10@0: None -> start
- delete_note s10@1/2: - D5/8
- tie s10@1/2: None -> stop
- duration s11@0: 24 -> 16
- tie s11@0: None -> start
- rest s11@0: - rest/16
- chord s11@0: False -> True
- duration s11@0: 24 -> 16
- tie s11@0: None -> start
- move s11@3/4: 3/4 -> 1/2
- tie s11@1/2: None -> stop
- move s11@3/4: 3/4 -> 1/2
- tie s11@1/2: None -> stop
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 333
- tie s1@0: stop -> None
- tie s2@0: None -> stop
- tie s3@0: stop -> None
- tie s3@0: stop -> None
- tie s5@0: None -> stop
- insert_note s7@0: + D5/16
- move s7@1/2: 1/2 -> 0
- insert_note s7@1/2: + D5/16
- move s7@1: 1 -> 1/2
- tie s9@0: None -> stop
- delete_note s10@0: - D5/16
- delete_note s10@1/2: - D5/16
- duration s11@0: 24 -> 16
- rest s11@0: - rest/16
- chord s11@0: False -> True
- duration s11@0: 24 -> 16
- move s11@3/4: 3/4 -> 1/2
- move s11@3/4: 3/4 -> 1/2
- tie s13@0: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 334
- rest s7@0: - rest/32
- insert_note s8@0: + G4/24
- move s8@3/4: 3/4 -> 0
- delete_note s10@0: - D5/8
- duration s10@0: 24 -> 16
- delete_note s10@1/2: - D5/8
- delete_note s11@0: - A4/24
- duration s11@0: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@1/2: 24 -> 16
- duration s11@1/2: 24 -> 16
- rest s11@1: - rest/8
- time_signature : [4, 4] -> [3, 4]

## bar 335
- insert_note s7@0: + D5/16
- move s7@1/2: 1/2 -> 0
- insert_note s7@1/2: + D5/16
- move s7@1: 1 -> 1/2
- delete_note s10@0: - D5/16
- duration s10@0: 24 -> 16
- delete_note s10@1/2: - D5/16
- duration s10@1/2: 24 -> 16
- rest s10@1: - rest/8
- duration s11@0: 24 -> 16
- rest s11@0: - rest/16
- chord s11@0: False -> True
- duration s11@0: 24 -> 16
- move s11@3/4: 3/4 -> 1/2
- move s11@3/4: 3/4 -> 1/2
- time_signature : [4, 4] -> [3, 4]

## bar 336
- rest s7@0: - rest/32
- insert_note s8@0: + G4/24
- move s8@3/4: 3/4 -> 0
- duration s10@0: 24 -> 16
- duration s10@1/2: 24 -> 16
- rest s10@1: - rest/8
- duration s11@0: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@1/2: 8 -> 16
- duration s11@1/2: 8 -> 16
- time_signature : [4, 4] -> [3, 4]

## bar 337
- insert_note s7@0: + D5/16
- move s7@1/2: 1/2 -> 0
- insert_note s7@1/2: + D5/16
- move s7@1: 1 -> 1/2
- duration s10@0: 24 -> 16
- duration s10@1/2: 24 -> 16
- rest s10@1: - rest/8
- delete_note s11@0: - Bb4/16
- duration s11@0: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@1/2: 24 -> 16
- duration s11@1/2: 24 -> 16
- time_signature : [4, 4] -> [3, 4]

## bar 338
- rest s7@0: - rest/32
- insert_note s8@0: + G4/24
- move s8@3/4: 3/4 -> 0
- delete_note s10@0: - D5/16
- duration s10@0: 24 -> 16
- duration s10@1/2: 24 -> 16
- rest s10@1: - rest/8
- duration s11@0: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@1/2: 24 -> 16
- duration s11@1/2: 24 -> 16
- time_signature : [4, 4] -> [3, 4]

## bar 339
- rest s7@0: - rest/32
- insert_note s8@0: + G4/24
- move s8@3/4: 3/4 -> 0
- rest s9@1/2: + rest/8
- move s9@1: 1 -> 3/4
- duration s10@0: 24 -> 16
- duration s10@1/2: 24 -> 16
- rest s10@1: - rest/8
- duration s11@0: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@1/2: 24 -> 16
- duration s11@1/2: 24 -> 16
- time_signature : [4, 4] -> [3, 4]

## bar 340
- insert_note s5@0: + C4/24
- move s5@3/4: 3/4 -> 0
- insert_note s5@3/4: + C3/8
- move s5@1: 1 -> 3/4
- insert_note s6@0: + G5/24
- move s6@3/4: 3/4 -> 0
- insert_note s6@3/4: + G4/8
- move s6@1: 1 -> 3/4
- rest s7@0: - rest/32
- insert_note s8@0: + G4/24
- move s8@3/4: 3/4 -> 0
- rest s9@1/2: + rest/8
- move s9@1: 1 -> 3/4
- duration s10@0: 24 -> 16
- duration s10@1/2: 24 -> 16
- rest s10@1: - rest/8
- duration s11@0: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@1/2: 24 -> 16
- duration s11@1/2: 24 -> 16
- time_signature : [4, 4] -> [3, 4]

## bar 341
- tie s1@0: None -> start
- tie s1@3/8: None -> stop
- tie s1@7/8: None -> stop
- tie s2@0: None -> start
- tie s3@0: None -> start
- pitch s3@0: B5 -> C6
- accidental s3@0: -1 -> 0
- tie s3@0: None -> start
- tie s4@0: None -> start
- tie s4@0: None -> start
- insert_note s5@0: + C4/32 tie=start
- move s5@1: 1 -> 0
- tie s5@0: None -> start
- move s6@1: 1 -> 0
- tie s6@0: stop -> start
- rest s7@0: - rest/32
- insert_note s8@0: + G4/32 tie=start
- move s8@1: 1 -> 0
- tie s8@0: None -> start
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s10@1/16: None -> stop
- tie s11@0: None -> start
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s12@1/16: None -> stop
- tie s13@0: None -> start
- tie s13@1/8: None -> stop
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 342
- tie s1@0: None -> stop
- tie s4@0: None -> stop
- insert_note s5@0: + C4/32 tie=stop
- move s5@1: 1 -> 0
- tie s5@0: None -> stop
- tie s6@0: None -> stop
- move s6@1: 1 -> 0
- tie s6@0: None -> stop
- rest s7@0: - rest/32
- insert_note s8@0: + G4/32 tie=stop
- move s8@1: 1 -> 0
- tie s8@0: None -> stop
- duration s9@0: 32 -> 30
- pitch s10@3/16: D6 -> C6
- time_signature : [4, 4] -> [3, 4]

## bar 343
- insert_note s2@5/12: + D6/4/3
- move s2@1/2: 1/2 -> 11/24
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- rest s7@1/2: - rest/16
- rest s11@1/4: + rest/8
- move s11@3/4: 3/4 -> 1/2
- time_signature : [4, 4] -> [3, 4]

## bar 344
- insert_note s2@5/12: + D6/4/3
- move s2@1/2: 1/2 -> 11/24
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- rest s7@1/2: - rest/16
- time_signature : [4, 4] -> [3, 4]

## bar 345
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- rest s7@1/2: - rest/16
- time_signature : [4, 4] -> [3, 4]

## bar 346
- pitch s1@0: D6 -> F6
- pitch s2@1/2: F6 -> D6
- move s2@1/2: 1/2 -> 5/12
- duration s2@5/12: 8 -> 4/3
- move s2@17/24: 17/24 -> 11/24
- insert_note s2@1/2: + F6/8
- insert_note s2@11/12: + D6/4/3
- move s2@1: 1 -> 23/24
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- insert_note s7@1/2: + D5/8
- move s7@3/4: 3/4 -> 1/2
- insert_note s8@1/2: + C4/8
- move s8@3/4: 3/4 -> 1/2
- time_signature : [4, 4] -> [3, 4]

## bar 347
- insert_note s7@0: + D5/8
- move s7@1/4: 1/4 -> 0
- insert_note s8@0: + C4/8
- move s8@1/4: 1/4 -> 0
- time_signature : [4, 4] -> [3, 4]
