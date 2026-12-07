# Edit list: egmont / r300 (audiveris)

**PROVEN** · 6120 edits · merge_bar 10, split_bar 10, insert_note 460, delete_note 279, rest 1842, pitch 376, accidental 184, duration 979, tie 1568, chord 99, clef 8, move 220, time_signature 85

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [59, 91, 92, 93, 94, 98, 99, 101, 102, 103, 148, 246] | pass |
| note_band | FAIL [2, 5, 6, 7, 8, 12, 13, 19, 25, 26, 27, 28] | pass |
| meter_fill | FAIL [59, 91, 92, 93, 94, 98, 99, 101, 102, 103, 148, 246] | FAIL [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12] |

## bar 1
- duration s7@0: 32 -> 48
- duration s7@0: 32 -> 48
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
- rest s12@5/4: + rest/4
- rest s13@5/4: + rest/4
- rest s14@5/4: + rest/4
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
- rest s10@5/4: + rest/4
- rest s12@5/4: + rest/4
- rest s13@5/4: + rest/4
- rest s14@5/4: + rest/4
- time_signature : [3, 2] -> [3, 4]

## bar 5
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- rest s4@0: - rest/48
- rest s5@0: - rest/48
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- time_signature : [3, 2] -> [3, 4]

## bar 6
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- tie s4@1/4: None -> start
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- rest s10@0: - rest/48
- rest s11@0: - rest/48
- rest s12@0: - rest/48
- rest s13@0: - rest/48
- rest s14@0: - rest/48
- time_signature : [3, 2] -> [3, 4]

## bar 7
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- rest s11@0: - rest/48
- rest s12@0: - rest/48
- rest s13@0: - rest/48
- rest s14@0: - rest/48
- time_signature : [3, 2] -> [3, 4]

## bar 8
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- rest s3@0: - rest/48
- rest s4@0: - rest/48
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- tie s11@1/4: None -> start
- time_signature : [3, 2] -> [3, 4]

## bar 9
- duration s7@0: 32 -> 48
- duration s7@0: 32 -> 48
- rest s9@0: - rest/48
- time_signature : [3, 2] -> [3, 4]

## bar 10
- rest s2@5/4: + rest/4
- rest s3@5/4: + rest/4
- tie s4@0: None -> stop
- rest s5@5/4: + rest/4
- rest s6@5/4: + rest/4
- rest s7@5/4: + rest/4
- move s7@1: 1 -> 11/8
- move s7@1: 1 -> 11/8
- rest s9@0: - rest/48
- rest s10@5/4: + rest/4
- rest s11@5/4: + rest/4
- rest s12@5/4: + rest/4
- rest s13@5/4: + rest/4
- time_signature : [3, 2] -> [3, 4]

## bar 11
- move s6@1/2: 1/2 -> 1
- rest s9@0: - rest/48
- time_signature : [3, 2] -> [3, 4]

## bar 12
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- rest s3@0: - rest/48
- tie s4@5/4: None -> start
- chord s5@5/4: True -> False
- tie s5@5/4: None -> start
- delete_note s5@5/4: - Db4/8
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- rest s10@0: - rest/48
- rest s11@0: - rest/48
- rest s12@0: - rest/48
- rest s13@0: - rest/48
- rest s14@0: - rest/48
- time_signature : [3, 2] -> [3, 4]

## bar 13
- rest s2@0: - rest/48
- insert_note s3@0: + Db5/8 tie=stop
- move s3@0: 0 -> 1/2
- duration s3@1/2: 48 -> 8
- insert_note s3@3/4: + Gb5/8
- move s3@1/2: 1/2 -> 1
- delete_note s3@1: - Eb5/24
- pitch s3@1: C5 -> B4
- accidental s3@1: 0 -> -1
- move s3@1: 1 -> 5/4
- tie s5@0: None -> stop
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- rest s10@0: - rest/48
- rest s11@0: - rest/48
- rest s12@0: - rest/48
- rest s13@0: - rest/48
- rest s14@0: - rest/48
- time_signature : [3, 2] -> [3, 4]

## bar 14
- rest s2@0: - rest/48
- duration s3@0: 48 -> 8
- insert_note s3@1/4: + F5/8
- insert_note s3@1/2: + Eb5/24
- pitch s3@0: D5 -> C5
- accidental s3@0: -1 -> 0
- move s3@0: 0 -> 5/4
- rest s3@5/4: - rest/8
- rest s3@5/4: - rest/16
- rest s3@5/4: - rest/16
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- time_signature : [3, 2] -> [3, 4]

## bar 15
- rest s2@0: - rest/48
- insert_note s3@0: + Db5/8
- duration s3@1/4: 48 -> 8
- rest s3@1/2: + rest/16
- rest s3@1: + rest/16
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- accidental s10@3/4: 0 -> -1
- rest s13@5/4: + rest/4
- rest s14@5/4: + rest/4
- time_signature : [3, 2] -> [3, 4]

## bar 16
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- rest s3@0: - rest/48
- rest s4@0: - rest/48
- tie s4@1/2: None -> stop
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- time_signature : [3, 2] -> [3, 4]

## bar 17
- rest s2@0: - rest/48
- rest s3@0: - rest/48
- rest s4@0: - rest/48
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- tie s11@0: start -> None
- tie s11@1/2: both -> None
- tie s11@1: stop -> None
- tie s12@0: start -> None
- tie s12@1/2: both -> None
- tie s12@1: stop -> None
- time_signature : [3, 2] -> [3, 4]

## bar 18
- rest s2@0: - rest/48
- rest s3@0: - rest/48
- rest s4@0: - rest/48
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- tie s11@1/2: start -> None
- tie s11@1: stop -> None
- time_signature : [3, 2] -> [3, 4]

## bar 19
- rest s2@0: - rest/48
- rest s3@0: - rest/8
- rest s3@0: - rest/48
- delete_note s3@0: - Bb5/8
- delete_note s3@0: - C6/4
- delete_note s3@0: - Bb5/4
- delete_note s3@0: - Ab5/4
- delete_note s3@0: - G5/4
- delete_note s3@0: - G5/8
- rest s3@0: - rest/8
- rest s4@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- tie s11@0: start -> None
- rest s11@0: - rest/48
- rest s11@0: - rest/48
- tie s11@1/2: both -> None
- tie s11@1: stop -> None
- rest s14@5/4: + rest/4
- time_signature : [3, 2] -> [3, 4]

## bar 20
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- rest s3@0: - rest/48
- pitch s3@1/4: G5 -> B5
- accidental s3@1/4: 0 -> -1
- pitch s3@1/2: A5 -> C6
- accidental s3@1/2: -1 -> 0
- pitch s3@5/8: G5 -> B5
- accidental s3@5/8: 0 -> -1
- pitch s3@3/4: F5 -> A5
- accidental s3@3/4: 0 -> -1
- pitch s3@7/8: E5 -> G5
- accidental s3@7/8: -1 -> 0
- pitch s3@1: E5 -> G5
- rest s6@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- tie s11@1/2: start -> None
- tie s11@1: stop -> None
- time_signature : [3, 2] -> [3, 4]

## bar 21
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- rest s3@0: - rest/48
- pitch s3@1/4: E5 -> G5
- pitch s3@1/2: F5 -> A5
- accidental s3@1/2: 0 -> -1
- pitch s3@5/8: E5 -> G5
- pitch s3@3/4: D5 -> F5
- accidental s3@3/4: -1 -> 0
- pitch s3@7/8: C5 -> E5
- pitch s3@1: C5 -> E5
- rest s4@0: - rest/48
- rest s6@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- tie s11@0: start -> None
- tie s11@1/2: both -> None
- tie s11@1: stop -> None
- accidental s12@0: -1 -> 0
- accidental s12@1/2: -1 -> 0
- accidental s12@1: -1 -> 0
- time_signature : [3, 2] -> [3, 4]

## bar 22
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- duration s3@0: 48 -> 8
- insert_note s3@1/4: + E5/8
- insert_note s3@1/2: + F5/4
- insert_note s3@5/8: + E5/4
- insert_note s3@3/4: + Db5/4
- insert_note s3@7/8: + C5/4
- insert_note s3@1: + C5/8
- rest s3@5/4: + rest/8
- rest s5@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- rest s10@0: - rest/48
- time_signature : [3, 2] -> [3, 4]

## bar 23
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- rest s3@0: - rest/48
- rest s4@0: - rest/48
- rest s5@0: - rest/48
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
- rest s10@0: - rest/48
- rest s14@5/4: + rest/4
- time_signature : [3, 2] -> [3, 4]

## bar 24
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- rest s3@0: - rest/24
- rest s4@0: - rest/48
- rest s5@0: - rest/48
- move s6@9/8: 9/8 -> 3/4
- duration s6@3/4: 8 -> 4
- move s6@3/4: 3/4 -> 7/8
- move s6@3/4: 3/4 -> 7/8
- move s6@3/4: 3/4 -> 1
- move s6@3/4: 3/4 -> 1
- rest s6@5/4: + rest/8
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/48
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
- rest s6@0: - rest/24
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
- rest s6@0: - rest/24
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
- rest s6@0: - rest/24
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
- rest s6@0: - rest/24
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
- rest s6@0: - rest/24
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
- rest s6@0: - rest/24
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
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> stop
- tie s11@1/2: None -> start
- tie s11@1/2: None -> start
- tie s11@5/8: None -> stop
- tie s11@5/8: None -> stop
- tie s12@1/2: None -> start
- tie s12@5/8: None -> stop
- tie s13@1/2: None -> start
- tie s14@1/2: None -> start

## bar 33
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: stop -> start
- tie s11@0: None -> start
- tie s11@0: None -> start
- chord s12@0: True -> False
- duration s12@0: 16 -> 24
- tie s12@0: None -> start
- delete_note s12@0: - G3/16
- delete_note s12@0: - G3/16 chord
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start

## bar 34
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- duration s11@0: 16 -> 24
- tie s11@0: None -> start
- duration s11@0: 16 -> 24
- tie s11@0: None -> start
- chord s12@0: True -> False
- duration s12@0: 16 -> 24
- tie s12@0: None -> start
- delete_note s12@0: - G3/16
- delete_note s12@0: - G3/16 chord
- tie s13@0: None -> start
- rest s14@0: - rest/24

## bar 35
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> stop
- duration s11@0: 16 -> 24
- tie s11@0: None -> stop
- duration s11@0: 16 -> 24
- tie s11@0: None -> stop
- chord s12@0: True -> False
- duration s12@0: 16 -> 24
- tie s12@0: None -> stop
- delete_note s12@0: - G3/16
- delete_note s12@0: - G3/16 chord
- tie s13@0: None -> stop
- rest s14@0: - rest/24

## bar 36
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- tie s5@1/2: None -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@1/2: None -> start
- tie s14@1/2: None -> start

## bar 37
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/8
- rest s3@0: - rest/8
- delete_note s3@0: - F5/8
- rest s4@0: - rest/24
- tie s6@0: both -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: both -> start
- tie s12@0: stop -> start
- tie s12@3/8: None -> stop
- tie s12@5/8: None -> stop

## bar 38
- tie s1@1/2: None -> start
- rest s2@0: - rest/24
- rest s3@0: + rest/8
- rest s3@1/4: + rest/8
- delete_note s3@1/2: - Eb5/16
- pitch s3@1/2: D5 -> F5
- accidental s3@1/2: -1 -> 0
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- tie s5@0: None -> stop
- tie s5@1/2: None -> start
- tie s5@1/2: None -> start
- tie s6@1/2: None -> start
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s14@1/2: None -> start

## bar 39
- tie s1@0: None -> start
- rest s2@0: - rest/24
- pitch s3@0: C5 -> E5
- accidental s3@0: 0 -> -1
- duration s3@0: 8 -> 16
- tie s3@0: None -> start
- insert_note s3@1/2: + Db5/8
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/8
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s6@0: stop -> start
- tie s6@0: None -> start
- tie s7@0: stop -> start
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- tie s12@0: stop -> start
- tie s12@3/8: None -> stop
- tie s13@0: stop -> start
- tie s13@3/8: None -> stop
- tie s14@0: None -> start

## bar 40
- rest s2@0: - rest/24
- insert_note s3@0: + C5/8 tie=stop
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8
- tie s4@0: None -> stop
- tie s5@0: None -> stop
- tie s5@0: None -> stop
- tie s5@1/2: None -> start
- tie s5@1/2: None -> start
- tie s6@0: None -> stop
- tie s6@0: None -> stop
- tie s7@0: None -> stop
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@1/2: None -> start
- tie s14@1/2: None -> start

## bar 41
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- delete_note s3@0: - C5/8
- rest s3@0: - rest/8
- rest s3@0: - rest/8
- rest s4@0: - rest/24
- tie s5@0: None -> stop
- duration s5@0: 16 -> 24
- tie s5@0: None -> start
- tie s6@0: both -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: both -> start
- tie s12@0: stop -> start
- tie s12@3/8: None -> stop

## bar 42
- pitch s3@1/4: E5 -> C5
- chord s3@1/4: True -> False
- move s3@1/4: 1/4 -> 0
- move s3@0: 0 -> 1/4
- delete_note s3@1/2: - G4/8
- rest s4@0: - rest/24
- tie s5@0: None -> stop
- tie s5@0: None -> stop
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@1/4: + rest/4
- tie s10@3/8: None -> stop

## bar 43
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- pitch s3@1/4: A4 -> G4
- accidental s3@1/4: -1 -> 0
- pitch s3@1/4: F5 -> E5
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- clef s6@0: bass -> treble
- pitch s6@1/4: B1 -> G3
- pitch s6@1/4: B2 -> G4
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 44
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- pitch s3@1/4: E5 -> A4
- accidental s3@1/4: 0 -> -1
- pitch s3@1/4: G5 -> F5
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- pitch s6@1/4: B1 -> G3
- pitch s6@1/4: B2 -> G4
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 45
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- pitch s3@1/4: F5 -> E5
- pitch s3@1/4: A5 -> G5
- accidental s3@1/4: -1 -> 0
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- pitch s6@1/4: B1 -> G3
- pitch s6@1/4: B2 -> G4
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 46
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- pitch s3@1/4: G5 -> F5
- pitch s3@1/4: B5 -> A5
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- pitch s6@1/4: B1 -> G3
- pitch s6@1/4: B2 -> G4
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@1/4: + rest/4
- rest s11@1/4: + rest/4

## bar 47
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- tie s3@1/4: None -> stop
- tie s3@1/4: None -> stop
- rest s5@0: - rest/24
- pitch s6@1/4: B1 -> G3
- pitch s6@1/4: B2 -> G4
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- rest s10@1/4: + rest/4
- tie s11@0: None -> start
- rest s11@1/4: + rest/4
- tie s12@0: None -> start
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 48
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s5@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s13@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 49
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- tie s3@1/4: None -> stop
- rest s5@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- rest s10@1/4: + rest/4
- tie s11@0: None -> start
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 50
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s5@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s11@5/8: None -> stop

## bar 51
- tie s1@1/4: None -> stop
- tie s3@1/4: None -> stop
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@3/8: None -> stop
- tie s11@5/8: None -> stop
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 52
- tie s1@1/4: None -> stop
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: stop -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 53
- tie s3@1/4: None -> stop
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- rest s10@1/4: + rest/4
- tie s11@0: None -> start
- rest s11@1/4: + rest/4
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 54
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@1/4: + rest/4
- tie s11@5/8: None -> stop

## bar 55
- tie s3@1/4: None -> stop
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@3/8: None -> stop
- tie s11@5/8: None -> stop
- duration s12@0: 16 -> 24
- duration s12@0: 16 -> 24
- delete_note s12@0: - Bb3/16 chord
- tie s13@0: None -> start
- tie s13@1/8: None -> stop
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 56
- tie s1@1/4: None -> stop
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@5/8: None -> stop
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: None -> start
- tie s13@1/8: None -> stop
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 57
- tie s1@1/4: None -> stop
- rest s3@1/2: + rest/8
- delete_note s3@3/4: - C5/8
- delete_note s3@3/4: - C6/8 chord
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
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
- rest s3@0: + rest/8
- insert_note s3@1/4: + G5/8
- insert_note s3@1/4: + Bb5/8 chord
- pitch s3@1/2: F5 -> C5
- duration s3@1/2: 24 -> 8
- pitch s3@1/2: A5 -> C6
- accidental s3@1/2: -1 -> 0
- duration s3@1/2: 24 -> 8
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- tie s5@1/2: None -> start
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
- duration s3@0: 16 -> 24
- tie s3@0: both -> start
- duration s3@0: 16 -> 24
- tie s4@0: both -> start
- tie s5@0: both -> start
- tie s6@0: both -> start
- tie s6@0: both -> start
- duration s7@0: 16 -> 24
- tie s7@0: both -> start
- duration s7@0: 16 -> 24
- tie s7@0: both -> start
- tie s8@0: both -> start
- tie s8@0: both -> start
- tie s9@0: None -> start
- tie s9@1/12: None -> stop
- duration s9@1/4: 4 -> 8/3
- duration s9@1/3: 4 -> 8/3
- duration s9@5/12: 4 -> 8/3
- duration s9@1/2: 4 -> 8/3
- duration s9@7/12: 4 -> 8/3
- duration s9@2/3: 4 -> 8/3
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
- duration s3@0: 8 -> 24
- tie s3@0: stop -> start
- duration s3@0: 8 -> 24
- tie s3@0: stop -> start
- delete_note s3@3/4: - F5/8
- delete_note s3@3/4: - F5/8
- delete_note s3@3/4: - Ab5/8 chord
- delete_note s3@3/4: - Ab5/8 chord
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
- tie s10@1/4: None -> stop
- tie s11@0: None -> start
- tie s11@1/4: None -> stop
- tie s12@0: None -> start
- tie s12@1/4: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: both -> start

## bar 61
- pitch s3@0: E5 -> F5
- tie s3@0: None -> stop
- pitch s3@0: G5 -> A5
- accidental s3@0: 0 -> -1
- tie s3@0: None -> stop
- insert_note s3@1/4: + F5/8
- insert_note s3@1/4: + Ab5/8 chord
- rest s3@1/2: - rest/8
- pitch s3@1/2: G5 -> F5
- tie s3@1/2: start -> None
- pitch s3@1/2: B5 -> A5
- tie s3@1/2: start -> None
- tie s7@0: stop -> None
- tie s8@0: stop -> None
- tie s8@0: stop -> None
- tie s10@1/2: None -> stop

## bar 62
- insert_note s3@0: + E5/8
- chord s3@1/4: False -> True
- move s3@1/4: 1/4 -> 0
- duration s3@0: 24 -> 8
- tie s3@0: both -> None
- rest s3@1/4: + rest/8
- insert_note s3@1/2: + G5/8 tie=start
- move s3@3/4: 3/4 -> 1/2
- duration s3@1/2: 24 -> 8
- tie s3@1/2: both -> start
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- move s7@1/4: 1/4 -> 1/2
- tie s7@1/2: None -> start
- move s7@1/4: 1/4 -> 1/2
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
- tie s5@0: both -> start
- tie s5@0: stop -> start
- duration s6@0: 16 -> 24
- tie s6@0: both -> start
- duration s6@0: 16 -> 24
- tie s6@0: both -> start
- tie s7@0: None -> start
- tie s7@0: both -> start
- tie s8@0: both -> start
- tie s8@0: both -> start
- duration s9@0: 4 -> 8/3
- tie s9@0: None -> start
- insert_note s9@1/12: + C3/8/3 tie=stop
- duration s9@1/6: 4 -> 8/3
- duration s9@1/4: 4 -> 8/3
- insert_note s9@1/3: + C3/8/3
- duration s9@5/12: 4 -> 8/3
- duration s9@1/2: 4 -> 8/3
- insert_note s9@7/12: + C3/8/3
- duration s9@2/3: 4 -> 8/3
- tie s10@0: None -> start
- tie s10@1/4: None -> stop
- tie s10@1/2: None -> stop
- tie s11@0: None -> start
- tie s11@1/4: None -> stop
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: stop -> start

## bar 64
- tie s1@0: both -> start
- duration s2@0: 16 -> 24
- tie s2@0: both -> start
- duration s3@0: 8 -> 24
- tie s3@0: stop -> start
- duration s3@0: 8 -> 24
- tie s3@0: stop -> start
- delete_note s3@3/4: - G5/8
- delete_note s3@3/4: - G5/8
- delete_note s3@3/4: - Bb5/8 chord
- delete_note s3@3/4: - Bb5/8 chord
- tie s4@0: both -> start
- tie s4@0: both -> start
- tie s5@0: both -> start
- tie s5@0: None -> start
- duration s6@0: 16 -> 24
- tie s6@0: both -> start
- duration s6@0: 16 -> 24
- tie s6@0: both -> start
- tie s7@0: None -> start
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

## bar 65
- pitch s3@0: F5 -> G5
- tie s3@0: None -> stop
- pitch s3@0: A5 -> B5
- tie s3@0: None -> stop
- insert_note s3@1/4: + G5/8
- insert_note s3@1/4: + Bb5/8 chord
- insert_note s3@1/2: + G5/8
- insert_note s3@1/2: + Bb5/8 chord
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/8
- tie s5@0: stop -> None
- tie s7@0: None -> stop
- chord s7@1/4: False -> True
- chord s7@1/4: True -> False
- move s7@1/4: 1/4 -> 1/2
- move s7@1/4: 1/4 -> 1/2
- tie s8@0: stop -> None
- tie s8@0: stop -> None
- tie s14@0: stop -> None

## bar 66
- pitch s3@0: G5 -> F5
- pitch s3@0: B5 -> A5

## bar 67
- pitch s3@0: A5 -> G5
- accidental s3@0: -1 -> 0
- pitch s3@0: C6 -> B5
- accidental s3@0: 0 -> -1

