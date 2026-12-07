# Edit list: bwv1042-1 / r300 (copista2m)

**PROVEN** · 144 edits · insert_note 16, delete_note 5, rest 25, pitch 6, accidental 7, duration 48, tie 23, move 14

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [97, 99, 101] | pass |
| note_band | pass | pass |
| meter_fill | FAIL [97, 99, 101] | pass |

## bar 2
- insert_note s1@1/2: + B4/4
- move s1@3/4: 3/4 -> 5/8

## bar 12
- rest s4@0: - rest/32

## bar 13
- duration s1@5/8: 4/3 -> 2
- duration s1@11/16: 4/3 -> 1
- duration s1@23/32: 4/3 -> 1
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32

## bar 14
- rest s2@0: - rest/32
- rest s3@0: - rest/32

## bar 26
- insert_note s3@1/4: + B4/2
- move s3@3/8: 3/8 -> 5/16

## bar 29
- duration s1@15/16: 2 -> 1
- insert_note s1@31/32: + F#5/1
- duration s2@15/16: 4/3 -> 1
- insert_note s2@31/32: + F#5/1
- rest s2@1: - rest/2/3

## bar 32
- duration s1@1/16: 2 -> 1
- duration s1@3/32: 2/3 -> 1
- duration s1@1/8: 4/3 -> 2
- rest s5@0: - rest/32

## bar 33
- tie s1@0: stop -> start
- tie s1@1/2: None -> stop

## bar 34
- accidental s2@7/16: 0 -> 1

## bar 38
- duration s1@1/4: 2 -> 4
- move s1@7/16: 7/16 -> 3/8

## bar 42
- duration s1@1/4: 8/3 -> 2
- duration s1@5/16: 4/3 -> 2

## bar 48
- duration s1@9/16: 2/3 -> 1
- duration s1@19/32: 4/3 -> 1

## bar 49
- duration s1@1/16: 2/3 -> 1
- duration s1@3/32: 4/3 -> 1
- duration s1@1/4: 4/3 -> 1
- duration s1@9/32: 4/3 -> 1
- duration s1@5/16: 4/3 -> 2
- duration s1@13/32: 4/3 -> 1
- move s1@43/96: 43/96 -> 7/16
- duration s1@7/16: 4/3 -> 2
- duration s1@1/2: 4/3 -> 1
- duration s1@17/32: 4/3 -> 1
- duration s1@9/16: 4/3 -> 2

## bar 50
- duration s1@3/8: 1 -> 2
- move s1@1/2: 1/2 -> 7/16
- duration s1@7/16: 1 -> 2
- rest s5@0: - rest/32

## bar 51
- tie s1@0: both -> start

## bar 52
- insert_note s3@3/8: + B4/4
- move s3@5/8: 5/8 -> 1/2

## bar 62
- tie s2@0: None -> start

## bar 63
- tie s2@0: None -> stop

## bar 65
- accidental s4@1/4: 0 -> 1

## bar 67
- tie s4@7/8: None -> start

## bar 68
- tie s4@0: None -> stop

## bar 80
- duration s1@1/2: 4/3 -> 2
- duration s1@9/16: 4/3 -> 1
- duration s1@19/32: 4/3 -> 1

## bar 81
- duration s1@9/16: 2 -> 1
- duration s1@19/32: 4/3 -> 1
- duration s1@5/8: 4/3 -> 2
- duration s1@11/16: 4/3 -> 2
- duration s1@3/4: 4/3 -> 2
- duration s1@13/16: 4/3 -> 1
- duration s1@27/32: 4/3 -> 1

## bar 82
- duration s1@0: 4/3 -> 2
- duration s1@1/16: 4/3 -> 1
- duration s1@3/32: 4/3 -> 1
- duration s1@1/4: 4/3 -> 2
- duration s1@5/16: 4/3 -> 1
- duration s1@11/32: 4/3 -> 1

## bar 86
- insert_note s1@1/8: + E5/2
- move s1@1/4: 1/4 -> 3/16
- accidental s5@7/16: 1 -> 0

## bar 93
- tie s3@1/2: None -> start

## bar 94
- tie s3@0: None -> stop

## bar 95
- rest s3@1/4: + rest/8
- move s3@3/4: 3/4 -> 1/2

## bar 96
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- rest s4@0: - rest/32

## bar 97
- insert_note s1@5/8: + A#4/2
- delete_note s1@3/4: - A#4/2
- move s1@13/16: 13/16 -> 3/4
- insert_note s1@7/8: + F#5/4 tie=start
- delete_note s1@7/8: - F#5/2
- rest s1@7/8: - rest/2
- rest s3@0: - rest/32
- rest s4@0: - rest/32

## bar 98
- tie s1@0: None -> stop
- rest s3@0: - rest/32
- rest s4@0: - rest/32
- duration s5@5/8: 8 -> 4

## bar 99
- insert_note s1@0: + D5/4
- move s1@1/8: 1/8 -> 0
- pitch s1@1/8: D5 -> B4
- duration s1@1/8: 4 -> 2
- insert_note s1@3/16: + C#5/2
- insert_note s1@1/4: + D5/4
- pitch s1@3/8: B4 -> E5
- move s1@3/8: 3/8 -> 1/4
- duration s1@1/4: 2 -> 4
- pitch s1@7/16: E5 -> B4
- duration s1@7/16: 4 -> 2
- pitch s1@1/2: D5 -> C5
- accidental s1@1/2: 0 -> 1
- pitch s1@5/8: C5 -> A4
- accidental s1@5/8: 1 -> 0
- insert_note s1@11/16: + B4/2
- move s1@13/16: 13/16 -> 3/4
- pitch s1@7/8: A4 -> B4
- delete_note s1@15/16: - B4/2
- delete_note s1@15/16: - C#5/4
- delete_note s1@15/16: - B4/2
- rest s3@0: - rest/32
- rest s4@0: - rest/32

## bar 100
- rest s4@0: - rest/32

## bar 101
- move s1@1/4: 1/4 -> 1/8

## bar 106
- tie s2@0: both -> start
- tie s3@0: both -> start
- tie s4@0: both -> start
- tie s5@0: both -> start

## bar 107
- accidental s5@7/8: 1 -> 2

## bar 110
- tie s2@0: None -> start

## bar 112
- tie s2@0: stop -> start

## bar 113
- tie s2@0: None -> stop

## bar 114
- tie s2@0: None -> start
- tie s3@0: None -> start
- tie s4@0: None -> start
- tie s5@0: None -> start

## bar 115
- tie s4@0: None -> stop

## bar 116
- tie s1@1/2: None -> start

## bar 121
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- duration s5@1/2: 16 -> 4
- insert_note s5@5/8: + A#3/4
- insert_note s5@3/4: + B3/4
- insert_note s5@7/8: + G#3/4

## bar 122
- rest s2@0: - rest/32
- rest s3@0: - rest/32
- accidental s5@0: 1 -> 2
- duration s5@0: 2 -> 4
- move s5@5/16: 5/16 -> 1/4
- insert_note s5@1/2: + G#2/8
- duration s5@3/4: 16 -> 8