## bar 68
- pitch s3@0: D6 -> A5
- chord s3@0: True -> False
- delete_note s3@0: - Bb5/8
- delete_note s3@0: - Bb5/8
- delete_note s3@0: - Bb5/8
- delete_note s3@0: - Db6/8 chord
- rest s3@1/4: + rest/8
- rest s3@1/2: + rest/8
- rest s11@1/4: + rest/4
- rest s12@1/4: + rest/4

## bar 69
- insert_note s3@0: + Bb5/8
- pitch s3@1/4: A5 -> D6
- chord s3@1/4: False -> True
- move s3@1/4: 1/4 -> 0
- tie s3@0: None -> stop
- insert_note s3@1/4: + Bb5/8
- insert_note s3@1/4: + Db6/8 chord
- insert_note s3@1/2: + Bb5/8
- move s3@3/4: 3/4 -> 1/2
- rest s3@1: - rest/8
- rest s3@1: - rest/8
- tie s4@0: None -> stop

## bar 70
- pitch s3@0: G5 -> A5
- accidental s3@0: 0 -> -1
- pitch s3@0: B5 -> C6
- accidental s3@0: -1 -> 0

## bar 71
- pitch s3@0: A5 -> G5
- accidental s3@0: -1 -> 0
- pitch s3@0: C6 -> B5
- accidental s3@0: 0 -> -1
- rest s3@1/2: + rest/8
- delete_note s3@3/4: - C5/8
- delete_note s3@3/4: - Ab5/8 chord

## bar 72
- pitch s3@0: D5 -> A5
- pitch s3@0: B5 -> C6
- accidental s3@0: -1 -> 0
- rest s3@1/4: + rest/8
- delete_note s3@1/2: - Db5/8
- delete_note s3@1/2: - Bb5/8 chord
- pitch s3@1/2: D5 -> C5
- pitch s3@1/2: B5 -> A5
- move s7@1/4: 1/4 -> 1/2
- move s7@1/4: 1/4 -> 1/2

## bar 73
- pitch s3@0: E5 -> D5
- duration s3@0: 24 -> 8
- pitch s3@0: G5 -> B5
- accidental s3@0: 0 -> -1
- duration s3@0: 24 -> 8
- insert_note s3@1/4: + Db5/8
- insert_note s3@1/4: + Bb5/8 chord
- insert_note s3@1/2: + D5/8
- insert_note s3@1/2: + Bb5/8 chord

## bar 74
- tie s2@0: None -> stop
- pitch s3@0: A5 -> G5
- accidental s3@0: -1 -> 0
- duration s6@0: 16 -> 24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 75
- pitch s3@0: F5 -> E5
- accidental s3@0: 0 -> -1
- duration s3@0: 16 -> 24
- duration s3@0: 16 -> 24
- rest s6@0: - rest/24
- tie s12@5/8: None -> stop

## bar 76
- pitch s3@0: E5 -> F5
- accidental s3@0: -1 -> 0
- duration s3@0: 8 -> 24
- pitch s3@0: G5 -> A5
- accidental s3@0: 0 -> -1
- duration s3@0: 8 -> 24
- delete_note s3@3/4: - Eb5/8
- delete_note s3@3/4: - Eb5/8
- delete_note s3@3/4: - G5/8 chord
- delete_note s3@3/4: - G5/8 chord
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 77
- duration s3@0: 24 -> 8
- duration s3@0: 24 -> 8
- insert_note s3@1/4: + Eb5/8
- insert_note s3@1/4: + G5/8 chord
- insert_note s3@1/2: + Eb5/8
- insert_note s3@1/2: + G5/8 chord
- duration s6@0: 16 -> 24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 78
- pitch s3@0: A5 -> G5
- accidental s3@0: -1 -> 0
- duration s6@0: 16 -> 24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- chord s10@0: True -> False
- delete_note s10@0: - C5/16
- move s10@0: 0 -> 1/2

## bar 79
- pitch s3@0: F5 -> E5
- accidental s3@0: 0 -> -1
- rest s6@0: - rest/24

## bar 80
- pitch s3@0: E5 -> F5
- accidental s3@0: -1 -> 0
- duration s3@0: 8 -> 24
- pitch s3@0: G5 -> A5
- accidental s3@0: 0 -> -1
- duration s3@0: 8 -> 24
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/8
- duration s6@0: 16 -> 24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 81
- insert_note s3@0: + Eb5/8
- insert_note s3@0: + G5/8 chord
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 82
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s13@1/2: + rest/4

## bar 83
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 84
- split_bar: bar 84 at 0
- insert_note s4@0: + A4/24
- insert_note s4@0: + F5/8 tie=start
- insert_note s4@1/4: + C5/8 tie=stop
- insert_note s4@1/2: + Eb5/8
- insert_note s5@0: + Eb3/24
- insert_note s5@0: + Bb3/24 chord
- insert_note s7@0: + C5/24 tie=start

## bar 85
- merge_bar: bar 85 + bar 86
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s2@0: - rest/24
- rest s3@3/4: - rest/24
- delete_note s4@0: - A4/24
- delete_note s4@0: - F5/8
- delete_note s4@0: - C5/8
- delete_note s4@0: - Eb5/8
- delete_note s5@0: - Eb3/24
- delete_note s5@0: - Bb3/24 chord
- rest s6@0: - rest/24
- rest s6@0: - rest/24
- tie s7@0: start -> None
- rest s7@0: - rest/24
- rest s7@0: - rest/24
- delete_note s7@3/4: - C5/24 tie=stop
- rest s8@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24
- rest s14@0: - rest/24

## bar 86
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 87
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 88
- split_bar: bar 88 at 0
- insert_note s4@0: + A4/24
- insert_note s4@0: + F5/8 tie=start
- insert_note s4@1/4: + C5/8 tie=stop
- insert_note s4@1/2: + Eb5/8
- insert_note s5@0: + Eb3/24
- insert_note s5@0: + Bb3/24 chord
- insert_note s7@0: + C5/24 tie=start

## bar 89
- merge_bar: bar 89 + bar 90
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s2@0: - rest/24
- rest s3@3/4: - rest/24
- delete_note s4@0: - A4/24
- delete_note s4@0: - F5/8
- delete_note s4@0: - C5/8
- delete_note s4@0: - Eb5/8
- delete_note s5@0: - Eb3/24
- delete_note s5@0: - Bb3/24 chord
- duration s5@0: 16 -> 24
- duration s5@0: 16 -> 24
- rest s6@0: - rest/24
- rest s6@0: - rest/24
- tie s7@0: start -> None
- rest s7@0: - rest/24
- rest s7@0: - rest/24
- delete_note s7@3/4: - C5/24 tie=stop
- rest s8@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24
- rest s14@0: - rest/24

## bar 90
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 91
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- delete_note s3@0: - Eb5/16
- delete_note s3@0: - C5/24
- delete_note s3@0: - Eb5/24 chord
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 92
- tie s1@0: None -> start
- tie s2@0: None -> start
- pitch s3@0: D5 -> C5
- accidental s3@0: 0 -> 1
- duration s3@0: 8 -> 24
- tie s3@0: None -> start
- pitch s3@0: F5 -> E5
- accidental s3@0: 1 -> 0
- duration s3@0: 8 -> 24
- tie s3@0: None -> start
- delete_note s3@3/4: - G5/16
- accidental s4@0: -1 -> 0
- delete_note s4@0: - C5/24 chord
- tie s5@0: None -> start
- tie s5@0: None -> start
- rest s6@0: - rest/40
- rest s7@0: - rest/40
- rest s8@0: - rest/40
- rest s9@0: - rest/40
- rest s10@0: - rest/40
- rest s11@0: - rest/40
- rest s14@0: - rest/40

## bar 93
- tie s1@0: None -> start
- tie s2@0: None -> start
- tie s2@1/4: None -> stop
- tie s2@1/2: None -> stop
- insert_note s3@0: + D5/8 tie=start
- insert_note s3@0: + F#5/8 chord tie=start
- accidental s3@1/4: -1 -> 0
- duration s3@1/4: 16 -> 8
- tie s3@1/4: None -> stop
- insert_note s3@1/4: + G#5/8 chord
- pitch s3@1/2: C5 -> F5
- accidental s3@1/2: -1 -> 1
- duration s3@1/2: 24 -> 8
- tie s3@1/2: None -> stop
- pitch s3@1/2: E5 -> A5
- accidental s3@1/2: -1 -> 0
- duration s3@1/2: 24 -> 8
- accidental s4@0: -1 -> 0
- tie s4@0: both -> start
- tie s4@0: both -> start
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s5@1/4: None -> stop
- tie s5@1/2: None -> stop
- tie s5@1/2: None -> stop
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- tie s12@0: both -> start
- tie s13@0: both -> start
- rest s14@0: - rest/24

## bar 94
- tie s1@0: None -> start
- tie s2@0: None -> start
- pitch s3@0: D5 -> C5
- accidental s3@0: 0 -> 1
- duration s3@0: 8 -> 24
- tie s3@0: None -> start
- pitch s3@0: F5 -> E5
- accidental s3@0: 1 -> 0
- duration s3@0: 8 -> 24
- tie s3@0: None -> start
- delete_note s3@3/4: - G5/16
- accidental s4@0: -1 -> 0
- tie s4@0: both -> start
- tie s4@0: both -> start
- tie s5@0: None -> start
- tie s5@0: None -> start
- rest s6@0: - rest/40
- rest s7@0: - rest/40
- rest s8@0: - rest/40
- rest s9@0: - rest/40
- rest s10@0: - rest/40
- rest s11@0: - rest/40
- tie s12@0: stop -> start
- tie s13@0: both -> start
- rest s14@0: - rest/40

## bar 95
- tie s1@0: None -> start
- tie s2@0: None -> start
- tie s2@1/4: None -> stop
- tie s2@1/2: None -> stop
- insert_note s3@0: + D5/8 tie=start
- pitch s3@1/4: C5 -> F5
- chord s3@1/4: False -> True
- move s3@1/4: 1/4 -> 0
- duration s3@0: 24 -> 8
- tie s3@0: None -> start
- chord s3@1/4: True -> False
- duration s3@1/4: 24 -> 8
- tie s3@1/4: None -> stop
- insert_note s3@1/4: + G#5/8 chord
- insert_note s3@1/2: + F#5/8 tie=stop
- insert_note s3@1/2: + A5/8 chord
- accidental s4@0: -1 -> 0
- tie s4@0: stop -> start
- tie s4@0: stop -> start
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s5@1/4: None -> stop
- tie s5@1/2: None -> stop
- tie s5@1/2: None -> stop
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- accidental s12@0: -1 -> 0
- tie s12@0: None -> start
- tie s13@0: stop -> start
- rest s14@0: - rest/24

## bar 96
- tie s1@0: None -> start
- tie s2@0: None -> start
- pitch s3@0: D5 -> C5
- accidental s3@0: 0 -> 1
- duration s3@0: 16 -> 24
- tie s3@0: None -> start
- pitch s3@0: F5 -> E5
- duration s3@0: 16 -> 24
- accidental s4@0: -1 -> 0
- chord s4@0: True -> False
- duration s4@0: 16 -> 24
- duration s4@0: 16 -> 24
- delete_note s4@0: - A4/16
- delete_note s4@0: - C5/16 chord
- tie s5@0: None -> start
- tie s5@0: None -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s14@0: - rest/24

## bar 97
- accidental s3@0: -1 -> 0
- chord s3@0: True -> False
- duration s3@0: 16 -> 24
- tie s3@0: None -> start
- duration s3@0: 16 -> 24
- tie s3@0: stop -> start
- delete_note s3@0: - C5/16
- accidental s4@0: -1 -> 0
- tie s4@0: stop -> start
- tie s4@0: stop -> start
- duration s5@0: 16 -> 24
- tie s5@0: None -> start
- duration s5@0: 16 -> 24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- tie s12@0: stop -> start
- tie s13@0: stop -> start
- rest s14@0: - rest/24

## bar 98
- pitch s3@0: E5 -> D5
- accidental s3@0: -1 -> 0
- chord s3@0: True -> False
- tie s3@0: None -> stop
- pitch s3@0: B5 -> F5
- accidental s3@0: -1 -> 0
- tie s3@0: None -> stop
- delete_note s3@0: - Eb5/24
- chord s4@0: True -> False
- delete_note s4@0: - D4/24
- accidental s5@0: -1 -> 0
- chord s5@0: True -> False
- tie s5@0: None -> stop
- delete_note s5@0: - C3/24
- rest s6@0: - rest/32
- chord s7@0: True -> False
- delete_note s7@0: - D4/24
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- duration s10@7/12: 4 -> 8/3
- duration s10@2/3: 4 -> 8/3

## bar 99
- duration s3@0: 8 -> 24
- pitch s3@0: A5 -> B5
- duration s3@0: 8 -> 24
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/8
- insert_note s6@0: + D5/24
- move s6@3/4: 3/4 -> 0
- duration s6@0: 16 -> 24
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- duration s10@7/12: 4 -> 8/3
- duration s10@2/3: 4 -> 8/3

## bar 100
- tie s2@1/2: None -> start
- pitch s3@1/2: A4 -> E5
- move s3@1/2: 1/2 -> 0
- move s3@1/2: 1/2 -> 0
- move s3@0: 0 -> 1/2
- tie s4@1/2: None -> start
- tie s5@0: None -> stop
- tie s5@1/2: None -> start
- tie s7@1/2: None -> start
- tie s7@1/2: None -> start
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- duration s10@1/3: 4 -> 8/3
- duration s10@5/12: 4 -> 8/3
- insert_note s10@1/2: + Ab5/8/3 tie=start
- insert_note s10@7/12: + Ab5/8/3 tie=stop
- insert_note s10@2/3: + Ab5/8/3
- tie s11@1/2: None -> start
- tie s11@7/12: None -> stop
- duration s12@0: 4 -> 8/3
- insert_note s12@1/12: + C3/8/3
- duration s12@1/6: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- insert_note s12@1/3: + C3/8/3
- duration s12@5/12: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- tie s12@1/2: None -> start
- insert_note s12@7/12: + C3/8/3 tie=stop
- duration s12@2/3: 4 -> 8/3

## bar 101
- rest s3@0: + rest/8
- rest s3@1/4: + rest/8
- delete_note s3@1/2: - Bb4/8
- delete_note s3@1/2: - Bb4/8
- delete_note s3@1/2: - Bb5/8 chord
- delete_note s3@1/2: - Bb5/8 chord
- pitch s3@1/2: B4 -> A4
- tie s3@1/2: None -> start
- pitch s3@1/2: B5 -> A5
- tie s3@1/2: None -> start
- tie s5@1/2: None -> start
- tie s7@1/2: None -> start
- tie s8@0: None -> stop
- tie s8@0: None -> stop
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- tie s10@1/2: None -> start
- duration s10@7/12: 4 -> 8/3
- tie s10@7/12: None -> stop
- duration s10@2/3: 4 -> 8/3
- tie s11@1/2: None -> start
- tie s11@7/12: None -> stop
- tie s12@1/2: None -> start
- tie s12@7/12: None -> stop

## bar 102
- tie s1@1/2: None -> start
- tie s2@1/2: None -> start
- pitch s3@1/4: D5 -> B4
- pitch s3@1/2: D5 -> B4
- tie s3@1/2: None -> start
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- tie s5@1/2: None -> start
- tie s5@1/2: None -> start
- tie s7@0: None -> stop
- tie s7@1/2: None -> start
- tie s7@1/2: None -> start
- tie s10@1/2: None -> start
- tie s10@7/12: None -> stop
- duration s11@1/2: 4 -> 8/3
- tie s11@1/2: None -> start
- duration s11@7/12: 4 -> 8/3
- tie s11@7/12: None -> stop
- duration s11@2/3: 4 -> 8/3
- duration s12@0: 4 -> 8/3
- duration s12@1/12: 4 -> 8/3
- duration s12@1/6: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- tie s12@1/2: None -> start
- duration s12@7/12: 4 -> 8/3
- tie s12@7/12: None -> stop
- duration s12@2/3: 4 -> 8/3

## bar 103
- tie s1@0: None -> stop
- tie s2@0: None -> stop
- pitch s3@0: C5 -> B4
- accidental s3@0: 0 -> -1
- tie s3@0: None -> stop
- pitch s3@0: A5 -> B5
- insert_note s3@1/4: + Db5/8
- insert_note s3@1/4: + Bb5/8 chord
- insert_note s3@1/2: + Db5/8
- insert_note s3@1/2: + Bb5/8 chord
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/8
- tie s4@0: None -> stop
- tie s4@0: None -> stop
- tie s5@0: None -> stop
- rest s6@0: - rest/32
- tie s7@0: None -> stop
- tie s7@0: None -> stop
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- duration s11@1/4: 4 -> 8/3
- duration s11@1/3: 4 -> 8/3
- duration s11@5/12: 4 -> 8/3
- duration s11@1/2: 4 -> 8/3
- duration s11@7/12: 4 -> 8/3
- duration s11@2/3: 4 -> 8/3
- duration s12@0: 4 -> 8/3
- insert_note s12@1/12: + Db3/8/3
- duration s12@1/6: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- insert_note s12@1/3: + Db3/8/3
- duration s12@5/12: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- insert_note s12@7/12: + Db3/8/3
- duration s12@2/3: 4 -> 8/3

## bar 104
- tie s1@0: None -> stop
- insert_note s3@0: + C5/8
- insert_note s3@0: + Ab5/8 chord
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8
- tie s5@0: None -> stop
- tie s10@0: None -> stop

## bar 105
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- delete_note s3@0: - C5/8
- rest s3@0: - rest/8
- rest s3@0: - rest/8
- delete_note s3@0: - Eb5/8 chord
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24

## bar 106
- tie s1@0: None -> stop
- insert_note s3@0: + C5/8
- insert_note s3@0: + Eb5/8 chord
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8

## bar 107
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- delete_note s3@0: - Eb5/8
- rest s3@0: - rest/8
- rest s3@0: - rest/8
- delete_note s3@0: - Ab5/8 chord
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s12@0: - rest/24

## bar 108
- pitch s3@1/4: C6 -> E5
- accidental s3@1/4: 0 -> -1
- chord s3@1/4: True -> False
- move s3@1/4: 1/4 -> 0
- chord s3@1/4: False -> True
- move s3@1/4: 1/4 -> 0
- move s3@0: 0 -> 1/4
- rest s3@1/2: + rest/8
- delete_note s3@3/4: - Ab5/8
- delete_note s3@3/4: - C6/8 chord
- tie s4@0: None -> stop
- rest s11@1/4: + rest/4

## bar 109
- rest s3@0: + rest/8
- insert_note s3@1/4: + Ab5/8
- insert_note s3@1/4: + C6/8 chord
- pitch s3@1/2: B5 -> A5
- duration s3@1/2: 24 -> 8
- pitch s3@1/2: D6 -> C6
- accidental s3@1/2: -1 -> 0
- duration s3@1/2: 24 -> 8
- rest s12@0: - rest/24

## bar 110
- tie s4@0: None -> stop
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- insert_note s12@0: + Bb3/24
- insert_note s12@0: + Db4/24 chord

## bar 111
- pitch s3@0: A5 -> B5
- duration s3@0: 16 -> 24
- pitch s3@0: C6 -> D6
- accidental s3@0: 0 -> -1
- duration s3@0: 16 -> 24
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- insert_note s12@0: + Bb3/24
- insert_note s12@0: + Db4/24 chord

## bar 112
- pitch s3@0: B5 -> A5
- pitch s3@0: D6 -> C6
- accidental s3@0: -1 -> 0

## bar 113
- pitch s3@0: A5 -> B5
- pitch s3@0: C6 -> D6
- accidental s3@0: 0 -> -1
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 114
- pitch s3@0: B5 -> A5
- pitch s3@0: D6 -> C6
- accidental s3@0: -1 -> 0

## bar 115
- pitch s3@0: A5 -> B5
- duration s3@0: 8 -> 24
- pitch s3@0: C6 -> D6
- accidental s3@0: 0 -> -1
- duration s3@0: 8 -> 24
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/8
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- chord s11@0: True -> False
- delete_note s11@0: - F4/24

## bar 116
- insert_note s3@0: + Ab5/8
- insert_note s3@0: + C6/8 chord
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8
- tie s5@0: None -> start

## bar 117
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: start -> None
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 118
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- tie s4@0: None -> start
- rest s4@0: - rest/24
- tie s5@0: stop -> start
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: stop -> None
- tie s11@0: start -> None
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 119
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- duration s5@0: 16 -> 24
- tie s5@0: None -> stop
- rest s5@0: - rest/24
- delete_note s5@0: - C3/16 chord
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s11@0: stop -> None
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 120
- rest s2@0: - rest/24
- rest s3@0: - rest/8
- rest s3@0: - rest/24
- rest s3@0: - rest/8
- delete_note s3@0: - G5/8
- rest s4@0: - rest/24
- tie s5@0: None -> start
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 121
- rest s2@0: - rest/24
- duration s3@0: 24 -> 8
- delete_note s3@0: - Bb5/8
- move s3@0: 0 -> 1/2
- tie s3@1/2: None -> stop
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: start -> None
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 122
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@1/4: - rest/8
- pitch s3@1/4: E5 -> B5
- move s3@1/4: 1/4 -> 0
- tie s3@0: None -> start
- chord s3@1/4: True -> False
- move s3@0: 0 -> 1/2
- rest s4@0: - rest/24
- tie s5@0: both -> start
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s10@0: stop -> start
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start

## bar 123
- move s3@1/2: 1/2 -> 0
- move s3@0: 0 -> 1/2
- pitch s3@0: A5 -> G5
- accidental s3@0: -1 -> 0
- move s3@0: 0 -> 1/2
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> stop
- tie s10@0: None -> stop
- tie s11@0: None -> stop
- tie s12@0: None -> stop
- tie s12@0: None -> stop

## bar 124
- insert_note s3@0: + Eb5/8
- insert_note s3@0: + Ab5/8 chord
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8
- tie s4@0: None -> start
- tie s5@0: None -> start
- rest s6@0: - rest/24
- tie s7@0: None -> start
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 125
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- duration s5@0: 16 -> 24
- tie s5@0: None -> start
- rest s5@0: - rest/24
- delete_note s5@0: - C3/16 chord
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: start -> None
- tie s11@0: start -> None
- tie s12@0: start -> None
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 126
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- tie s4@0: None -> start
- rest s4@0: - rest/24
- tie s4@1/2: None -> stop
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: both -> None
- tie s11@0: both -> None
- tie s12@0: stop -> None
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 127
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: stop -> None
- tie s11@0: stop -> None
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 128
- rest s2@0: - rest/24
- rest s3@0: - rest/8
- rest s3@0: - rest/24
- rest s3@0: - rest/8
- delete_note s3@0: - A5/8
- rest s4@0: - rest/24
- tie s5@0: None -> start
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- duration s11@0: 16 -> 24
- duration s11@0: 16 -> 24
- tie s11@0: start -> None
- tie s12@0: start -> None
- tie s13@0: None -> stop

## bar 129
- rest s2@0: - rest/24
- duration s3@0: 24 -> 8
- delete_note s3@0: - C6/8
- move s3@0: 0 -> 1/2
- rest s4@0: - rest/24
- accidental s5@0: -1 -> 0
- duration s5@0: 16 -> 24
- tie s5@0: None -> start
- rest s5@0: - rest/24
- delete_note s5@0: - C3/16 chord
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- duration s11@0: 16 -> 24
- duration s11@0: 16 -> 24
- tie s11@0: stop -> None
- tie s12@0: stop -> None
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 130
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@1/4: - rest/8
- pitch s3@1/4: F5 -> C6
- move s3@1/4: 1/4 -> 0
- tie s3@0: None -> start
- chord s3@1/4: True -> False
- move s3@0: 0 -> 1/2
- tie s4@1/2: None -> stop
- tie s5@0: None -> start
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- duration s11@0: 16 -> 24
- tie s11@0: None -> start
- duration s11@0: 16 -> 24
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start

## bar 131
- move s3@1/2: 1/2 -> 0
- move s3@0: 0 -> 1/2
- pitch s3@0: B5 -> A5
- accidental s3@0: -1 -> 0
- move s3@0: 0 -> 1/2
- accidental s5@0: -1 -> 0
- tie s5@0: None -> stop
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> stop
- tie s11@0: None -> stop
- tie s12@0: None -> stop

## bar 132
- insert_note s3@0: + F5/8
- insert_note s3@0: + Bb5/8 chord
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8
- tie s5@0: None -> stop
- tie s7@0: None -> start
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 133
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- tie s4@1/2: None -> stop
- tie s5@0: both -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 134
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- tie s4@0: None -> start
- rest s4@0: - rest/24
- tie s5@0: both -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 135
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- tie s4@0: None -> stop
- rest s4@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 136
- rest s2@0: - rest/24
- rest s3@0: - rest/8
- rest s3@0: - rest/24
- rest s3@0: - rest/8
- delete_note s3@0: - A5/8
- rest s4@0: - rest/24
- tie s5@0: None -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- duration s11@0: 16 -> 24
- duration s11@0: 16 -> 24
- tie s12@0: start -> None

## bar 137
- rest s2@0: - rest/24
- duration s3@0: 24 -> 8
- delete_note s3@0: - C6/8
- move s3@0: 0 -> 1/2
- rest s4@0: - rest/24
- accidental s5@0: -1 -> 0
- duration s5@0: 16 -> 24
- tie s5@0: None -> start
- delete_note s5@0: - C3/16 chord
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- duration s11@0: 16 -> 24
- duration s11@0: 16 -> 24
- tie s12@0: stop -> None
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 138
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@1/4: - rest/8
- pitch s3@1/4: F5 -> C6
- move s3@1/4: 1/4 -> 0
- tie s3@0: None -> start
- chord s3@1/4: True -> False
- move s3@0: 0 -> 1/2
- accidental s5@0: -1 -> 0
- tie s5@0: None -> start
- tie s6@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- duration s11@0: 16 -> 24
- tie s11@0: None -> start
- duration s11@0: 16 -> 24
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start

## bar 139
- move s3@1/2: 1/2 -> 0
- move s3@0: 0 -> 1/2
- pitch s3@0: B5 -> A5
- accidental s3@0: -1 -> 0
- move s3@0: 0 -> 1/2
- tie s5@0: None -> stop
- tie s6@0: None -> stop
- tie s6@0: None -> stop
- tie s7@1/2: None -> stop
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> stop
- tie s11@0: None -> stop
- tie s12@0: None -> stop

## bar 140
- insert_note s3@0: + F5/8
- insert_note s3@0: + Bb5/8 chord
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8
- tie s7@0: None -> start
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 141
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- tie s5@0: both -> start
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 142
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/8
- rest s3@0: - rest/24
- rest s3@0: - rest/8
- delete_note s3@0: - F5/8
- tie s4@0: None -> start
- rest s4@0: - rest/24
- tie s5@0: both -> start
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 143
- rest s2@0: - rest/24
- duration s3@0: 24 -> 8
- delete_note s3@0: - G5/8
- move s3@0: 0 -> 1/2
- tie s3@1/2: None -> start
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 144
- rest s2@0: - rest/24
- rest s3@1/4: - rest/8
- delete_note s3@1/4: - Eb5/8 tie=start
- chord s3@1/4: True -> False
- move s3@1/4: 1/4 -> 0
- insert_note s3@1/4: + F5/8 tie=stop
- move s3@0: 0 -> 1/2
- tie s4@1/2: None -> stop
- tie s4@1/2: None -> stop
- tie s5@0: both -> start
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 145
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: + rest/8
- rest s3@1/4: + rest/8
- duration s3@1/2: 24 -> 8
- tie s3@1/2: stop -> start
- duration s3@1/2: 24 -> 8
- tie s3@1/2: stop -> start
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 146
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- tie s7@0: stop -> start
- tie s7@0: stop -> start
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@1/4: + rest/4
- duration s12@3/8: 8/3 -> 4
- duration s12@1/2: 8/3 -> 4
- duration s12@5/8: 8/3 -> 4

## bar 147
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- duration s3@0: 16 -> 24
- tie s3@0: stop -> start
- duration s3@0: 16 -> 24
- tie s3@0: stop -> start
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24

## bar 148
- rest s1@0: - rest/28
- rest s2@0: - rest/28
- rest s3@0: - rest/8
- pitch s3@0: B4 -> E5
- accidental s3@0: 0 -> -1
- duration s3@0: 8 -> 16
- tie s3@0: None -> stop
- duration s3@0: 8 -> 16
- tie s3@0: start -> stop
- insert_note s3@1/2: + Eb5/8 tie=start
- insert_note s3@1/2: + C6/8 chord tie=start
- rest s4@0: - rest/28
- rest s5@0: - rest/28
- rest s6@0: - rest/28
- rest s8@0: - rest/28
- rest s9@0: - rest/28
- rest s10@0: - rest/28
- pitch s13@0: F2 -> E2
- accidental s13@0: 0 -> -1
- duration s13@0: 12 -> 8
- pitch s14@0: F2 -> E2
- accidental s14@0: 0 -> -1
- duration s14@0: 12 -> 8

## bar 149
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- pitch s3@0: A4 -> D5
- accidental s3@0: -1 -> 0
- duration s3@0: 24 -> 8
- tie s3@0: None -> stop
- pitch s3@0: B4 -> B5
- accidental s3@0: -1 -> 0
- duration s3@0: 24 -> 8
- tie s3@0: start -> None
- rest s3@1/4: + rest/8
- insert_note s3@1/2: + B4/8 tie=start
- move s3@0: 0 -> 1/2
- duration s3@1/2: 24 -> 8
- tie s3@1/2: both -> start
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- tie s11@1/2: None -> start
- tie s12@1/2: None -> start
- tie s13@1/2: None -> start
- tie s14@1/2: None -> start

## bar 150
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- accidental s3@0: -1 -> 0
- tie s3@0: both -> start
- tie s3@0: both -> start
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- tie s7@0: both -> start
- tie s7@0: both -> start
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s10@3/8: None -> stop
- tie s11@0: None -> start
- tie s12@0: None -> start
- tie s12@1/8: None -> stop
- tie s12@1/4: None -> stop
- tie s13@0: None -> start
- tie s14@0: None -> start

## bar 151
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- accidental s3@0: -1 -> 0
- duration s3@0: 16 -> 24
- tie s3@0: stop -> start
- duration s3@0: 16 -> 24
- tie s3@0: stop -> start
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- tie s7@0: both -> start
- tie s7@0: both -> start
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s10@3/8: None -> stop
- rest s11@0: - rest/24
- tie s12@0: None -> start
- tie s12@1/4: None -> stop
- tie s13@0: None -> start
- tie s14@0: None -> start

## bar 152
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- insert_note s3@0: + B4/16 tie=stop
- chord s3@0: False -> True
- duration s3@0: 24 -> 16
- tie s3@0: None -> stop
- insert_note s3@1/2: + F5/8
- insert_note s3@1/2: + D6/8 chord
- rest s3@3/4: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s11@0: - rest/24
- tie s13@1/4: None -> stop

## bar 153
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- duration s5@0: 16 -> 24
- duration s5@0: 16 -> 24
- tie s5@0: None -> stop
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 154
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- tie s3@0: start -> None
- rest s3@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 155
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- tie s3@0: stop -> start
- rest s3@0: - rest/24
- tie s4@0: None -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@1/4: None -> stop
- tie s10@5/8: None -> stop
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 156
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- pitch s3@0: E5 -> G5
- tie s3@0: None -> stop
- rest s3@0: - rest/24
- tie s4@0: stop -> None
- accidental s4@0: 0 -> 1
- tie s4@0: None -> stop
- tie s5@0: stop -> None
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 157
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s11@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 158
- rest s2@0: - rest/24
- tie s3@0: start -> None
- rest s3@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s11@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 159
- rest s2@0: - rest/24
- tie s3@0: stop -> start
- rest s3@0: - rest/24
- tie s5@0: None -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@1/4: None -> stop
- rest s11@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 160
- tie s1@0: stop -> start
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- tie s4@0: stop -> start
- tie s4@0: stop -> start
- tie s5@0: stop -> start
- tie s5@0: None -> start
- rest s6@0: - rest/24
- tie s7@0: stop -> start
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s10@1/2: None -> stop
- rest s11@0: - rest/24
- tie s12@0: None -> start
- tie s12@1/2: None -> stop
- rest s14@0: - rest/24

## bar 161
- rest s2@0: - rest/24
- duration s3@0: 16 -> 24
- tie s3@0: stop -> start
- rest s3@0: - rest/8
- rest s3@0: - rest/8
- delete_note s3@0: - F5/8
- delete_note s3@3/4: - F5/8
- tie s5@0: None -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s10@1/4: None -> stop
- tie s10@1/2: None -> stop
- rest s11@0: - rest/24
- tie s12@0: None -> start
- tie s12@1/2: None -> stop
- tie s13@0: None -> start
- rest s14@0: - rest/24

## bar 162
- tie s1@1/2: None -> start
- rest s2@0: - rest/24
- delete_note s3@0: - F5/8
- move s3@1/4: 1/4 -> 0
- pitch s3@0: A5 -> E5
- accidental s3@0: -1 -> 0
- chord s3@0: True -> False
- duration s3@0: 8 -> 16
- tie s3@0: None -> stop
- rest s3@1/4: + rest/8
- move s3@0: 0 -> 1/2
- pitch s3@0: A5 -> F5
- accidental s3@0: -1 -> 0
- chord s3@0: True -> False
- move s3@0: 0 -> 1/2
- tie s4@0: stop -> None
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- tie s5@0: None -> stop
- tie s5@1/2: None -> start
- tie s5@1/2: None -> start
- rest s6@0: - rest/24
- tie s7@0: stop -> None
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@1/2: None -> start
- tie s11@1/2: None -> start
- tie s11@5/8: None -> stop
- tie s12@1/2: None -> start
- tie s12@5/8: None -> stop
- tie s13@1/2: None -> start
- tie s14@1/2: None -> start

## bar 163
- tie s1@0: None -> start
- tie s1@1/4: None -> stop
- rest s2@0: - rest/24
- insert_note s3@0: + F5/8 tie=start
- insert_note s3@0: + Ab5/8 chord tie=start
- rest s3@1/4: - rest/8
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
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@1/8: None -> stop
- tie s12@0: None -> start
- tie s12@1/8: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start

## bar 164
- rest s2@0: - rest/24
- tie s5@1/4: None -> stop
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@1/8: None -> stop
- tie s12@0: None -> start
- tie s12@1/8: None -> stop
- tie s13@0: None -> start

## bar 165
- rest s2@0: - rest/24
- pitch s3@1/4: G5 -> F5
- pitch s3@1/4: B5 -> A5
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> stop
- tie s11@1/2: None -> start
- tie s11@5/8: None -> stop
- tie s12@1/2: None -> start
- tie s12@5/8: None -> stop
- tie s13@1/2: None -> start

## bar 166
- rest s2@0: - rest/24
- pitch s3@1/4: E5 -> G5
- pitch s3@1/4: G5 -> B5
- accidental s3@1/4: 0 -> -1
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s11@1/2: None -> start
- tie s11@1/2: None -> start
- tie s11@5/8: None -> stop
- tie s11@5/8: None -> stop
- tie s12@1/2: None -> start
- tie s12@5/8: None -> stop
- tie s13@1/2: None -> start

## bar 167
- rest s2@0: - rest/24
- tie s4@1/4: None -> stop
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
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
- rest s2@0: - rest/24
- tie s4@1/4: None -> stop
- tie s5@1/4: None -> stop
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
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
- rest s2@0: - rest/24
- pitch s3@1/4: F5 -> E5
- pitch s3@1/4: A5 -> G5
- accidental s3@1/4: -1 -> 0
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 170
- rest s2@0: - rest/24
- duration s3@0: 24 -> 8
- insert_note s3@1/4: + F5/8
- insert_note s3@1/4: + Ab5/8 chord
- rest s3@1/2: + rest/8
- clef s6@0: bass -> treble
- clef s6@1/2: treble -> bass
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@1/2: None -> start
- tie s14@1/2: None -> start

## bar 171
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/8
- rest s3@0: - rest/8
- delete_note s3@0: - F5/8
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- tie s6@0: both -> start
- tie s6@0: stop -> start
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: both -> start
- tie s12@0: stop -> start
- tie s12@3/8: None -> stop
- tie s13@0: stop -> start
- tie s14@0: None -> start

## bar 172
- tie s1@1/2: None -> start
- rest s3@0: + rest/8
- rest s3@1/4: + rest/8
- delete_note s3@1/2: - Eb5/16
- pitch s3@1/2: D5 -> F5
- accidental s3@1/2: -1 -> 0
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- tie s5@1/2: None -> start
- tie s5@1/2: None -> start
- tie s6@0: None -> stop
- tie s7@1/2: None -> start
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s14@0: None -> stop

## bar 173
- tie s1@0: None -> start
- tie s2@0: both -> start
- pitch s3@0: C5 -> E5
- accidental s3@0: 0 -> -1
- duration s3@0: 8 -> 16
- tie s3@0: None -> start
- insert_note s3@1/2: + Db5/8
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/8
- duration s4@0: 16 -> 24
- tie s4@0: None -> start
- duration s4@0: 16 -> 24
- tie s4@0: None -> start
- tie s5@0: None -> start
- tie s5@0: None -> start
- rest s6@0: - rest/24
- tie s7@0: both -> start
- chord s7@0: True -> False
- duration s7@0: 16 -> 24
- tie s7@0: None -> start
- delete_note s7@0: - C5/16
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: stop -> start
- tie s10@3/8: None -> stop
- tie s11@0: stop -> start
- tie s11@3/8: None -> stop
- tie s12@0: both -> start
- tie s13@0: both -> start
- rest s14@0: - rest/24

## bar 174
- tie s2@0: stop -> None
- insert_note s3@0: + C5/8
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8
- tie s4@0: None -> stop
- tie s4@0: None -> stop
- tie s5@0: None -> stop
- tie s5@0: None -> stop
- tie s7@0: None -> stop
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@1/2: None -> start
- tie s13@0: stop -> None
- tie s14@1/2: None -> start

## bar 175
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- delete_note s3@0: - C5/8
- rest s3@0: - rest/8
- rest s3@0: - rest/8
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- tie s6@0: stop -> start
- tie s6@0: stop -> start
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: stop -> start
- tie s12@0: stop -> start
- tie s12@3/8: None -> stop
- tie s13@0: stop -> start
- tie s14@0: None -> start

## bar 176
- pitch s3@1/4: E5 -> C5
- chord s3@1/4: True -> False
- move s3@1/4: 1/4 -> 0
- move s3@0: 0 -> 1/4
- delete_note s3@1/2: - G4/8
- rest s4@0: - rest/24
- tie s6@0: None -> stop
- tie s6@0: None -> stop
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@3/8: None -> stop
- tie s11@0: None -> stop
- tie s12@5/8: None -> stop
- tie s14@0: None -> stop

## bar 177
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- pitch s3@1/4: A4 -> G4
- accidental s3@1/4: -1 -> 0
- pitch s3@1/4: F5 -> E5
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- clef s6@0: bass -> treble
- pitch s6@1/4: B1 -> G3
- pitch s6@1/4: B2 -> G4
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s12@1/4: + rest/4
- pitch s12@3/8: D4 -> E4
- accidental s12@3/8: -1 -> 0
- duration s12@3/8: 16 -> 4
- insert_note s12@1/2: + E4/4
- insert_note s12@5/8: + F4/4

## bar 178
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- pitch s3@1/4: E5 -> A4
- accidental s3@1/4: 0 -> -1
- pitch s3@1/4: G5 -> F5
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- pitch s6@1/4: B1 -> G3
- pitch s6@1/4: B2 -> G4
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 179
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- pitch s3@1/4: F5 -> E5
- pitch s3@1/4: A5 -> G5
- accidental s3@1/4: -1 -> 0
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- pitch s6@1/4: B1 -> G3
- pitch s6@1/4: B2 -> G4
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 180
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- pitch s3@1/4: G5 -> F5
- pitch s3@1/4: B5 -> A5
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- pitch s6@1/4: B1 -> G3
- pitch s6@1/4: B2 -> G4
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 181
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- tie s3@1/4: None -> stop
- tie s3@1/4: None -> stop
- rest s5@0: - rest/24
- pitch s6@1/4: B1 -> G3
- pitch s6@1/4: B2 -> G4
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- rest s10@1/4: + rest/4
- tie s11@0: None -> start
- rest s11@1/4: + rest/4
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 182
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s5@0: - rest/24
- pitch s6@1/4: B1 -> G3
- pitch s6@1/4: B2 -> G4
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: None -> start
- rest s11@1/4: + rest/4
- tie s12@0: stop -> start
- tie s12@0: stop -> start
- tie s13@0: stop -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 183
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- tie s3@1/4: None -> stop
- rest s5@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s13@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 184
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s5@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@1/4: + rest/4
- tie s11@5/8: None -> stop

## bar 185
- tie s1@1/4: None -> stop
- tie s3@1/4: None -> stop
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@3/8: None -> stop
- tie s11@5/8: None -> stop
- duration s13@0: 16 -> 24
- duration s13@0: 16 -> 24
- tie s13@0: None -> start
- delete_note s13@0: - C3/16 chord
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 186
- tie s1@1/4: None -> stop
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: stop -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 187
- tie s3@1/4: None -> stop
- insert_note s5@1/4: + E4/8
- insert_note s5@1/4: + G4/8 chord
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s12@0: both -> start
- tie s12@0: both -> start
- tie s13@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 188
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s11@1/4: + rest/4
- tie s11@5/8: None -> stop

## bar 189
- tie s3@1/4: None -> stop
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- rest s10@1/4: + rest/4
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
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@5/8: None -> stop
- tie s13@0: None -> start
- tie s13@1/8: None -> stop
- tie s14@0: None -> start
- tie s14@1/8: None -> stop

## bar 191
- tie s1@1/4: None -> stop
- rest s3@1/2: + rest/8
- delete_note s3@3/4: - C5/8
- delete_note s3@3/4: - C6/8 chord
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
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
- rest s3@0: + rest/8
- insert_note s3@1/4: + G5/8
- insert_note s3@1/4: + Bb5/8 chord
- pitch s3@1/2: F5 -> C5
- duration s3@1/2: 24 -> 8
- pitch s3@1/2: A5 -> C6
- accidental s3@1/2: -1 -> 0
- duration s3@1/2: 24 -> 8
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- tie s9@1/2: None -> start
- tie s10@1/2: None -> start
- tie s11@1/2: None -> start
- tie s12@0: stop -> None
- tie s12@1/2: None -> start
- tie s13@1/2: None -> start
- tie s13@5/8: None -> stop

## bar 193
- tie s1@0: both -> start
- tie s2@0: both -> start
- tie s3@0: both -> start
- tie s4@0: stop -> start
- tie s5@0: stop -> start
- tie s5@0: both -> start
- tie s6@0: both -> start
- tie s6@0: both -> start
- tie s7@0: both -> start
- tie s7@0: both -> start
- tie s8@0: both -> start
- tie s8@0: both -> start
- duration s9@0: 4 -> 8/3
- tie s9@0: None -> start
- insert_note s9@1/12: + F2/8/3 tie=stop
- duration s9@1/6: 4 -> 8/3
- duration s9@1/4: 4 -> 8/3
- insert_note s9@1/3: + F2/8/3
- duration s9@5/12: 4 -> 8/3
- duration s9@1/2: 4 -> 8/3
- insert_note s9@7/12: + F2/8/3
- duration s9@2/3: 4 -> 8/3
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

## bar 194
- tie s1@0: both -> start
- duration s2@0: 16 -> 24
- tie s2@0: both -> start
- duration s3@0: 8 -> 24
- tie s3@0: stop -> start
- duration s3@0: 8 -> 24
- tie s3@0: stop -> start
- delete_note s3@3/4: - F5/8
- delete_note s3@3/4: - F5/8
- delete_note s3@3/4: - Ab5/8 chord
- delete_note s3@3/4: - Ab5/8 chord
- tie s4@0: both -> start
- tie s5@0: both -> start
- tie s6@0: both -> start
- tie s6@0: stop -> start
- tie s7@0: stop -> start
- tie s7@0: both -> start
- tie s8@0: both -> start
- tie s8@0: stop -> start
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
- pitch s3@0: E5 -> F5
- tie s3@0: None -> stop
- pitch s3@0: G5 -> A5
- accidental s3@0: 0 -> -1
- tie s3@0: None -> stop
- insert_note s3@1/4: + F5/8
- insert_note s3@1/4: + Ab5/8 chord
- rest s3@1/2: - rest/8
- pitch s3@1/2: G5 -> F5
- pitch s3@1/2: B5 -> A5
- tie s6@0: None -> stop
- tie s7@0: None -> stop
- tie s7@0: stop -> None
- tie s8@0: stop -> None
- tie s10@1/2: None -> stop

## bar 196
- tie s1@0: None -> stop
- tie s1@1/2: None -> start
- tie s2@1/2: None -> start
- insert_note s3@0: + E5/8
- chord s3@1/4: False -> True
- move s3@1/4: 1/4 -> 0
- duration s3@0: 24 -> 8
- rest s3@1/4: + rest/8
- insert_note s3@1/2: + G5/8 tie=start
- move s3@3/4: 3/4 -> 1/2
- duration s3@1/2: 24 -> 8
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- tie s5@1/2: None -> start
- tie s5@1/2: None -> start
- tie s6@1/2: None -> start
- tie s6@1/2: None -> start
- move s7@1/4: 1/4 -> 1/2
- tie s7@1/2: None -> start
- move s7@1/4: 1/4 -> 1/2
- tie s8@1/2: None -> start
- tie s8@1/2: None -> start
- tie s9@1/2: None -> start
- tie s10@1/2: None -> start
- tie s11@1/2: None -> start
- tie s12@1/2: None -> start
- tie s13@1/2: None -> start
- tie s14@1/2: None -> start

## bar 197
- tie s3@0: both -> start
- duration s5@0: 16 -> 24
- duration s5@0: 16 -> 24
- tie s5@0: None -> start
- tie s7@0: None -> start
- duration s9@0: 4 -> 8/3
- tie s9@0: None -> start
- insert_note s9@1/12: + C3/8/3 tie=stop
- duration s9@1/6: 4 -> 8/3
- duration s9@1/4: 4 -> 8/3
- insert_note s9@1/3: + C3/8/3
- duration s9@5/12: 4 -> 8/3
- duration s9@1/2: 4 -> 8/3
- insert_note s9@7/12: + C3/8/3
- duration s9@2/3: 4 -> 8/3
- tie s10@0: None -> start
- tie s10@1/4: None -> stop
- tie s10@1/2: None -> stop
- tie s11@0: None -> start
- tie s11@1/4: None -> stop
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start

## bar 198
- tie s1@0: both -> start
- tie s2@0: both -> start
- duration s3@0: 8 -> 24
- tie s3@0: stop -> start
- duration s3@0: 8 -> 24
- tie s3@0: stop -> start
- delete_note s3@3/4: - G5/8
- delete_note s3@3/4: - G5/8
- delete_note s3@3/4: - Bb5/8 chord
- delete_note s3@3/4: - Bb5/8 chord
- tie s4@0: both -> start
- tie s4@0: both -> start
- duration s5@0: 16 -> 24
- tie s5@0: both -> start
- duration s5@0: 16 -> 24
- tie s5@0: None -> start
- tie s6@0: both -> start
- tie s6@0: both -> start
- tie s7@0: None -> start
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
- tie s14@0: None -> start

## bar 199
- pitch s3@0: F5 -> G5
- tie s3@0: None -> stop
- pitch s3@0: A5 -> B5
- tie s3@0: None -> stop
- insert_note s3@1/4: + G5/8
- insert_note s3@1/4: + Bb5/8 chord
- insert_note s3@1/2: + G5/8
- insert_note s3@1/2: + Bb5/8 chord
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/8
- tie s5@0: stop -> None
- tie s7@0: None -> stop
- tie s8@0: stop -> None
- tie s8@0: stop -> None

## bar 200
- insert_note s3@0: + F5/8
- insert_note s3@0: + Ab5/8 chord
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8
- tie s10@1/2: None -> start
- tie s11@1/2: None -> start
- tie s14@1/2: None -> start

## bar 201
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/8
- rest s3@0: - rest/8
- delete_note s3@0: - F5/8 tie=start
- delete_note s3@0: - Ab5/8 chord
- rest s4@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> stop
- tie s13@0: stop -> None

## bar 202
- tie s1@1/2: None -> start
- rest s2@0: - rest/24
- rest s3@0: + rest/8
- rest s3@1/4: + rest/8
- duration s3@1/2: 24 -> 8
- tie s3@1/2: stop -> start
- pitch s3@1/2: B5 -> A5
- duration s3@1/2: 24 -> 8
- tie s3@1/2: None -> start
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- tie s5@1/2: None -> start
- tie s5@1/2: None -> start
- rest s6@0: - rest/24
- tie s7@1/2: None -> start
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s11@0: None -> stop
- tie s14@0: None -> stop

## bar 203
- tie s1@0: None -> stop
- tie s1@1/2: None -> stop
- rest s2@0: - rest/24
- duration s3@0: 8 -> 24
- tie s3@0: None -> stop
- pitch s3@0: A5 -> B5
- duration s3@0: 8 -> 24
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/8
- tie s4@1/2: None -> stop
- rest s6@0: - rest/24
- tie s7@0: None -> stop
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s11@0: stop -> None
- tie s13@0: stop -> None
- rest s14@0: - rest/24

## bar 204
- rest s2@0: - rest/24
- insert_note s3@0: + F5/8
- insert_note s3@0: + Ab5/8 chord tie=stop
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8
- tie s4@0: None -> stop
- tie s5@0: None -> stop
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@1/2: None -> start
- tie s11@1/2: None -> start
- tie s12@1/2: None -> start
- tie s13@1/2: None -> start
- tie s14@1/2: None -> start

## bar 205
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/8
- rest s3@0: - rest/8
- delete_note s3@0: - F5/8
- delete_note s3@0: - Ab5/8 chord
- rest s4@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s12@0: None -> stop

## bar 206
- tie s1@1/2: None -> stop
- delete_note s3@0: - Db5/8
- move s3@1/4: 1/4 -> 0
- move s3@0: 0 -> 1/4
- chord s3@0: True -> False
- move s3@0: 0 -> 1/2
- tie s3@1/2: None -> stop
- insert_note s3@1/2: + Ab5/8 chord
- tie s11@0: None -> stop
- tie s14@0: None -> stop

## bar 207
- pitch s3@0: E5 -> D5
- pitch s3@0: G5 -> F5
- accidental s3@0: -1 -> 0
- tie s11@1/2: None -> stop

## bar 208
- pitch s3@0: F5 -> E5
- accidental s3@0: 0 -> -1
- pitch s3@0: A5 -> G5
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 209
- pitch s3@0: G5 -> F5
- accidental s3@0: -1 -> 0
- pitch s3@0: B5 -> A5
- rest s3@1/4: + rest/8
- rest s3@1/2: + rest/8
- delete_note s3@3/4: - Gb5/8
- delete_note s3@3/4: - Gb5/8
- delete_note s3@3/4: - Bb5/8 chord
- delete_note s3@3/4: - C6/8 chord

## bar 210
- pitch s3@0: F5 -> G5
- accidental s3@0: 0 -> -1
- pitch s3@0: A5 -> B5
- insert_note s3@1/4: + Gb5/8
- insert_note s3@1/4: + Bb5/8 chord
- insert_note s3@1/2: + Gb5/8
- insert_note s3@1/2: + C6/8 chord
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/8
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 211
- pitch s3@0: E5 -> F5
- accidental s3@0: -1 -> 0
- pitch s3@0: G5 -> A5
- rest s10@1/4: + rest/4
- rest s11@1/4: + rest/4
- rest s12@1/4: + rest/4

## bar 212
- pitch s3@0: F5 -> E5
- accidental s3@0: 0 -> -1
- pitch s3@0: A5 -> G5
- rest s6@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s11@1/4: + rest/4
- rest s12@1/4: + rest/4

## bar 213
- pitch s3@0: B5 -> F5
- accidental s3@0: -1 -> 0
- chord s3@0: True -> False
- delete_note s3@0: - G5/8
- delete_note s3@0: - G5/8
- delete_note s3@0: - Bb5/8 chord
- delete_note s3@0: - C6/8 chord
- chord s3@0: False -> True
- rest s3@1/4: + rest/8
- rest s3@1/2: + rest/8

## bar 214
- pitch s3@0: D5 -> G5
- accidental s3@0: -1 -> 0
- duration s3@0: 24 -> 8
- tie s3@0: start -> None
- duration s3@0: 24 -> 8
- tie s3@0: start -> None
- insert_note s3@1/4: + G5/8
- insert_note s3@1/4: + Bb5/8 chord
- insert_note s3@1/2: + Ab5/8
- insert_note s3@1/2: + C6/8 chord
- rest s6@0: - rest/24

## bar 215
- tie s3@0: stop -> start
- tie s3@0: stop -> start
- tie s4@0: None -> start
- duration s6@0: 16 -> 24
- tie s7@0: None -> start
- rest s8@0: - rest/24
- rest s9@0: - rest/24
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
- pitch s3@0: C5 -> D5
- accidental s3@0: 0 -> -1
- duration s3@0: 16 -> 24
- pitch s3@0: A5 -> B5
- chord s3@0: False -> True
- delete_note s3@3/4: - Eb5/8
- duration s6@0: 16 -> 24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 217
- pitch s3@0: F5 -> C5
- chord s3@0: True -> False
- duration s3@0: 16 -> 24
- tie s3@0: None -> stop
- insert_note s3@1/2: + Eb5/8

## bar 218
- pitch s3@0: G5 -> F5
- pitch s3@0: B5 -> A5
- duration s7@0: 16 -> 24

## bar 219
- pitch s3@0: E5 -> G5
- accidental s3@0: -1 -> 0
- pitch s3@0: A5 -> B5
- duration s6@0: 16 -> 24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 220
- pitch s3@0: G5 -> E5

## bar 221
- pitch s3@0: F5 -> G5
- accidental s3@0: 0 -> -1

## bar 222
- pitch s3@0: G5 -> F5
- pitch s3@0: B5 -> A5
- duration s7@0: 16 -> 24

## bar 223
- pitch s3@0: E5 -> G5
- accidental s3@0: -1 -> 0
- duration s3@0: 8 -> 24
- pitch s3@0: A5 -> B5
- duration s3@0: 8 -> 24
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/8
- duration s6@0: 16 -> 24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 224
- insert_note s3@0: + Eb5/8
- insert_note s3@0: + Ab5/8 chord
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8

## bar 225
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 226
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 227
- split_bar: bar 227 at 0
- insert_note s4@0: + F4/24
- insert_note s4@0: + Bb5/8 tie=stop
- insert_note s4@1/4: + F5/8
- insert_note s4@1/2: + Ab5/8
- insert_note s5@0: + Ab3/24
- insert_note s5@0: + C4/24

## bar 228
- merge_bar: bar 228 + bar 229
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s3@3/4: - rest/20
- delete_note s4@0: - F4/24
- delete_note s4@0: - Bb5/8
- delete_note s4@0: - F5/8
- delete_note s4@0: - A5/8
- tie s4@0: None -> stop
- delete_note s5@0: - Ab3/24
- delete_note s5@0: - C4/16
- move s5@1/4: 1/4 -> 0
- duration s5@0: 16 -> 24
- duration s5@0: 16 -> 24
- rest s6@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24
- rest s14@0: - rest/24

## bar 229
- rest s1@0: - rest/20
- rest s2@0: - rest/20
- rest s3@0: - rest/24
- rest s4@0: - rest/20
- rest s5@0: - rest/20
- rest s6@0: - rest/20
- rest s7@0: - rest/20
- rest s8@0: - rest/20
- rest s9@0: - rest/20
- rest s10@1/2: + rest/4
- rest s11@1/2: + rest/4
- rest s12@1/2: + rest/4
- rest s13@1/2: + rest/4
- rest s14@1/2: + rest/4

## bar 230
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 231
- split_bar: bar 231 at 0
- insert_note s4@0: + F4/24
- insert_note s4@0: + Bb5/8
- insert_note s4@1/4: + F5/8
- insert_note s4@1/2: + Ab5/8
- insert_note s5@0: + Ab3/24
- insert_note s5@0: + C4/24

## bar 232
- merge_bar: bar 232 + bar 233
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s3@3/4: - rest/24
- delete_note s4@0: - F4/24
- delete_note s4@0: - Bb5/8
- delete_note s4@0: - F5/8
- delete_note s4@0: - A5/8
- delete_note s5@0: - Ab3/24
- delete_note s5@0: - C4/24
- rest s6@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24
- rest s14@0: - rest/24

## bar 233
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 234
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- delete_note s3@0: - F#5/24
- delete_note s3@0: - A5/24 chord
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 235
- split_bar: bar 235 at 0
- insert_note s1@0: + D6/24 tie=start
- insert_note s2@0: + D5/24 tie=start
- insert_note s3@0: + F#5/24 tie=start
- insert_note s3@0: + A5/24 chord tie=start
- insert_note s5@0: + F#3/24 tie=start
- insert_note s5@0: + A3/24 chord tie=start
- insert_note s12@0: + D3/24 tie=start
- insert_note s12@0: + D4/24 chord tie=start
- insert_note s13@0: + D3/24 tie=start

## bar 236
- merge_bar: bar 236 + bar 237
- delete_note s1@3/4: - D6/24 tie=both
- delete_note s2@3/4: - D5/24 tie=both
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s3@1/4: None -> stop
- tie s3@1/4: None -> stop
- tie s3@1/2: None -> stop
- tie s3@1/2: None -> stop
- delete_note s3@3/4: - F#5/16
- delete_note s3@3/4: - A5/16 chord
- rest s4@0: - rest/24
- rest s4@0: - rest/24
- delete_note s5@0: - F#3/24
- delete_note s5@0: - A3/24 chord
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s5@1/4: None -> stop
- tie s5@1/2: None -> stop
- tie s5@1/2: None -> stop
- rest s6@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s11@0: - rest/24
- duration s12@0: 16 -> 24
- duration s12@0: 16 -> 24
- tie s12@0: None -> start
- delete_note s12@0: - Eb4/16 chord
- delete_note s12@1: - D3/24 tie=both
- delete_note s12@1: - Db4/24 chord
- delete_note s13@3/4: - D3/24 tie=both
- rest s14@0: - rest/24
- rest s14@0: - rest/24

## bar 237
- split_bar: bar 237 at 0
- insert_note s1@0: + D6/24 tie=start
- insert_note s2@0: + D5/24 tie=start
- insert_note s3@0: + F#5/24 tie=start
- insert_note s3@0: + A5/24 chord tie=start
- insert_note s5@0: + F#3/24 tie=start
- insert_note s5@0: + A3/24 chord tie=start
- insert_note s12@0: + D3/24 tie=start
- insert_note s12@0: + D4/24 chord tie=start
- insert_note s13@0: + D3/24 tie=start

## bar 238
- merge_bar: bar 238 + bar 239
- split_bar: bar 238 at 3/4
- tie s1@0: both -> start
- tie s2@0: both -> start
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s3@1/4: None -> stop
- tie s3@1/2: None -> stop
- tie s3@1/2: None -> stop
- rest s4@0: - rest/24
- insert_note s5@0: + G3/8 tie=start
- pitch s5@1/4: F3 -> B3
- accidental s5@1/4: 1 -> 0
- chord s5@1/4: False -> True
- move s5@1/4: 1/4 -> 0
- duration s5@0: 24 -> 8
- tie s5@0: None -> start
- chord s5@1/4: True -> False
- duration s5@1/4: 24 -> 8
- tie s5@1/4: None -> stop
- insert_note s5@1/4: + C#4/8 chord
- insert_note s5@1/2: + B3/8 tie=stop
- insert_note s5@1/2: + D4/8 chord tie=stop
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- duration s12@0: 16 -> 24
- tie s12@0: both -> start
- accidental s12@0: -1 -> 0
- duration s12@0: 16 -> 24
- tie s12@0: None -> start
- delete_note s12@0: - Eb4/16 chord
- tie s13@0: both -> start
- rest s14@0: - rest/24

## bar 239
- merge_bar: bar 239 + bar 240
- split_bar: bar 239 at 3/4
- tie s1@0: both -> start
- tie s2@0: both -> start
- duration s3@0: 16 -> 24
- tie s3@0: None -> start
- duration s3@0: 16 -> 24
- tie s3@0: None -> start
- rest s4@0: - rest/24
- pitch s5@0: B3 -> F3
- accidental s5@0: 0 -> 1
- chord s5@0: True -> False
- duration s5@0: 8 -> 24
- tie s5@0: None -> start
- delete_note s5@0: - G3/8
- delete_note s5@1/2: - C#4/8 chord
- chord s5@1/2: False -> True
- move s5@1/2: 1/2 -> 0
- duration s5@0: 8 -> 24
- tie s5@0: None -> start
- delete_note s5@3/4: - B3/8
- delete_note s5@3/4: - D4/8 chord
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- tie s12@0: both -> start
- accidental s12@0: -1 -> 0
- tie s12@0: None -> start
- tie s13@0: both -> start
- rest s14@0: - rest/24

## bar 240
- merge_bar: bar 240 + bar 241
- split_bar: bar 240 at 3/4
- pitch s1@0: D6 -> F6
- tie s1@0: stop -> None
- pitch s2@0: D5 -> B5
- accidental s2@0: 0 -> -1
- tie s2@0: stop -> None
- delete_note s3@0: - G5/24 chord
- insert_note s4@0: + C5/24
- insert_note s4@0: + C6/24 chord
- rest s4@3/4: - rest/24
- accidental s5@0: 1 -> 0
- accidental s5@0: 0 -> -1
- rest s6@0: - rest/24
- insert_note s7@0: + G4/24
- insert_note s7@0: + D5/24 chord tie=stop
- rest s7@3/4: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- duration s12@0: 16 -> 24
- tie s12@0: both -> stop
- accidental s12@0: -1 -> 0
- duration s12@0: 16 -> 24
- tie s12@0: None -> stop
- delete_note s12@0: - Eb4/16 chord
- tie s13@0: both -> None
- rest s14@0: - rest/24

## bar 241
- merge_bar: bar 241 + bar 242
- delete_note s1@0: - F6/24
- delete_note s1@0: - F6/16
- accidental s1@0: 0 -> -1
- chord s1@0: True -> False
- duration s1@0: 16 -> 24
- delete_note s2@3/4: - Bb5/24
- delete_note s3@3/4: - Eb5/24
- delete_note s3@3/4: - Gb5/24 chord
- delete_note s4@3/4: - C5/24
- delete_note s4@3/4: - C6/24 chord
- delete_note s5@0: - F3/24
- delete_note s5@0: - G3/24 chord
- delete_note s5@0: - Ab3/24 chord
- rest s6@0: - rest/24
- rest s6@0: - rest/24
- delete_note s7@0: - G4/24
- delete_note s7@0: - D5/24 chord
- move s7@3/4: 3/4 -> 0
- rest s8@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s9@0: - rest/24
- insert_note s10@0: + Bb5/8/3
- insert_note s10@1/12: + Bb5/8/3
- insert_note s10@1/6: + Bb5/8/3
- rest s10@1/4: - rest/24
- duration s10@1/4: 4 -> 8/3
- duration s10@1/3: 4 -> 8/3
- duration s10@5/12: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- duration s10@7/12: 4 -> 8/3
- duration s10@2/3: 4 -> 8/3
- rest s11@0: - rest/24
- delete_note s12@0: - D3/24 tie=stop
- delete_note s12@0: - Db4/24 chord
- delete_note s13@0: - D3/24 tie=stop
- rest s14@0: - rest/24

## bar 242
- accidental s1@0: 0 -> -1
- chord s1@0: True -> False
- duration s1@0: 16 -> 24
- delete_note s1@0: - F6/16
- pitch s3@0: D5 -> E5
- duration s3@0: 8 -> 24
- pitch s3@0: F5 -> G5
- accidental s3@0: 0 -> -1
- duration s3@0: 8 -> 24
- delete_note s3@3/4: - Db5/8
- delete_note s3@3/4: - Db5/8 tie=start
- delete_note s3@3/4: - F5/8 chord
- delete_note s3@3/4: - F5/8 chord
- tie s4@0: None -> stop
- tie s6@0: None -> stop
- duration s7@0: 16 -> 24
- tie s8@0: None -> stop
- duration s10@0: 4 -> 8/3
- insert_note s10@1/12: + C6/8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- insert_note s10@1/3: + C6/8/3
- duration s10@5/12: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- insert_note s10@7/12: + C6/8/3
- duration s10@2/3: 4 -> 8/3
- duration s12@0: 4 -> 8/3
- accidental s12@0: 0 -> -1
- duration s12@0: 4 -> 8/3
- duration s12@1/12: 4 -> 8/3
- insert_note s12@1/12: + Gb4/8/3 chord
- insert_note s12@1/6: + Ab3/8/3
- accidental s12@1/12: 0 -> -1
- move s12@1/12: 1/12 -> 1/6
- duration s12@1/6: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- accidental s12@1/4: 0 -> -1
- duration s12@1/4: 4 -> 8/3
- insert_note s12@1/3: + Ab3/8/3
- insert_note s12@1/3: + Gb4/8/3 chord
- duration s12@5/12: 4 -> 8/3
- accidental s12@5/12: 0 -> -1
- duration s12@5/12: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- accidental s12@1/2: 0 -> -1
- duration s12@1/2: 4 -> 8/3
- insert_note s12@7/12: + Ab3/8/3
- insert_note s12@7/12: + Gb4/8/3 chord
- duration s12@2/3: 4 -> 8/3
- accidental s12@2/3: 0 -> -1
- duration s12@2/3: 4 -> 8/3

## bar 243
- tie s3@0: stop -> None
- pitch s3@0: B5 -> F5
- accidental s3@0: -1 -> 0
- pitch s3@1/4: G5 -> F5
- accidental s3@1/4: -1 -> 0
- tie s3@1/2: None -> start
- pitch s3@1/2: G5 -> F5
- accidental s3@1/2: -1 -> 0
- tie s4@1/2: None -> start
- tie s5@1/2: None -> start
- duration s10@0: 4 -> 8/3
- insert_note s10@1/12: + Db6/8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- insert_note s10@1/3: + Db6/8/3
- duration s10@5/12: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- tie s10@1/2: None -> start
- insert_note s10@7/12: + Db6/8/3 tie=stop
- duration s10@2/3: 4 -> 8/3
- tie s11@1/2: None -> start
- tie s11@7/12: None -> stop
- duration s12@0: 4 -> 8/3
- duration s12@1/12: 4 -> 8/3
- duration s12@1/6: 4 -> 8/3
- insert_note s12@1/4: + F3/8/3
- duration s12@1/3: 4 -> 8/3
- insert_note s12@5/12: + F3/8/3
- duration s12@1/2: 4 -> 8/3
- tie s12@1/2: None -> start
- insert_note s12@7/12: + F3/8/3 tie=stop
- duration s12@2/3: 4 -> 8/3
- chord s13@0: True -> False
- duration s13@0: 16 -> 24
- delete_note s13@0: - C3/16
- chord s14@0: True -> False
- duration s14@0: 16 -> 24
- delete_note s14@0: - C3/16

## bar 244
- tie s1@0: stop -> None
- rest s2@0: - rest/24
- pitch s3@0: E5 -> D5
- pitch s3@0: G5 -> B5
- tie s3@0: stop -> None
- pitch s3@1/4: E5 -> D5
- pitch s3@1/2: E5 -> D5
- tie s4@1/2: None -> start
- tie s5@1/2: None -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- insert_note s10@1/4: + Bb5/8/3
- duration s10@1/3: 4 -> 8/3
- insert_note s10@5/12: + Bb5/8/3
- duration s10@1/2: 4 -> 8/3
- tie s10@1/2: None -> start
- insert_note s10@7/12: + Bb5/8/3 tie=stop
- duration s10@2/3: 4 -> 8/3
- tie s11@1/2: None -> start
- tie s11@7/12: None -> stop
- duration s12@0: 4 -> 8/3
- insert_note s12@1/12: + Bb3/8/3
- duration s12@1/6: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- insert_note s12@1/3: + Bb3/8/3
- duration s12@5/12: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- tie s12@1/2: None -> start
- insert_note s12@7/12: + Bb3/8/3 tie=stop
- duration s12@2/3: 4 -> 8/3

## bar 245
- tie s1@0: stop -> None
- tie s2@1/2: None -> start
- tie s3@0: stop -> None
- tie s3@1/2: None -> start
- tie s3@1/2: None -> start
- accidental s4@0: 0 -> -1
- tie s4@0: None -> stop
- tie s4@1/2: None -> start
- accidental s5@0: 0 -> -1
- tie s5@0: None -> stop
- tie s5@0: stop -> None
- tie s5@1/2: None -> start
- tie s5@1/2: None -> start
- rest s6@0: - rest/24
- tie s7@1/2: None -> start
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- insert_note s10@1/4: + Gb5/8/3
- duration s10@1/3: 4 -> 8/3
- insert_note s10@5/12: + Gb5/8/3
- duration s10@1/2: 4 -> 8/3
- tie s10@1/2: None -> start
- insert_note s10@7/12: + Gb5/8/3 tie=stop
- duration s10@2/3: 4 -> 8/3
- tie s11@1/2: None -> start
- tie s11@7/12: None -> stop
- duration s12@0: 4 -> 8/3
- insert_note s12@1/12: + Gb3/8/3
- duration s12@1/6: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- insert_note s12@1/3: + Gb3/8/3
- duration s12@5/12: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- tie s12@1/2: None -> start
- insert_note s12@7/12: + Gb3/8/3 tie=stop
- duration s12@2/3: 4 -> 8/3

## bar 246
- pitch s3@0: D5 -> E5
- tie s3@0: None -> stop
- pitch s3@0: F5 -> G5
- accidental s3@0: 0 -> -1
- insert_note s3@1/4: + Eb5/8
- insert_note s3@1/4: + Gb5/8 chord
- insert_note s3@1/2: + Eb5/8
- insert_note s3@1/2: + Gb5/8 chord
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/8
- tie s6@0: None -> stop
- tie s7@0: None -> stop
- tie s10@1/2: None -> stop
- duration s11@1/2: 4 -> 8/3
- duration s11@7/12: 4 -> 8/3
- duration s11@2/3: 4 -> 8/3
- duration s12@0: 4 -> 8/3
- duration s12@0: 4 -> 8/3
- duration s12@1/12: 4 -> 8/3
- insert_note s12@1/12: + Gb3/8/3 chord
- insert_note s12@1/6: + Eb3/8/3
- move s12@1/12: 1/12 -> 1/6
- duration s12@1/6: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- insert_note s12@1/3: + Eb3/8/3
- insert_note s12@1/3: + Gb3/8/3 chord
- duration s12@5/12: 4 -> 8/3
- duration s12@5/12: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- insert_note s12@7/12: + Eb3/8/3
- insert_note s12@7/12: + Gb3/8/3 chord
- duration s12@2/3: 4 -> 8/3
- duration s12@2/3: 4 -> 8/3

## bar 247
- tie s1@0: None -> start
- tie s2@0: None -> start
- insert_note s3@0: + Db5/8 tie=start
- insert_note s3@0: + F5/8 chord tie=start
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8
- tie s4@0: None -> start
- tie s4@0: None -> start
- duration s5@0: 16 -> 24
- tie s5@0: None -> start
- duration s5@0: 16 -> 24
- tie s5@0: None -> start
- tie s6@0: None -> start
- tie s6@0: None -> start
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s10@3/8: None -> stop
- tie s11@0: None -> start
- rest s11@1/4: + rest/4
- tie s13@0: None -> start
- tie s13@1/8: None -> stop
- tie s14@0: None -> start

## bar 248
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- delete_note s3@0: - Db5/8
- rest s3@0: - rest/8
- rest s3@0: - rest/8
- delete_note s3@0: - F5/8 chord
- rest s4@0: - rest/24
- duration s5@0: 16 -> 24
- duration s5@0: 16 -> 24
- tie s5@0: None -> stop
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@3/8: None -> stop
- tie s10@1/2: None -> stop
- tie s10@5/8: None -> stop

## bar 249
- tie s1@0: None -> start
- tie s2@0: None -> start
- insert_note s3@0: + Db5/8 tie=start
- insert_note s3@0: + F5/8 chord tie=start
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8
- tie s4@0: None -> start
- tie s4@0: None -> start
- duration s5@0: 16 -> 24
- duration s5@0: 16 -> 24
- tie s6@0: None -> start
- tie s6@0: None -> start
- tie s8@0: None -> start
- tie s8@0: None -> start
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start

## bar 250
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- delete_note s3@0: - F5/8
- rest s3@0: - rest/8
- rest s3@0: - rest/8
- delete_note s3@0: - Ab5/8 chord
- rest s4@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@1/8: None -> stop
- tie s10@1/4: None -> stop
- tie s10@3/8: None -> stop
- tie s10@1/2: None -> stop

## bar 251
- tie s1@0: None -> start
- tie s2@0: None -> start
- delete_note s3@1/4: - F5/8
- delete_note s3@1/4: - Ab5/8 chord
- move s3@1/4: 1/4 -> 0
- tie s3@0: None -> start
- move s3@1/4: 1/4 -> 0
- tie s3@0: None -> start
- move s3@0: 0 -> 1/4
- rest s3@1/2: + rest/8
- tie s4@0: None -> start
- tie s4@0: None -> start
- duration s5@0: 16 -> 24
- duration s5@0: 16 -> 24
- tie s6@0: None -> start
- tie s6@0: None -> start
- tie s7@0: None -> start
- tie s7@0: None -> start
- tie s8@0: None -> start
- tie s8@0: None -> start
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s11@0: None -> start
- duration s12@0: 16 -> 24
- duration s12@0: 16 -> 24
- tie s13@0: None -> start
- tie s14@0: None -> start

## bar 252
- tie s1@1/4: None -> stop
- tie s2@1/4: None -> stop
- rest s3@0: + rest/8
- insert_note s3@1/4: + F5/8 tie=stop
- insert_note s3@1/4: + Ab5/8 chord tie=stop
- pitch s3@1/2: E5 -> F5
- accidental s3@1/2: -1 -> 0
- duration s3@1/2: 24 -> 8
- pitch s3@1/2: G5 -> A5
- duration s3@1/2: 24 -> 8
- tie s4@1/4: None -> stop
- tie s6@1/4: None -> stop
- tie s7@1/4: None -> stop
- tie s9@1/4: None -> stop
- tie s10@1/8: None -> stop

## bar 253
- tie s4@0: None -> stop
- duration s6@0: 16 -> 24
- insert_note s7@0: + C5/24
- move s7@3/4: 3/4 -> 0
- tie s8@0: None -> stop
- duration s12@0: 16 -> 24

## bar 254
- pitch s3@0: D5 -> E5
- pitch s3@0: F5 -> G5
- accidental s3@0: 0 -> -1
- duration s6@0: 16 -> 24
- insert_note s7@0: + C5/24
- move s7@3/4: 3/4 -> 0
- duration s12@0: 16 -> 24
- tie s12@0: start -> None

## bar 255
- tie s2@0: None -> stop
- pitch s3@0: E5 -> D5
- pitch s3@0: G5 -> F5
- accidental s3@0: -1 -> 0
- insert_note s7@0: + D5/24
- move s7@3/4: 3/4 -> 0
- duration s7@0: 16 -> 24
- duration s12@0: 16 -> 24
- duration s12@0: 16 -> 24
- tie s12@0: stop -> None

## bar 256
- pitch s3@0: D5 -> E5
- pitch s3@0: F5 -> G5
- accidental s3@0: 0 -> -1
- duration s6@0: 16 -> 24
- insert_note s7@0: + C5/24
- move s7@3/4: 3/4 -> 0
- duration s12@0: 16 -> 24
- tie s12@0: start -> None

## bar 257
- pitch s3@0: E5 -> D5
- pitch s3@0: G5 -> F5
- accidental s3@0: -1 -> 0
- insert_note s7@0: + D5/24
- move s7@3/4: 3/4 -> 0
- duration s7@0: 16 -> 24
- duration s12@0: 16 -> 24
- duration s12@0: 16 -> 24
- tie s12@0: both -> None

## bar 258
- pitch s3@0: D5 -> E5
- duration s3@0: 8 -> 24
- pitch s3@0: F5 -> G5
- accidental s3@0: 0 -> -1
- duration s3@0: 8 -> 24
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/8
- duration s6@0: 16 -> 24
- insert_note s7@0: + C5/24
- move s7@3/4: 3/4 -> 0
- duration s12@0: 16 -> 24
- tie s12@0: stop -> None

## bar 259
- insert_note s3@0: + Db5/8
- insert_note s3@0: + F5/8 chord
- duration s3@1/4: 24 -> 8
- rest s3@1/2: + rest/8
- move s5@1/2: 1/2 -> 5/8
- move s5@1/2: 1/2 -> 5/8
- move s6@1/2: 1/2 -> 5/8
- move s6@1/2: 1/2 -> 5/8
- move s7@1/2: 1/2 -> 5/8
- move s7@1/2: 1/2 -> 5/8
- rest s8@0: - rest/24
- rest s9@0: - rest/24

## bar 260
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- move s5@1/2: 1/2 -> 5/8
- move s5@1/2: 1/2 -> 5/8
- move s6@1/2: 1/2 -> 5/8
- move s6@1/2: 1/2 -> 5/8
- move s7@1/2: 1/2 -> 5/8
- move s7@1/2: 1/2 -> 5/8
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 261
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- move s5@1/2: 1/2 -> 5/8
- move s5@1/2: 1/2 -> 5/8
- move s6@1/2: 1/2 -> 5/8
- move s6@1/2: 1/2 -> 5/8
- move s7@1/2: 1/2 -> 5/8
- move s7@1/2: 1/2 -> 5/8
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 262
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 263
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s14@0: - rest/24

## bar 264
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s14@0: - rest/24

## bar 265
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s10@0: None -> stop
- rest s14@0: - rest/24

## bar 266
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- tie s13@0: None -> stop
- rest s14@0: - rest/24

## bar 267
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- tie s5@0: None -> stop
- move s6@1/2: 1/2 -> 5/8
- move s6@1/2: 1/2 -> 5/8
- move s7@1/2: 1/2 -> 5/8
- move s7@1/2: 1/2 -> 5/8
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 268
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- move s6@1/2: 1/2 -> 5/8
- move s6@1/2: 1/2 -> 5/8
- move s7@1/2: 1/2 -> 5/8
- move s7@1/2: 1/2 -> 5/8
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 269
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- move s5@1/2: 1/2 -> 5/8
- move s5@1/2: 1/2 -> 5/8
- move s6@1/2: 1/2 -> 5/8
- move s6@1/2: 1/2 -> 5/8
- move s7@1/2: 1/2 -> 5/8
- move s7@1/2: 1/2 -> 5/8
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 270
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 271
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s14@0: - rest/24

## bar 272
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s14@0: - rest/24

## bar 273
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s14@0: - rest/24

## bar 274
- split_bar: bar 274 at 0
- insert_note s10@0: + Bb5/16
- insert_note s10@1/2: + G5/8
- insert_note s11@0: + C4/8
- insert_note s11@1/4: + C4/8
- rest s11@1/2: + rest/8
- insert_note s12@0: + G3/8
- insert_note s12@1/4: + G3/8
- rest s12@1/2: + rest/8
- insert_note s13@0: + E3/8
- insert_note s13@1/4: + E3/8
- rest s13@1/2: + rest/8

## bar 275
- merge_bar: bar 275 + bar 276
- move s1@3/4: 3/4 -> 0
- move s1@0: 0 -> 1/2
- duration s1@1/2: 24 -> 4
- move s1@0: 0 -> 5/8
- rest s1@1/2: - rest/4
- move s2@3/4: 3/4 -> 0
- move s2@0: 0 -> 1/2
- duration s2@1/2: 24 -> 4
- move s2@0: 0 -> 5/8
- rest s2@1/2: - rest/4
- delete_note s3@3/4: - C5/8
- delete_note s3@3/4: - C5/8
- delete_note s3@3/4: - C5/4
- delete_note s3@3/4: - Ab5/8 chord
- delete_note s3@3/4: - Ab5/8 chord
- delete_note s3@3/4: - Ab5/4 chord
- rest s4@0: - rest/24
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s5@0: - rest/24
- move s6@3/4: 3/4 -> 0
- rest s6@1/2: - rest/4
- move s6@5/8: 5/8 -> 0
- move s6@0: 0 -> 1/2
- duration s6@1/2: 24 -> 4
- move s6@1/2: 1/2 -> 5/8
- move s6@1/2: 1/2 -> 5/8
- rest s7@0: - rest/24
- rest s7@0: - rest/24
- move s8@3/4: 3/4 -> 0
- rest s8@1/2: - rest/4
- move s8@5/8: 5/8 -> 0
- move s8@0: 0 -> 1/2
- duration s8@1/2: 24 -> 4
- move s8@1/2: 1/2 -> 5/8
- move s8@1/2: 1/2 -> 5/8
- move s9@3/4: 3/4 -> 0
- move s9@0: 0 -> 1/2
- duration s9@1/2: 24 -> 4
- move s9@0: 0 -> 5/8
- rest s9@1/2: - rest/4
- delete_note s10@0: - Bb5/16
- delete_note s10@0: - G5/8
- duration s11@1/2: 8 -> 4
- duration s11@5/8: 8 -> 4
- delete_note s11@3/4: - C4/8
- rest s11@3/4: - rest/4
- delete_note s11@3/4: - C4/4
- delete_note s12@0: - G3/8
- delete_note s12@0: - G3/8
- move s12@1/4: 1/4 -> 0
- move s12@1/4: 1/4 -> 0
- move s12@0: 0 -> 1/2
- duration s12@1/2: 8 -> 4
- move s12@1/2: 1/2 -> 5/8
- move s12@1/2: 1/2 -> 5/8
- rest s12@1/2: - rest/4
- delete_note s13@0: - E3/8
- delete_note s13@0: - E3/8
- move s13@1/4: 1/4 -> 0
- move s13@0: 0 -> 1/2
- duration s13@1/2: 8 -> 4
- move s13@1/2: 1/2 -> 5/8
- rest s13@1/2: - rest/4
- move s14@3/4: 3/4 -> 0
- move s14@0: 0 -> 1/2
- duration s14@1/2: 24 -> 4
- move s14@0: 0 -> 5/8
- rest s14@1/2: - rest/4

## bar 276
- pitch s3@0: G5 -> A5
- accidental s3@0: 0 -> -1
- pitch s3@1/4: G5 -> A5
- accidental s3@1/4: 0 -> -1
- duration s3@1/2: 8 -> 4
- insert_note s3@5/8: + C5/4
- insert_note s3@5/8: + Ab5/4 chord
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s7@0: - rest/24

## bar 277
- insert_note s3@0: + C5/8
- insert_note s3@0: + G5/8 chord
- insert_note s3@1/4: + C5/8
- insert_note s3@1/4: + G5/8 chord
- rest s3@3/4: - rest/8
- rest s3@3/4: - rest/4
- rest s3@3/4: - rest/4
- rest s4@0: - rest/24
- rest s5@0: - rest/24
- rest s7@0: - rest/24

## bar 278
- duration s3@0: 24 -> 8
- rest s3@1/4: + rest/8
- rest s3@1/2: + rest/4
- rest s3@5/8: + rest/4

## bar 279
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 280
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- tie s4@0: both -> start
- tie s5@0: stop -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 281
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- duration s4@0: 16 -> 24
- tie s4@0: both -> start
- duration s4@0: 16 -> 24
- tie s5@0: None -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 282
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- rest s3@0: - rest/24
- delete_note s3@0: - Db5/24 tie=start
- duration s4@0: 16 -> 24
- tie s4@0: stop -> start
- duration s4@0: 16 -> 24
- tie s4@0: stop -> start
- chord s5@0: True -> False
- tie s5@0: None -> start
- tie s5@0: both -> start
- delete_note s5@0: - C3/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 283
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- tie s3@0: stop -> start
- rest s3@0: - rest/24
- tie s5@0: None -> start
- tie s5@0: both -> start
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 284
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- chord s3@0: True -> False
- duration s3@0: 16 -> 24
- tie s3@0: None -> stop
- rest s3@0: - rest/24
- delete_note s3@0: - C5/16
- chord s5@0: True -> False
- tie s5@0: None -> stop
- delete_note s5@0: - Ab2/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 285
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- tie s3@0: None -> start
- rest s3@0: - rest/24
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 286
- rest s1@0: - rest/24
- rest s2@0: - rest/24
- duration s3@0: 32 -> 24
- tie s3@0: None -> stop
- rest s3@0: - rest/32
- rest s6@0: - rest/24
- rest s7@0: - rest/24
- rest s8@0: - rest/24
- rest s9@0: - rest/24
- rest s10@0: - rest/24
- rest s11@0: - rest/24
- rest s12@0: - rest/24
- rest s13@0: - rest/24
- rest s14@0: - rest/24

## bar 287
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- tie s4@0: None -> start
- tie s4@0: None -> start
- rest s5@0: - rest/32
- tie s6@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s9@0: None -> start
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- tie s11@1/2: start -> None
- tie s12@0: None -> start
- tie s12@1/16: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 288
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- pitch s3@0: D5 -> C5
- chord s3@0: True -> False
- delete_note s3@0: - B4/32
- tie s4@0: None -> start
- tie s4@0: None -> start
- rest s5@0: - rest/32
- tie s6@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s9@0: None -> start
- tie s11@0: both -> start
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 289
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- tie s3@0: None -> start
- tie s3@0: None -> start
- tie s4@0: None -> start
- tie s4@0: None -> start
- rest s5@0: - rest/48
- tie s6@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/16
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
- pitch s3@0: C5 -> B4
- duration s3@0: 16 -> 32
- tie s3@0: None -> start
- pitch s3@0: E5 -> D5
- duration s3@0: 16 -> 32
- tie s3@0: None -> start
- delete_note s3@1: - C5/16
- delete_note s3@1: - E5/16 chord
- tie s4@0: None -> start
- tie s4@0: None -> start
- rest s5@0: - rest/32
- tie s6@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s9@0: stop -> start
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
- rest s1@0: - rest/48
- rest s2@0: - rest/48
- tie s3@0: None -> start
- pitch s3@0: F5 -> E5
- tie s3@0: None -> start
- tie s3@1/2: None -> stop
- pitch s3@1/2: F5 -> E5
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s4@1/2: None -> stop
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s5@1/2: None -> stop
- tie s5@1/2: None -> stop
- tie s6@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/48
- rest s8@0: - rest/48
- rest s9@0: - rest/16
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s10@1/8: None -> stop
- rest s10@3/8: + rest/4
- rest s10@7/8: + rest/4
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- tie s12@0: None -> start
- tie s12@1/16: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 292
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- pitch s3@0: E5 -> C5
- tie s3@0: None -> start
- pitch s3@0: G5 -> F5
- tie s3@0: None -> start
- pitch s3@1/2: F5 -> C5
- pitch s3@1/2: A5 -> F5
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
- tie s2@0: None -> start
- pitch s3@0: G5 -> E5
- duration s3@0: 4 -> 16
- tie s3@0: None -> start
- pitch s3@0: B5 -> G5
- accidental s3@0: -1 -> 0
- duration s3@0: 4 -> 16
- tie s3@0: None -> start
- accidental s3@1/2: 1 -> 0
- duration s3@1/2: 4 -> 16
- delete_note s3@1/2: - A5/4 chord
- delete_note s3@1: - G5/4
- delete_note s3@1: - Bb5/4 chord
- delete_note s3@1: - C6/4 chord
- chord s3@1: False -> True
- move s3@1: 1 -> 1/2
- duration s3@1/2: 4 -> 16
- delete_note s3@9/8: - Bb5/4
- delete_note s3@9/8: - C5/4
- delete_note s3@9/8: - D5/4
- delete_note s3@9/8: - E5/4 chord
- delete_note s3@9/8: - E5/4
- delete_note s3@9/8: - F5/4 chord
- delete_note s3@9/8: - G5/4 chord
- delete_note s3@9/8: - D6/4 chord
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s4@1/2: None -> stop
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s6@0: None -> start
- rest s7@0: - rest/32
- rest s8@0: - rest/32
- tie s9@0: both -> start
- tie s10@0: None -> start
- tie s10@1/16: None -> stop
- tie s10@1/8: None -> stop
- tie s11@0: None -> start
- tie s11@1/8: None -> stop
- chord s11@1/4: True -> False
- duration s11@1/4: 8 -> 4
- delete_note s11@1/4: - F4/8
- move s11@1/8: 1/8 -> 3/8
- duration s11@3/8: 8 -> 4
- move s11@3/8: 3/8 -> 1/2
- move s11@5/16: 5/16 -> 9/16
- move s11@3/8: 3/8 -> 5/8
- move s11@9/16: 9/16 -> 11/16
- insert_note s11@3/4: + A5/4
- insert_note s11@7/8: + F5/4
- tie s12@0: None -> start
- tie s12@1/4: None -> stop
- tie s13@0: None -> start
- tie s13@1/4: None -> stop
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 294
- tie s1@1/2: stop -> None
- tie s2@0: None -> start
- insert_note s3@0: + G5/4 tie=start
- insert_note s3@0: + Bb5/4 chord tie=start
- accidental s3@1/8: 0 -> 1
- duration s3@1/8: 16 -> 4
- tie s3@1/8: start -> None
- duration s3@1/8: 16 -> 4
- tie s3@1/8: start -> None
- insert_note s3@1/4: + G5/4
- pitch s3@3/8: F5 -> B5
- accidental s3@3/8: 0 -> -1
- chord s3@3/8: False -> True
- move s3@3/8: 3/8 -> 1/4
- tie s3@1/4: stop -> None
- chord s3@3/8: True -> False
- tie s3@3/8: stop -> None
- insert_note s3@3/8: + C6/4 chord tie=stop
- pitch s3@1/2: E5 -> B5
- accidental s3@1/2: 0 -> -1
- pitch s3@1/2: G5 -> D6
- insert_note s3@5/8: + E5/4 chord
- insert_note s3@3/4: + D5/4
- move s3@5/8: 5/8 -> 3/4
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s4@1/4: None -> stop
- tie s5@0: None -> start
- tie s5@0: None -> start
- tie s5@1/8: None -> stop
- tie s5@1/4: None -> stop
- tie s5@1/4: None -> stop
- tie s6@0: stop -> start
- tie s6@0: None -> start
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
- tie s6@0: None -> start
- tie s6@1/2: None -> stop
- accidental s7@0: 0 -> 1
- delete_note s7@0: - E5/16 chord
- accidental s7@1/2: 0 -> 1
- tie s8@0: None -> start
- tie s8@1/2: None -> stop
- tie s9@0: None -> start
- tie s10@0: None -> start
- pitch s10@1/16: D6 -> A6
- duration s10@1/16: 6 -> 2
- tie s10@1/16: None -> stop
- insert_note s10@1/8: + A6/2
- insert_note s10@3/16: + A6/2
- pitch s10@1/4: D6 -> A6
- duration s10@1/4: 4 -> 2
- insert_note s10@5/16: + A6/2
- pitch s10@9/16: D6 -> A6
- duration s10@9/16: 6 -> 2
- insert_note s10@5/8: + G6/2
- pitch s10@11/16: D6 -> G6
- duration s10@11/16: 4 -> 2
- pitch s10@3/4: A6 -> F6
- pitch s10@13/16: A6 -> F6
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- pitch s11@3/8: B5 -> F6
- accidental s11@3/8: -1 -> 0
- duration s11@3/8: 6 -> 2
- pitch s11@7/16: B5 -> F6
- accidental s11@7/16: -1 -> 0
- duration s11@7/16: 4 -> 2
- tie s12@0: None -> start
- tie s13@5/8: None -> stop
- tie s14@1/2: stop -> None
- time_signature : [4, 4] -> [3, 4]

## bar 296
- tie s1@1/2: stop -> None
- duration s3@0: 4 -> 16
- tie s3@0: None -> start
- duration s3@0: 4 -> 16
- tie s3@0: None -> start
- delete_note s3@1/2: - E5/4
- delete_note s3@1/2: - C5/4
- delete_note s3@1/2: - E5/4
- delete_note s3@1/2: - F5/4 chord
- delete_note s3@1/2: - G5/4 chord
- delete_note s3@1/2: - G5/4 chord
- tie s3@1/2: None -> stop
- tie s8@0: None -> start
- tie s8@1/2: None -> stop
- tie s9@0: None -> start
- tie s10@0: None -> start
- tie s10@1/16: None -> stop
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- tie s12@0: None -> start
- tie s14@1/2: stop -> None
- time_signature : [4, 4] -> [3, 4]

## bar 297
- tie s9@0: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 298
- chord s3@0: False -> True
- pitch s3@1/8: G5 -> E5
- chord s3@1/8: False -> True
- pitch s3@1/4: F5 -> C5
- chord s3@1/4: False -> True
- pitch s3@3/8: E5 -> G5
- chord s3@3/8: False -> True
- pitch s3@1/2: F5 -> A5
- chord s3@1/2: False -> True
- pitch s3@5/8: E5 -> G5
- chord s3@5/8: False -> True
- pitch s3@3/4: D5 -> C5
- pitch s3@3/4: D5 -> F5
- chord s3@3/4: False -> True
- pitch s3@7/8: C5 -> E5
- accidental s3@7/8: 1 -> 0
- pitch s3@7/8: C5 -> G5
- accidental s3@7/8: 1 -> 0
- chord s3@7/8: False -> True
- time_signature : [4, 4] -> [3, 4]

## bar 299
- pitch s3@0: D5 -> F5
- pitch s3@0: D5 -> A5
- pitch s3@1/8: C5 -> G5
- pitch s3@1/8: C6 -> G5
- pitch s3@1/4: B4 -> F5
- accidental s3@1/4: -1 -> 0
- pitch s3@1/4: B5 -> F5
- accidental s3@1/4: -1 -> 0
- pitch s3@3/8: A4 -> E5
- pitch s3@3/8: A5 -> E5
- pitch s3@1/2: B4 -> F5
- accidental s3@1/2: -1 -> 0
- pitch s3@1/2: B5 -> F5
- accidental s3@1/2: -1 -> 0
- pitch s3@5/8: G4 -> E5
- pitch s3@5/8: G5 -> E5
- pitch s3@3/4: C5 -> D5
- pitch s3@3/4: C6 -> D5
- accidental s3@7/8: 0 -> 1
- pitch s3@7/8: C6 -> C5
- accidental s3@7/8: 0 -> 1
- rest s5@1/8: + rest/4
- move s5@1/4: 1/4 -> 1/8
- time_signature : [4, 4] -> [3, 4]

## bar 300
- insert_note s3@0: + D5/4
- pitch s3@1/8: F5 -> D5
- move s3@1/8: 1/8 -> 0
- duration s3@0: 16 -> 4
- tie s3@0: start -> None
- insert_note s3@1/8: + C5/4
- insert_note s3@1/8: + C6/4 tie=stop
- insert_note s3@1/4: + Bb4/4
- insert_note s3@1/4: + Bb5/4
- insert_note s3@3/8: + A4/4
- chord s3@-1/4: True -> False
- move s3@-1/4: -1/4 -> 3/8
- duration s3@3/8: 16 -> 4
- tie s3@3/8: start -> None
- pitch s3@1/8: F5 -> B4
- accidental s3@1/8: 0 -> -1
- move s3@1/8: 1/8 -> 1/2
- tie s3@1/2: stop -> None
- pitch s3@1/8: A5 -> B5
- accidental s3@1/8: 0 -> -1
- chord s3@1/8: True -> False
- move s3@1/8: 1/8 -> 1/2
- tie s3@1/2: stop -> None
- pitch s3@1/4: E5 -> G4
- move s3@1/4: 1/4 -> 5/8
- chord s3@1/4: True -> False
- move s3@1/4: 1/4 -> 5/8
- move s3@3/8: 3/8 -> 3/4
- pitch s3@3/8: F5 -> C6
- chord s3@3/8: True -> False
- move s3@3/8: 3/8 -> 3/4
- pitch s3@1/2: E5 -> C5
- move s3@1/2: 1/2 -> 7/8
- pitch s3@1/2: G5 -> C6
- chord s3@1/2: True -> False
- move s3@1/2: 1/2 -> 7/8
- tie s5@1/4: None -> stop
- tie s13@1/4: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 301
- tie s1@1/2: stop -> None
- tie s3@1/2: stop -> None
- tie s6@0: None -> start
- accidental s7@0: 0 -> 1
- delete_note s7@0: - E5/16 chord
- accidental s7@1/2: 0 -> 1
- tie s9@0: None -> start
- tie s9@1/2: None -> stop
- duration s9@5/8: 8 -> 4
- rest s9@3/4: + rest/8
- tie s10@0: None -> start
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- tie s12@0: None -> start
- tie s12@1/16: None -> stop
- tie s14@1/2: stop -> None
- time_signature : [4, 4] -> [3, 4]

## bar 302
- tie s1@1/2: stop -> None
- duration s3@0: 4 -> 16
- tie s3@0: None -> start
- duration s3@0: 4 -> 16
- tie s3@0: None -> start
- delete_note s3@1/2: - E5/4
- delete_note s3@1/2: - C5/4
- delete_note s3@1/2: - E5/4
- delete_note s3@1/2: - F5/4 chord
- delete_note s3@1/2: - G5/4 chord
- delete_note s3@1/2: - G5/4 chord
- tie s3@1/2: None -> stop
- tie s6@0: None -> start
- tie s6@1/2: None -> stop
- accidental s7@0: 0 -> 1
- delete_note s7@0: - E5/16 chord
- accidental s7@1/2: 0 -> 1
- tie s8@0: None -> start
- tie s8@1/2: None -> stop
- tie s9@0: None -> start
- tie s9@1/2: None -> stop
- tie s10@0: None -> start
- tie s10@1/16: None -> stop
- tie s11@0: None -> start
- tie s11@1/16: None -> stop
- tie s12@0: None -> start
- tie s14@1/2: stop -> None
- time_signature : [4, 4] -> [3, 4]

## bar 303
- chord s12@1/2: True -> False
- delete_note s12@1/2: - D4/16
- delete_note s12@1/2: - E4/16 chord
- time_signature : [4, 4] -> [3, 4]

## bar 304
- chord s3@0: False -> True
- pitch s3@1/8: G5 -> E5
- chord s3@1/8: False -> True
- pitch s3@1/4: F5 -> C5
- chord s3@1/4: False -> True
- pitch s3@3/8: E5 -> G5
- chord s3@3/8: False -> True
- pitch s3@1/2: F5 -> A5
- chord s3@1/2: False -> True
- pitch s3@5/8: E5 -> G5
- chord s3@5/8: False -> True
- pitch s3@3/4: D5 -> C5
- pitch s3@3/4: D5 -> F5
- chord s3@3/4: False -> True
- pitch s3@7/8: C5 -> E5
- accidental s3@7/8: 1 -> 0
- pitch s3@7/8: C5 -> G5
- accidental s3@7/8: 1 -> 0
- chord s3@7/8: False -> True
- chord s12@1/2: True -> False
- delete_note s12@1/2: - D4/16
- delete_note s12@1/2: - E4/16 chord
- time_signature : [4, 4] -> [3, 4]

## bar 305
- pitch s3@0: D5 -> F5
- pitch s3@0: D5 -> A5
- pitch s3@1/8: C5 -> G5
- pitch s3@1/8: C6 -> G5
- pitch s3@1/4: B4 -> F5
- accidental s3@1/4: -1 -> 0
- pitch s3@1/4: B5 -> F5
- accidental s3@1/4: -1 -> 0
- pitch s3@3/8: A4 -> E5
- pitch s3@3/8: A5 -> E5
- pitch s3@1/2: B4 -> F5
- accidental s3@1/2: -1 -> 0
- pitch s3@1/2: B5 -> F5
- accidental s3@1/2: -1 -> 0
- pitch s3@5/8: G4 -> E5
- pitch s3@5/8: G5 -> E5
- pitch s3@3/4: C5 -> D5
- pitch s3@3/4: C6 -> D5
- accidental s3@7/8: 0 -> 1
- pitch s3@7/8: C6 -> C5
- accidental s3@7/8: 0 -> 1
- pitch s10@3/8: D6 -> E6
- duration s10@3/8: 4 -> 2
- pitch s10@7/16: D6 -> E6
- duration s10@7/16: 4 -> 2
- duration s11@0: 8 -> 4
- time_signature : [4, 4] -> [3, 4]

## bar 306
- pitch s3@0: F4 -> D5
- duration s3@0: 8 -> 4
- pitch s3@0: F5 -> D5
- duration s3@0: 8 -> 4
- insert_note s3@1/8: + C5/4
- insert_note s3@1/8: + C6/4
- insert_note s3@1/4: + Bb4/4
- insert_note s3@1/4: + Bb5/4
- insert_note s3@3/8: + A4/4
- insert_note s3@3/8: + A5/4
- insert_note s3@1/2: + Bb4/4
- insert_note s3@1/2: + Bb5/4
- insert_note s3@5/8: + G4/4
- insert_note s3@5/8: + G5/4
- insert_note s3@3/4: + C5/4
- insert_note s3@3/4: + C6/4
- insert_note s3@7/8: + C5/4
- insert_note s3@7/8: + C6/4
- rest s3@1: - rest/8
- rest s3@1: - rest/16
- clef s13@0: tenor -> bass
- time_signature : [4, 4] -> [3, 4]

## bar 307
- insert_note s3@0: + F4/8
- insert_note s3@0: + F5/8
- duration s3@1/4: 32 -> 8
- rest s3@1/2: + rest/16
- delete_note s5@3/4: - C3/16
- delete_note s5@3/4: - E3/16 chord
- duration s7@0: 8 -> 12
- tie s12@3/4: None -> stop
- clef s13@0: bass -> tenor
- time_signature : [4, 4] -> [3, 4]

## bar 308
- rest s1@0: - rest/32
- rest s2@0: - rest/32
- rest s3@0: - rest/34
- rest s4@0: - rest/32
- pitch s5@0: C4 -> G4
- clef s5@0: bass -> tenor
- pitch s5@0: C4 -> G4
- pitch s5@1/4: G3 -> D4
- pitch s5@1/4: G3 -> D4
- pitch s5@1/2: F3 -> C4
- pitch s5@1/2: F3 -> C4
- pitch s5@3/4: A3 -> E4
- pitch s5@3/4: A3 -> E4
- duration s6@0: 8 -> 12
- duration s6@3/8: 16 -> 4
- rest s6@1/2: + rest/16
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- rest s10@0: - rest/32
- rest s11@0: - rest/32
- rest s14@0: - rest/32
- time_signature : [4, 4] -> [3, 4]

## bar 309
- rest s1@0: - rest/34
- rest s2@0: - rest/34
- rest s3@0: - rest/34
- rest s4@0: - rest/34
- pitch s5@0: B3 -> F4
- pitch s5@1/4: A3 -> E4
- pitch s5@1/2: G3 -> D4
- pitch s5@3/4: B3 -> F4
- duration s7@0: 8 -> 12
- rest s8@0: - rest/34
- rest s9@0: - rest/34
- duration s10@5/8: 2 -> 4/3
- duration s10@2/3: 2 -> 4/3
- duration s10@17/24: 2 -> 4/3
- rest s11@0: - rest/34
- rest s14@0: - rest/34
- time_signature : [4, 4] -> [3, 4]

## bar 310
- rest s1@0: - rest/34
- rest s2@0: - rest/34
- rest s3@0: - rest/34
- rest s4@0: - rest/34
- duration s6@0: 8 -> 12
- duration s7@3/8: 16 -> 4
- rest s7@1/2: + rest/16
- rest s8@0: - rest/34
- rest s9@0: - rest/34
- duration s10@5/8: 2 -> 4/3
- duration s10@2/3: 2 -> 4/3
- duration s10@17/24: 2 -> 4/3
- rest s11@0: - rest/34
- rest s14@0: - rest/34
- time_signature : [4, 4] -> [3, 4]

## bar 311
- rest s1@0: - rest/34
- rest s3@0: - rest/34
- rest s4@0: - rest/34
- duration s7@0: 8 -> 12
- rest s8@0: - rest/34
- rest s9@0: - rest/34
- duration s10@5/8: 2 -> 4/3
- duration s10@2/3: 2 -> 4/3
- duration s10@17/24: 2 -> 4/3
- rest s14@0: - rest/34
- time_signature : [4, 4] -> [3, 4]

## bar 312
- rest s1@0: - rest/34
- duration s2@5/8: 2 -> 4/3
- duration s2@2/3: 2 -> 4/3
- duration s2@17/24: 2 -> 4/3
- rest s3@0: - rest/4
- delete_note s3@0: - A5/2
- delete_note s3@0: - Bb5/2
- delete_note s3@0: - C6/4
- rest s3@0: - rest/4
- rest s3@0: - rest/4
- delete_note s3@0: - A5/4/3
- delete_note s3@0: - Bb5/4/3
- delete_note s3@0: - C6/4/3
- delete_note s3@0: - D6/4
- rest s3@0: - rest/4
- rest s4@0: - rest/34
- duration s6@0: 8 -> 12
- rest s8@0: - rest/34
- rest s9@0: - rest/34
- duration s10@5/8: 2 -> 4/3
- duration s10@2/3: 2 -> 4/3
- duration s10@17/24: 2 -> 4/3
- rest s14@0: - rest/34
- time_signature : [4, 4] -> [3, 4]

## bar 313
- delete_note s3@1/8: - G5/2
- duration s3@3/16: 4 -> 2
- pitch s3@3/8: G5 -> C6
- move s3@3/8: 3/8 -> 1/4
- duration s3@1/4: 2 -> 4
- move s3@1/4: 1/4 -> 3/8
- rest s3@1/2: + rest/4
- duration s3@5/8: 2 -> 4/3
- duration s3@2/3: 2 -> 4/3
- duration s3@17/24: 4 -> 4/3
- pitch s3@3/4: C6 -> D6
- rest s3@7/8: + rest/4
- move s6@3/8: 3/8 -> 1/2
- move s6@3/8: 3/8 -> 1/2
- move s6@1/2: 1/2 -> 5/8
- duration s7@0: 8 -> 12
- rest s8@0: - rest/32
- rest s9@0: - rest/32
- clef s13@0: tenor -> bass
- time_signature : [4, 4] -> [3, 4]

## bar 314
- duration s1@5/8: 2 -> 4/3
- duration s1@2/3: 2 -> 4/3
- duration s1@17/24: 2 -> 4/3
- rest s3@0: + rest/4
- pitch s3@1/8: F5 -> G5
- duration s3@1/8: 8 -> 2
- insert_note s3@3/16: + A5/2
- pitch s3@1/4: E5 -> B5
- duration s3@1/4: 8 -> 4
- rest s3@3/8: + rest/4
- rest s3@1/2: + rest/4
- pitch s3@5/8: D5 -> G5
- duration s3@5/8: 8 -> 4/3
- insert_note s3@2/3: + A5/4/3
- insert_note s3@17/24: + Bb5/4/3
- pitch s3@3/4: F5 -> C6
- accidental s3@3/4: 1 -> 0
- duration s3@3/4: 8 -> 4
- insert_note s3@7/8: + C6/4
- move s5@1/4: 1/4 -> 0
- move s5@0: 0 -> 1/8
- move s5@1/4: 1/4 -> 3/8
- rest s5@1/2: + rest/4
- duration s6@0: 8 -> 12
- duration s6@5/8: 8 -> 4
- rest s6@3/4: + rest/8
- move s7@3/8: 3/8 -> 1/2
- move s7@3/8: 3/8 -> 1/2
- move s7@1/2: 1/2 -> 5/8
- rest s8@0: - rest/34
- rest s9@0: - rest/34
- tie s12@1/4: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 315
- pitch s3@0: G5 -> F5
- pitch s3@1/4: D5 -> E5
- pitch s3@1/2: C5 -> D5
- pitch s3@3/4: E5 -> F5
- accidental s3@3/4: 0 -> 1
- move s6@1/4: 1/4 -> 1/2
- move s6@1/4: 1/4 -> 1/2
- move s6@1/2: 1/2 -> 3/4
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- duration s10@1/3: 4 -> 8/3
- duration s10@5/12: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- duration s10@7/12: 4 -> 8/3
- duration s10@2/3: 4 -> 8/3
- insert_note s10@3/4: + F#6/8/3
- insert_note s10@5/6: + F#6/8/3
- insert_note s10@11/12: + F#6/8/3
- time_signature : [4, 4] -> [3, 4]

## bar 316
- pitch s3@0: F5 -> G5
- duration s3@0: 16 -> 8
- insert_note s3@1/4: + Db5/8
- pitch s3@1/2: G5 -> C5
- duration s3@1/2: 16 -> 8
- insert_note s3@3/4: + E5/8
- tie s5@1/4: None -> stop
- move s6@1/4: 1/4 -> 1/2
- move s6@1/4: 1/4 -> 1/2
- move s6@1/2: 1/2 -> 3/4
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- duration s10@1/3: 4 -> 8/3
- duration s10@5/12: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- duration s10@7/12: 4 -> 8/3
- duration s10@2/3: 4 -> 8/3
- insert_note s10@3/4: + E6/8/3
- insert_note s10@5/6: + E6/8/3
- insert_note s10@11/12: + E6/8/3
- duration s11@0: 4 -> 8/3
- duration s11@1/12: 4 -> 8/3
- duration s11@1/6: 4 -> 8/3
- duration s11@1/4: 4 -> 8/3
- duration s11@1/3: 4 -> 8/3
- duration s11@5/12: 4 -> 8/3
- duration s11@1/2: 4 -> 8/3
- duration s11@7/12: 4 -> 8/3
- duration s11@2/3: 4 -> 8/3
- insert_note s11@3/4: + E5/8/3
- insert_note s11@5/6: + E5/8/3
- insert_note s11@11/12: + E5/8/3
- tie s12@1/2: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 317
- pitch s3@0: A5 -> F5
- pitch s3@1/2: B5 -> G5
- accidental s3@1/2: -1 -> 0
- insert_note s4@1/2: + A4/16
- move s4@1: 1 -> 1/2
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- duration s10@1/3: 4 -> 8/3
- duration s10@5/12: 4 -> 8/3
- insert_note s10@1/2: + G6/8/3
- insert_note s10@7/12: + G6/8/3
- insert_note s10@2/3: + G6/8/3
- duration s10@3/4: 4 -> 8/3
- duration s10@5/6: 4 -> 8/3
- duration s10@11/12: 4 -> 8/3
- duration s11@0: 4 -> 8/3
- duration s11@1/12: 4 -> 8/3
- duration s11@1/6: 4 -> 8/3
- duration s11@1/4: 4 -> 8/3
- duration s11@1/3: 4 -> 8/3
- duration s11@5/12: 4 -> 8/3
- insert_note s11@1/2: + G5/8/3
- insert_note s11@7/12: + G5/8/3
- insert_note s11@2/3: + G5/8/3
- duration s11@3/4: 4 -> 8/3
- duration s11@5/6: 4 -> 8/3
- duration s11@11/12: 4 -> 8/3
- time_signature : [4, 4] -> [3, 4]

## bar 318
- pitch s3@0: B4 -> A5
- duration s3@0: 8 -> 16
- accidental s3@0: 0 -> -1
- chord s3@0: True -> False
- move s3@0: 0 -> 1/2
- duration s3@1/2: 8 -> 16
- delete_note s3@5/4: - C5/24
- delete_note s3@5/4: - C6/24 chord tie=start
- insert_note s4@1/2: + C5/16
- move s4@1: 1 -> 1/2
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- duration s10@1/3: 4 -> 8/3
- duration s10@5/12: 4 -> 8/3
- insert_note s10@1/2: + Bb6/8/3
- insert_note s10@7/12: + Bb6/8/3
- insert_note s10@2/3: + Bb6/8/3
- duration s10@3/4: 4 -> 8/3
- duration s10@5/6: 4 -> 8/3
- duration s10@11/12: 4 -> 8/3
- duration s11@0: 4 -> 8/3
- duration s11@1/12: 4 -> 8/3
- duration s11@1/6: 4 -> 8/3
- duration s11@1/4: 4 -> 8/3
- duration s11@1/3: 4 -> 8/3
- duration s11@5/12: 4 -> 8/3
- insert_note s11@1/2: + Bb5/8/3
- insert_note s11@7/12: + Bb5/8/3
- insert_note s11@2/3: + Bb5/8/3
- duration s11@3/4: 4 -> 8/3
- duration s11@5/6: 4 -> 8/3
- duration s11@11/12: 4 -> 8/3
- time_signature : [4, 4] -> [3, 4]

## bar 319
- tie s1@0: None -> start
- tie s2@0: None -> start
- insert_note s3@0: + B4/8 tie=start
- insert_note s3@0: + B5/8 chord tie=start
- duration s3@1/4: 32 -> 24
- tie s3@1/4: None -> start
- duration s3@1/4: 32 -> 24
- tie s3@1/4: stop -> start
- tie s4@1/4: None -> start
- duration s4@1/4: 16 -> 24
- tie s5@0: None -> start
- tie s5@0: None -> start
- duration s5@1/4: 16 -> 24
- tie s5@1/4: None -> start
- duration s5@1/4: 16 -> 24
- tie s6@0: None -> start
- tie s6@0: None -> start
- tie s8@0: None -> start
- tie s8@0: None -> start
- tie s8@1/8: None -> stop
- tie s8@1/8: None -> stop
- tie s8@1/4: None -> start
- tie s8@1/4: None -> start
- tie s8@3/8: None -> stop
- tie s8@3/8: None -> stop
- duration s10@0: 4 -> 8/3
- tie s10@0: None -> start
- duration s10@1/12: 4 -> 8/3
- tie s10@1/12: None -> stop
- duration s10@1/6: 4 -> 8/3
- insert_note s10@1/4: + C7/8/3 tie=start
- duration s10@1/3: 4 -> 8/3
- tie s10@1/3: None -> stop
- insert_note s10@5/12: + C7/8/3
- duration s10@1/2: 4 -> 8/3
- insert_note s10@7/12: + C7/8/3
- duration s10@2/3: 4 -> 8/3
- duration s10@3/4: 4 -> 8/3
- duration s10@5/6: 4 -> 8/3
- duration s10@11/12: 4 -> 8/3
- duration s11@0: 4 -> 8/3
- tie s11@0: None -> start
- duration s11@1/12: 4 -> 8/3
- tie s11@1/12: None -> stop
- duration s11@1/6: 4 -> 8/3
- insert_note s11@1/4: + C6/8/3 tie=start
- duration s11@1/3: 4 -> 8/3
- tie s11@1/3: None -> stop
- insert_note s11@5/12: + C6/8/3
- duration s11@1/2: 4 -> 8/3
- insert_note s11@7/12: + C6/8/3
- duration s11@2/3: 4 -> 8/3
- duration s11@3/4: 4 -> 8/3
- duration s11@5/6: 4 -> 8/3
- duration s11@11/12: 4 -> 8/3
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 320
- tie s1@0: stop -> None
- tie s2@0: stop -> None
- pitch s3@0: G5 -> C5
- duration s3@0: 8 -> 32
- tie s3@0: None -> stop
- pitch s3@0: B5 -> C6
- accidental s3@0: -1 -> 0
- duration s3@0: 8 -> 32
- delete_note s3@1: - G5/8
- delete_note s3@1: - G5/8
- delete_note s3@1: - G5/8
- delete_note s3@1: - Bb5/8 chord
- delete_note s3@1: - Bb5/8 chord
- delete_note s3@1: - Bb5/8 chord
- chord s4@0: True -> False
- tie s4@0: None -> stop
- rest s4@0: - rest/36
- tie s5@0: None -> stop
- tie s6@0: stop -> None
- tie s6@0: stop -> None
- duration s9@0: 32 -> 30
- duration s10@0: 4 -> 8/3
- insert_note s10@1/12: + C7/8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- insert_note s10@1/3: + C7/8/3
- duration s10@5/12: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- insert_note s10@7/12: + C7/8/3
- duration s10@2/3: 4 -> 8/3
- duration s10@3/4: 4 -> 8/3
- duration s10@5/6: 4 -> 8/3
- duration s10@11/12: 4 -> 8/3
- duration s11@0: 4 -> 8/3
- insert_note s11@1/12: + C6/8/3
- duration s11@1/6: 4 -> 8/3
- duration s11@1/4: 4 -> 8/3
- insert_note s11@1/3: + C6/8/3
- duration s11@5/12: 4 -> 8/3
- duration s11@1/2: 4 -> 8/3
- insert_note s11@7/12: + C6/8/3
- duration s11@2/3: 4 -> 8/3
- duration s11@3/4: 4 -> 8/3
- duration s11@5/6: 4 -> 8/3
- duration s11@11/12: 4 -> 8/3
- tie s12@0: stop -> None
- tie s14@0: stop -> None
- time_signature : [4, 4] -> [3, 4]

## bar 321
- insert_note s5@0: + G3/8
- chord s5@1/4: False -> True
- move s5@1/4: 1/4 -> 0
- duration s5@0: 16 -> 8
- insert_note s5@1/4: + G3/8
- insert_note s5@1/4: + Bb3/8 chord
- move s5@1: 1 -> 1/2
- move s5@1: 1 -> 1/2
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- duration s10@1/3: 4 -> 8/3
- duration s10@5/12: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- duration s10@7/12: 4 -> 8/3
- duration s10@2/3: 4 -> 8/3
- insert_note s10@3/4: + C6/8/3
- insert_note s10@5/6: + C6/8/3
- insert_note s10@11/12: + C6/8/3
- duration s11@0: 4 -> 8/3
- duration s11@1/12: 4 -> 8/3
- duration s11@1/6: 4 -> 8/3
- duration s11@1/4: 4 -> 8/3
- duration s11@1/3: 4 -> 8/3
- duration s11@5/12: 4 -> 8/3
- duration s11@1/2: 4 -> 8/3
- duration s11@7/12: 4 -> 8/3
- duration s11@2/3: 4 -> 8/3
- insert_note s11@3/4: + C5/8/3
- insert_note s11@5/6: + C5/8/3
- insert_note s11@11/12: + C5/8/3
- duration s12@0: 4 -> 8/3
- duration s12@0: 4 -> 8/3
- duration s12@1/12: 4 -> 8/3
- insert_note s12@1/12: + E4/8/3 chord
- insert_note s12@1/6: + G3/8/3
- move s12@1/12: 1/12 -> 1/6
- duration s12@1/6: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- insert_note s12@1/3: + G3/8/3
- insert_note s12@1/3: + E4/8/3 chord
- duration s12@5/12: 4 -> 8/3
- duration s12@5/12: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- insert_note s12@7/12: + G3/8/3
- insert_note s12@7/12: + E4/8/3 chord
- duration s12@2/3: 4 -> 8/3
- duration s12@2/3: 4 -> 8/3
- duration s12@3/4: 4 -> 8/3
- duration s12@3/4: 4 -> 8/3
- duration s12@5/6: 4 -> 8/3
- duration s12@5/6: 4 -> 8/3
- duration s12@11/12: 4 -> 8/3
- duration s12@11/12: 4 -> 8/3
- time_signature : [4, 4] -> [3, 4]

## bar 322
- pitch s3@0: F5 -> G5
- duration s3@0: 12 -> 8
- pitch s3@0: F5 -> B5
- accidental s3@0: 0 -> -1
- chord s3@0: False -> True
- pitch s3@1/4: F5 -> G5
- duration s3@1/4: 4 -> 8
- pitch s3@1/4: F5 -> B5
- accidental s3@1/4: 0 -> -1
- chord s3@1/4: False -> True
- duration s3@1/4: 4 -> 8
- move s3@1/4: 1/4 -> 1/2
- duration s3@1/2: 12 -> 8
- pitch s3@1/2: G5 -> B5
- accidental s3@1/2: 0 -> -1
- chord s3@1/2: False -> True
- duration s3@1/2: 12 -> 8
- duration s3@3/4: 4 -> 8
- pitch s3@7/8: G5 -> B5
- accidental s3@7/8: 0 -> -1
- chord s3@7/8: False -> True
- move s3@7/8: 7/8 -> 3/4
- duration s3@3/4: 4 -> 8
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- duration s10@1/3: 4 -> 8/3
- duration s10@5/12: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- duration s10@7/12: 4 -> 8/3
- duration s10@2/3: 4 -> 8/3
- insert_note s10@3/4: + C5/8/3
- insert_note s10@5/6: + C5/8/3
- insert_note s10@11/12: + C5/8/3
- duration s11@0: 4 -> 8/3
- duration s11@1/12: 4 -> 8/3
- duration s11@1/6: 4 -> 8/3
- duration s11@1/4: 4 -> 8/3
- duration s11@1/3: 4 -> 8/3
- duration s11@5/12: 4 -> 8/3
- duration s11@1/2: 4 -> 8/3
- duration s11@7/12: 4 -> 8/3
- duration s11@2/3: 4 -> 8/3
- insert_note s11@3/4: + C4/8/3
- insert_note s11@5/6: + C4/8/3
- insert_note s11@11/12: + C4/8/3
- duration s12@0: 4 -> 8/3
- duration s12@0: 4 -> 8/3
- duration s12@1/12: 4 -> 8/3
- insert_note s12@1/12: + E4/8/3 chord
- insert_note s12@1/6: + G3/8/3
- move s12@1/12: 1/12 -> 1/6
- duration s12@1/6: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- insert_note s12@1/3: + G3/8/3
- insert_note s12@1/3: + E4/8/3 chord
- duration s12@5/12: 4 -> 8/3
- duration s12@5/12: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- insert_note s12@7/12: + G3/8/3
- insert_note s12@7/12: + E4/8/3 chord
- duration s12@2/3: 4 -> 8/3
- duration s12@2/3: 4 -> 8/3
- duration s12@3/4: 4 -> 8/3
- duration s12@3/4: 4 -> 8/3
- duration s12@5/6: 4 -> 8/3
- duration s12@5/6: 4 -> 8/3
- duration s12@11/12: 4 -> 8/3
- duration s12@11/12: 4 -> 8/3
- time_signature : [4, 4] -> [3, 4]

## bar 323
- pitch s3@0: A5 -> F5
- pitch s3@0: A5 -> F5
- duration s3@0: 8 -> 12
- pitch s3@3/8: A5 -> F5
- pitch s3@1/4: A5 -> F5
- move s3@1/4: 1/4 -> 3/8
- pitch s3@3/8: B5 -> G5
- accidental s3@3/8: -1 -> 0
- move s3@3/8: 3/8 -> 1/2
- pitch s3@1/2: B5 -> G5
- accidental s3@1/2: -1 -> 0
- pitch s3@7/8: B5 -> G5
- accidental s3@7/8: -1 -> 0
- pitch s3@7/8: B5 -> G5
- accidental s3@7/8: -1 -> 0
- duration s4@0: 8 -> 12
- move s4@1/4: 1/4 -> 3/8
- move s4@3/8: 3/8 -> 1/2
- duration s5@0: 8 -> 12
- move s5@1/4: 1/4 -> 3/8
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- duration s10@1/3: 4 -> 8/3
- duration s10@5/12: 4 -> 8/3
- insert_note s10@1/2: + G6/8/3
- insert_note s10@7/12: + G6/8/3
- insert_note s10@2/3: + G6/8/3
- duration s10@3/4: 4 -> 8/3
- duration s10@5/6: 4 -> 8/3
- duration s10@11/12: 4 -> 8/3
- duration s11@0: 4 -> 8/3
- duration s11@1/12: 4 -> 8/3
- duration s11@1/6: 4 -> 8/3
- duration s11@1/4: 4 -> 8/3
- duration s11@1/3: 4 -> 8/3
- duration s11@5/12: 4 -> 8/3
- insert_note s11@1/2: + G4/8/3
- insert_note s11@7/12: + G5/8/3
- insert_note s11@2/3: + G5/8/3
- pitch s11@3/4: G4 -> G5
- duration s11@3/4: 4 -> 8/3
- duration s11@5/6: 4 -> 8/3
- duration s11@11/12: 4 -> 8/3
- time_signature : [4, 4] -> [3, 4]

## bar 324
- pitch s3@0: B4 -> A5
- duration s3@0: 8 -> 12
- pitch s3@0: B5 -> A5
- chord s3@0: True -> False
- duration s3@0: 8 -> 12
- pitch s3@1/2: C5 -> A5
- move s3@1/2: 1/2 -> 3/8
- duration s3@3/8: 24 -> 4
- pitch s3@-1/8: C6 -> A5
- chord s3@-1/8: True -> False
- move s3@-1/8: -1/8 -> 3/8
- duration s3@3/8: 24 -> 4
- insert_note s3@1/2: + Bb5/12
- insert_note s3@1/2: + Bb5/12
- insert_note s3@7/8: + Bb5/4
- insert_note s3@7/8: + Bb5/4
- duration s4@0: 8 -> 12
- move s4@1/4: 1/4 -> 3/8
- move s4@3/8: 3/8 -> 1/2
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- duration s10@1/3: 4 -> 8/3
- duration s10@5/12: 4 -> 8/3
- insert_note s10@1/2: + Bb6/8/3
- insert_note s10@7/12: + Bb6/8/3
- insert_note s10@2/3: + Bb6/8/3
- duration s10@3/4: 4 -> 8/3
- duration s10@5/6: 4 -> 8/3
- duration s10@11/12: 4 -> 8/3
- duration s11@0: 4 -> 8/3
- duration s11@1/12: 4 -> 8/3
- duration s11@1/6: 4 -> 8/3
- duration s11@1/4: 4 -> 8/3
- duration s11@1/3: 4 -> 8/3
- duration s11@5/12: 4 -> 8/3
- insert_note s11@1/2: + Bb4/8/3
- insert_note s11@7/12: + Bb5/8/3
- insert_note s11@2/3: + Bb5/8/3
- pitch s11@3/4: B4 -> B5
- duration s11@3/4: 4 -> 8/3
- duration s11@5/6: 4 -> 8/3
- duration s11@11/12: 4 -> 8/3
- time_signature : [4, 4] -> [3, 4]

## bar 325
- tie s1@1/4: None -> start
- tie s2@1/4: None -> start
- insert_note s3@0: + B4/8 tie=stop
- insert_note s3@0: + B5/8 chord
- duration s3@1/4: 32 -> 24
- tie s3@1/4: None -> start
- duration s3@1/4: 32 -> 24
- tie s3@1/4: None -> start
- tie s4@1/4: None -> start
- duration s4@1/4: 16 -> 24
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
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- insert_note s10@1/4: + C7/8/3 tie=start
- duration s10@1/3: 4 -> 8/3
- tie s10@1/3: None -> stop
- insert_note s10@5/12: + C7/8/3
- duration s10@1/2: 4 -> 8/3
- duration s10@7/12: 2 -> 8/3
- duration s10@2/3: 2 -> 8/3
- duration s10@3/4: 4 -> 8/3
- insert_note s10@5/6: + C7/8/3
- duration s10@11/12: 4 -> 8/3
- duration s11@0: 4 -> 8/3
- duration s11@1/12: 4 -> 8/3
- duration s11@1/6: 4 -> 8/3
- insert_note s11@1/4: + C6/8/3 tie=start
- duration s11@1/3: 4 -> 8/3
- tie s11@1/3: None -> stop
- insert_note s11@5/12: + C6/8/3
- duration s11@1/2: 4 -> 8/3
- insert_note s11@7/12: + C6/8/3
- duration s11@2/3: 4 -> 8/3
- duration s11@3/4: 4 -> 8/3
- duration s11@5/6: 4 -> 8/3
- duration s11@11/12: 4 -> 8/3
- tie s12@1/4: None -> start
- tie s13@0: None -> stop
- tie s13@1/4: None -> start
- tie s14@1/4: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 326
- tie s2@0: None -> start
- pitch s3@0: G5 -> C5
- duration s3@0: 8 -> 32
- tie s3@0: None -> start
- pitch s3@0: B5 -> C6
- accidental s3@0: -1 -> 0
- duration s3@0: 8 -> 32
- tie s3@0: None -> start
- delete_note s3@1: - G5/8
- delete_note s3@1: - G5/8
- delete_note s3@1: - G5/8
- delete_note s3@1: - Bb5/8 chord
- delete_note s3@1: - Bb5/8 chord
- delete_note s3@1: - Bb5/8 chord
- tie s4@0: None -> stop
- chord s4@0: True -> False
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
- tie s8@1/4: start -> None
- tie s8@3/8: stop -> None
- duration s9@0: 32 -> 30
- tie s9@0: None -> start
- delete_note s9@0: - D2/4
- delete_note s9@0: - D2/4
- delete_note s9@0: - D2/4
- delete_note s9@0: - D2/4
- delete_note s9@0: - D2/4
- delete_note s9@0: - D2/4
- delete_note s9@0: - D2/4
- delete_note s9@0: - D2/4
- delete_note s9@0: - D2/4
- insert_note s10@0: + C7/8/3 tie=start
- insert_note s10@1/12: + C7/8/3 tie=stop
- insert_note s10@1/6: + C7/8/3
- insert_note s10@1/4: + C7/8/3
- insert_note s10@1/3: + C7/8/3
- insert_note s10@5/12: + C7/8/3
- insert_note s10@1/2: + C7/8/3
- insert_note s10@7/12: + C7/8/3
- insert_note s10@2/3: + C7/8/3
- insert_note s10@3/4: + C7/8/3
- insert_note s10@5/6: + C7/8/3
- insert_note s10@11/12: + C7/8/3
- duration s11@0: 4 -> 8/3
- tie s11@0: None -> start
- insert_note s11@1/12: + C6/8/3 tie=stop
- duration s11@1/6: 4 -> 8/3
- duration s11@1/4: 4 -> 8/3
- insert_note s11@1/3: + C6/8/3
- duration s11@5/12: 4 -> 8/3
- duration s11@1/2: 4 -> 8/3
- insert_note s11@7/12: + C6/8/3
- duration s11@2/3: 4 -> 8/3
- duration s11@3/4: 4 -> 8/3
- duration s11@5/6: 4 -> 8/3
- duration s11@11/12: 4 -> 8/3
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 327
- tie s1@0: stop -> None
- insert_note s5@0: + G3/8
- chord s5@1/4: False -> True
- move s5@1/4: 1/4 -> 0
- duration s5@0: 16 -> 8
- insert_note s5@1/4: + G3/8
- insert_note s5@1/4: + Bb3/8 chord
- move s5@1: 1 -> 1/2
- move s5@1: 1 -> 1/2
- tie s6@0: None -> stop
- tie s9@0: None -> stop
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- duration s10@1/3: 4 -> 8/3
- duration s10@5/12: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- duration s10@7/12: 4 -> 8/3
- duration s10@2/3: 4 -> 8/3
- insert_note s10@3/4: + C6/8/3
- insert_note s10@5/6: + C6/8/3
- insert_note s10@11/12: + C6/8/3
- duration s11@0: 4 -> 8/3
- duration s11@1/12: 4 -> 8/3
- duration s11@1/6: 4 -> 8/3
- duration s11@1/4: 4 -> 8/3
- duration s11@1/3: 4 -> 8/3
- duration s11@5/12: 4 -> 8/3
- duration s11@1/2: 4 -> 8/3
- duration s11@7/12: 4 -> 8/3
- duration s11@2/3: 4 -> 8/3
- insert_note s11@3/4: + C5/8/3 tie=stop
- insert_note s11@5/6: + C5/8/3
- insert_note s11@11/12: + C5/8/3
- duration s12@0: 4 -> 8/3
- duration s12@0: 4 -> 8/3
- duration s12@1/12: 4 -> 8/3
- insert_note s12@1/12: + E4/8/3 chord
- insert_note s12@1/6: + G3/8/3
- move s12@1/12: 1/12 -> 1/6
- duration s12@1/6: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- insert_note s12@1/3: + G3/8/3
- insert_note s12@1/3: + E4/8/3 chord
- duration s12@5/12: 4 -> 8/3
- duration s12@5/12: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- insert_note s12@7/12: + G3/8/3
- insert_note s12@7/12: + E4/8/3 chord
- duration s12@2/3: 4 -> 8/3
- duration s12@2/3: 4 -> 8/3
- duration s12@3/4: 4 -> 8/3
- duration s12@3/4: 4 -> 8/3
- duration s12@5/6: 4 -> 8/3
- duration s12@5/6: 4 -> 8/3
- duration s12@11/12: 4 -> 8/3
- duration s12@11/12: 4 -> 8/3
- time_signature : [4, 4] -> [3, 4]

## bar 328
- pitch s3@0: A4 -> G5
- duration s3@0: 16 -> 8
- pitch s3@0: F5 -> B5
- accidental s3@0: 0 -> -1
- duration s3@0: 16 -> 8
- insert_note s3@1/4: + G5/8
- insert_note s3@1/4: + Bb5/8 chord
- pitch s3@1/2: A4 -> G5
- duration s3@1/2: 16 -> 8
- pitch s3@1/2: F5 -> B5
- accidental s3@1/2: 0 -> -1
- duration s3@1/2: 16 -> 8
- insert_note s3@3/4: + G5/8
- insert_note s3@3/4: + Bb5/8 chord
- duration s10@0: 4 -> 8/3
- duration s10@1/12: 4 -> 8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- duration s10@1/3: 4 -> 8/3
- duration s10@5/12: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- duration s10@7/12: 4 -> 8/3
- duration s10@2/3: 4 -> 8/3
- insert_note s10@3/4: + C5/8/3
- insert_note s10@5/6: + C5/8/3
- insert_note s10@11/12: + C5/8/3
- duration s11@0: 4 -> 8/3
- duration s11@1/12: 4 -> 8/3
- duration s11@1/6: 4 -> 8/3
- duration s11@1/4: 4 -> 8/3
- duration s11@1/3: 4 -> 8/3
- duration s11@5/12: 4 -> 8/3
- duration s11@1/2: 4 -> 8/3
- duration s11@7/12: 4 -> 8/3
- duration s11@2/3: 4 -> 8/3
- insert_note s11@3/4: + C4/8/3 tie=stop
- insert_note s11@5/6: + C4/8/3
- insert_note s11@11/12: + C4/8/3
- duration s12@0: 4 -> 8/3
- duration s12@0: 4 -> 8/3
- duration s12@1/12: 4 -> 8/3
- insert_note s12@1/12: + E4/8/3 chord
- insert_note s12@1/6: + G3/8/3
- move s12@1/12: 1/12 -> 1/6
- duration s12@1/6: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- duration s12@1/4: 4 -> 8/3
- insert_note s12@1/3: + G3/8/3
- insert_note s12@1/3: + E4/8/3 chord
- duration s12@5/12: 4 -> 8/3
- duration s12@5/12: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- duration s12@1/2: 4 -> 8/3
- insert_note s12@7/12: + G3/8/3
- insert_note s12@7/12: + E4/8/3 chord
- duration s12@2/3: 4 -> 8/3
- duration s12@2/3: 4 -> 8/3
- duration s12@3/4: 4 -> 8/3
- duration s12@3/4: 4 -> 8/3
- duration s12@5/6: 4 -> 8/3
- duration s12@5/6: 4 -> 8/3
- duration s12@11/12: 4 -> 8/3
- duration s12@11/12: 4 -> 8/3
- time_signature : [4, 4] -> [3, 4]

## bar 329
- tie s1@1/2: None -> start
- duration s3@0: 32 -> 16
- tie s3@0: start -> None
- duration s3@0: 32 -> 16
- tie s3@0: start -> None
- insert_note s3@1/2: + A4/16 tie=start
- insert_note s3@1/2: + F5/16 chord tie=start
- tie s4@1/2: None -> start
- tie s4@1/2: None -> start
- tie s6@3/4: None -> stop
- duration s7@0: 16 -> 24
- tie s9@1/2: None -> start
- duration s10@0: 4 -> 8/3
- insert_note s10@1/12: + F6/8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- insert_note s10@1/3: + F6/8/3
- duration s10@5/12: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- tie s10@1/2: None -> start
- insert_note s10@7/12: + F6/8/3 tie=stop
- duration s10@2/3: 4 -> 8/3
- duration s10@3/4: 4 -> 8/3
- duration s10@5/6: 4 -> 8/3
- duration s10@11/12: 4 -> 8/3
- duration s11@0: 4 -> 8/3
- insert_note s11@1/12: + A5/8/3
- duration s11@1/6: 4 -> 8/3
- duration s11@1/4: 4 -> 8/3
- insert_note s11@1/3: + A5/8/3
- duration s11@5/12: 4 -> 8/3
- duration s11@1/2: 4 -> 8/3
- tie s11@1/2: None -> start
- insert_note s11@7/12: + A5/8/3 tie=stop
- duration s11@2/3: 4 -> 8/3
- duration s11@3/4: 4 -> 8/3
- duration s11@5/6: 4 -> 8/3
- duration s11@11/12: 4 -> 8/3
- tie s12@0: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 330
- tie s2@0: None -> start
- tie s2@1/4: None -> stop
- tie s2@1/2: None -> stop
- duration s3@0: 16 -> 32
- tie s3@0: stop -> start
- duration s3@0: 16 -> 32
- tie s3@0: stop -> start
- delete_note s3@1: - F5/16 tie=start
- delete_note s3@1: - A5/16 chord tie=start
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s5@0: None -> start
- tie s5@1/4: None -> stop
- tie s6@0: None -> start
- tie s6@1/4: None -> stop
- rest s7@0: - rest/36
- tie s8@0: None -> start
- tie s8@0: None -> start
- rest s9@0: - rest/36
- duration s10@0: 4 -> 8/3
- tie s10@0: None -> start
- insert_note s10@1/12: + F6/8/3 tie=stop
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- insert_note s10@1/3: + F6/8/3
- duration s10@5/12: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- insert_note s10@7/12: + F6/8/3
- duration s10@2/3: 4 -> 8/3
- duration s10@3/4: 4 -> 8/3
- duration s10@5/6: 4 -> 8/3
- duration s10@11/12: 4 -> 8/3
- duration s11@0: 4 -> 8/3
- tie s11@0: None -> start
- insert_note s11@1/12: + A5/8/3 tie=stop
- duration s11@1/6: 4 -> 8/3
- duration s11@1/4: 4 -> 8/3
- insert_note s11@1/3: + A5/8/3
- duration s11@5/12: 4 -> 8/3
- duration s11@1/2: 4 -> 8/3
- insert_note s11@7/12: + A5/8/3
- duration s11@2/3: 4 -> 8/3
- duration s11@3/4: 4 -> 8/3
- duration s11@5/6: 4 -> 8/3
- duration s11@11/12: 4 -> 8/3
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s13@1/2: None -> stop
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 331
- tie s1@0: stop -> None
- tie s2@0: None -> stop
- insert_note s3@0: + A4/16
- chord s3@1/2: False -> True
- move s3@1/2: 1/2 -> 0
- duration s3@0: 32 -> 16
- tie s3@0: both -> None
- insert_note s3@1/2: + F5/16 tie=start
- move s3@1: 1 -> 1/2
- duration s3@1/2: 32 -> 16
- tie s3@1/2: both -> start
- tie s4@0: None -> stop
- tie s5@0: None -> stop
- duration s7@0: 16 -> 24
- tie s9@0: None -> stop
- tie s9@1/2: None -> start
- duration s10@0: 4 -> 8/3
- insert_note s10@1/12: + A6/8/3
- duration s10@1/6: 4 -> 8/3
- duration s10@1/4: 4 -> 8/3
- insert_note s10@1/3: + A6/8/3
- duration s10@5/12: 4 -> 8/3
- duration s10@1/2: 4 -> 8/3
- tie s10@1/2: None -> start
- insert_note s10@7/12: + A6/8/3 tie=stop
- duration s10@2/3: 4 -> 8/3
- duration s10@3/4: 4 -> 8/3
- duration s10@5/6: 4 -> 8/3
- duration s10@11/12: 4 -> 8/3
- duration s11@0: 4 -> 8/3
- insert_note s11@1/12: + F6/8/3
- duration s11@1/6: 4 -> 8/3
- insert_note s11@1/4: + A5/8/3
- chord s11@1/3: False -> True
- move s11@1/3: 1/3 -> 1/4
- duration s11@1/4: 4 -> 8/3
- insert_note s11@1/3: + A5/8/3
- insert_note s11@1/3: + F6/8/3 chord
- move s11@13/24: 13/24 -> 5/12
- duration s11@5/12: 4 -> 8/3
- move s11@1/2: 1/2 -> 5/12
- duration s11@5/12: 4 -> 8/3
- duration s11@1/2: 4 -> 8/3
- tie s11@1/2: None -> start
- duration s11@1/2: 4 -> 8/3
- tie s11@1/2: None -> start
- insert_note s11@7/12: + A5/8/3 tie=stop
- insert_note s11@7/12: + F6/8/3 chord tie=stop
- duration s11@2/3: 4 -> 8/3
- duration s11@2/3: 4 -> 8/3
- duration s11@3/4: 4 -> 8/3
- duration s11@3/4: 4 -> 8/3
- duration s11@5/6: 4 -> 8/3
- duration s11@5/6: 4 -> 8/3
- duration s11@11/12: 4 -> 8/3
- duration s11@11/12: 4 -> 8/3
- tie s13@0: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 332
- tie s1@0: both -> start
- tie s2@0: None -> start
- tie s2@1/4: None -> stop
- duration s3@0: 16 -> 32
- tie s3@0: stop -> start
- duration s3@0: 16 -> 32
- tie s3@0: stop -> start
- delete_note s3@1: - F5/16
- delete_note s3@1: - A5/16 chord
- tie s4@0: both -> start
- tie s4@0: both -> start
- tie s5@0: None -> start
- tie s5@1/4: None -> stop
- tie s6@0: None -> start
- rest s7@0: - rest/48
- tie s8@0: None -> start
- tie s8@0: None -> start
- rest s9@0: - rest/48
- duration s10@0: 24 -> 16
- tie s10@0: None -> start
- duration s10@1/2: 24 -> 16
- tie s10@1/2: None -> stop
- chord s11@0: True -> False
- duration s11@0: 24 -> 16
- tie s11@0: None -> start
- duration s11@0: 24 -> 16
- tie s11@0: None -> start
- delete_note s11@0: - C5/24
- move s11@-1/4: -1/4 -> 1/2
- duration s11@1/2: 24 -> 16
- tie s11@1/2: None -> stop
- move s11@-1/4: -1/4 -> 1/2
- duration s11@1/2: 24 -> 16
- tie s11@1/2: None -> stop
- tie s12@0: None -> start
- tie s13@0: None -> start
- tie s14@0: None -> start
- time_signature : [4, 4] -> [3, 4]

## bar 333
- tie s1@0: stop -> None
- tie s2@0: None -> stop
- pitch s3@0: E5 -> F5
- duration s3@0: 24 -> 16
- pitch s3@0: G5 -> A5
- duration s3@0: 24 -> 16
- pitch s3@1/2: E5 -> F5
- duration s3@1/2: 8 -> 16
- pitch s3@1/2: G5 -> A5
- duration s3@1/2: 8 -> 16
- tie s5@0: None -> stop
- tie s9@0: None -> stop
- duration s10@0: 24 -> 16
- duration s10@1/2: 24 -> 16
- chord s11@0: True -> False
- duration s11@0: 24 -> 16
- duration s11@0: 24 -> 16
- delete_note s11@0: - C5/24
- move s11@-1/4: -1/4 -> 1/2
- duration s11@1/2: 24 -> 16
- move s11@-1/4: -1/4 -> 1/2
- duration s11@1/2: 24 -> 16
- tie s13@0: None -> stop
- time_signature : [4, 4] -> [3, 4]

## bar 334
- pitch s3@0: F5 -> E5
- duration s3@0: 16 -> 24
- pitch s3@0: A5 -> G5
- duration s3@0: 16 -> 24
- pitch s3@3/4: F5 -> E5
- duration s3@3/4: 16 -> 8
- pitch s3@3/4: A5 -> G5
- duration s3@3/4: 16 -> 8
- rest s7@0: - rest/48
- duration s8@0: 16 -> 24
- duration s10@0: 24 -> 16
- duration s10@1/2: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@1/2: 24 -> 16
- duration s11@1/2: 24 -> 16
- time_signature : [4, 4] -> [3, 4]

## bar 335
- pitch s3@0: E5 -> F5
- duration s3@0: 24 -> 16
- pitch s3@0: G5 -> A5
- duration s3@0: 24 -> 16
- pitch s3@1/2: E5 -> F5
- duration s3@1/2: 8 -> 16
- pitch s3@1/2: G5 -> A5
- duration s3@1/2: 8 -> 16
- duration s10@0: 24 -> 16
- duration s10@1/2: 24 -> 16
- duration s11@0: 24 -> 16
- tie s11@0: start -> None
- duration s11@0: 24 -> 16
- duration s11@1/2: 24 -> 16
- tie s11@1/2: stop -> None
- duration s11@1/2: 24 -> 16
- time_signature : [4, 4] -> [3, 4]

## bar 336
- pitch s3@0: F5 -> E5
- duration s3@0: 16 -> 24
- pitch s3@0: A5 -> G5
- duration s3@0: 16 -> 24
- pitch s3@3/4: F5 -> E5
- duration s3@3/4: 16 -> 8
- pitch s3@3/4: A5 -> G5
- duration s3@3/4: 16 -> 8
- rest s7@0: - rest/48
- duration s8@0: 16 -> 24
- duration s10@0: 24 -> 16
- duration s10@1/2: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@1/2: 24 -> 16
- duration s11@1/2: 24 -> 16
- time_signature : [4, 4] -> [3, 4]

## bar 337
- pitch s3@0: E5 -> F5
- duration s3@0: 24 -> 16
- pitch s3@0: G5 -> A5
- duration s3@0: 24 -> 16
- pitch s3@1/2: E5 -> F5
- duration s3@1/2: 8 -> 16
- pitch s3@1/2: G5 -> A5
- duration s3@1/2: 8 -> 16
- duration s10@0: 24 -> 16
- duration s10@1/2: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@1/2: 24 -> 16
- duration s11@1/2: 24 -> 16
- time_signature : [4, 4] -> [3, 4]

## bar 338
- rest s7@0: - rest/48
- duration s8@0: 16 -> 24
- duration s10@0: 24 -> 16
- duration s10@1/2: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@1/2: 24 -> 16
- duration s11@1/2: 24 -> 16
- time_signature : [4, 4] -> [3, 4]

## bar 339
- rest s7@0: - rest/48
- duration s8@0: 16 -> 24
- duration s10@0: 24 -> 16
- duration s10@1/2: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@0: 24 -> 16
- duration s11@1/2: 24 -> 16
- duration s11@1/2: 24 -> 16
- time_signature : [4, 4] -> [3, 4]

## bar 340
- pitch s3@0: C5 -> E5
- duration s3@0: 32 -> 24
- pitch s3@0: C6 -> G5
- duration s3@0: 32 -> 24
- insert_note s3@3/4: + E5/8
- insert_note s3@3/4: + G5/8 chord
- duration s5@0: 16 -> 24
- move s5@1/2: 1/2 -> 3/4
- rest s7@0: - rest/48
- duration s8@0: 16 -> 24
- duration s10@0: 24 -> 16
- duration s10@1/2: 24 -> 16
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
- tie s3@0: None -> start
- tie s4@0: None -> start
- tie s4@0: None -> start
- tie s5@0: None -> start
- chord s5@0: True -> False
- tie s5@0: None -> start
- tie s6@0: None -> start
- chord s6@0: True -> False
- tie s6@0: None -> start
- rest s7@0: - rest/32
- tie s8@0: None -> start
- chord s8@0: True -> False
- tie s8@0: None -> start
- tie s9@0: None -> start
- insert_note s10@0: + F6/2 tie=start
- insert_note s10@1/16: + F6/2 tie=stop
- duration s10@1/8: 8 -> 2
- duration s10@3/16: 8 -> 2
- insert_note s10@3/8: + A5/2
- insert_note s10@7/16: + A5/2
- insert_note s10@1/2: + Bb5/2
- insert_note s10@9/16: + Bb5/2
- pitch s10@7/8: A5 -> C6
- pitch s10@15/16: A5 -> C6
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
- pitch s3@0: F5 -> C5
- duration s3@0: 8 -> 32
- pitch s3@0: A5 -> C6
- duration s3@0: 8 -> 32
- rest s3@1: - rest/8
- rest s3@1: - rest/16
- tie s4@0: None -> stop
- tie s5@0: None -> stop
- chord s5@0: True -> False
- tie s5@0: None -> stop
- tie s6@0: None -> stop
- chord s6@0: True -> False
- tie s6@0: None -> stop
- rest s7@0: - rest/36
- tie s8@0: None -> stop
- chord s8@0: True -> False
- tie s8@0: None -> stop
- duration s9@0: 32 -> 30
- pitch s10@11/16: B5 -> E6
- accidental s10@11/16: -1 -> 0
- duration s10@11/16: 4 -> 2
- pitch s10@3/4: B5 -> F6
- accidental s10@3/4: -1 -> 0
- duration s10@3/4: 4 -> 2
- pitch s11@11/16: B5 -> E6
- accidental s11@11/16: -1 -> 0
- duration s11@11/16: 4 -> 2
- pitch s11@3/4: B5 -> F6
- accidental s11@3/4: -1 -> 0
- duration s11@3/4: 4 -> 2
- time_signature : [4, 4] -> [3, 4]

## bar 343
- duration s2@3/8: 2 -> 4/3
- duration s2@5/12: 2 -> 4/3
- duration s2@11/24: 2 -> 4/3
- time_signature : [4, 4] -> [3, 4]

## bar 344
- duration s2@3/8: 2 -> 4/3
- duration s2@5/12: 2 -> 4/3
- duration s2@11/24: 2 -> 4/3
- time_signature : [4, 4] -> [3, 4]

## bar 345
- duration s2@3/8: 2 -> 4/3
- duration s2@5/12: 2 -> 4/3
- duration s2@11/24: 2 -> 4/3
- chord s3@0: True -> False
- delete_note s3@0: - A4/8
- delete_note s3@1/4: - F5/8 chord
- pitch s3@1/4: A4 -> A5
- chord s3@1/4: False -> True
- move s3@1/4: 1/4 -> 0
- move s3@0: 0 -> 1/4
- move s3@3/4: 3/4 -> 1/2
- duration s3@1/2: 8 -> 16
- duration s5@1/4: 4 -> 6
- duration s5@1/4: 4 -> 6
- time_signature : [4, 4] -> [3, 4]

## bar 346
- rest s2@1/4: + rest/4
- rest s2@3/4: + rest/4
- duration s2@7/8: 8 -> 4/3
- duration s2@11/12: 8 -> 4/3
- insert_note s2@23/24: + E6/4/3
- insert_note s3@1/2: + A4/8
- insert_note s3@1/2: + F5/8 chord
- duration s3@3/4: 16 -> 8
- move s7@1/4: 1/4 -> 1/2
- move s7@1/4: 1/4 -> 1/2
- move s7@1/2: 1/2 -> 3/4
- time_signature : [4, 4] -> [3, 4]

## bar 347
- insert_note s3@0: + A4/8
- insert_note s3@0: + F5/8 chord
- rest s3@1/4: + rest/8
- rest s3@1/2: + rest/16
- time_signature : [4, 4] -> [3, 4]
