# Edit list: s1-prelude / real-klengel (legato2)

**PROVEN** · 203 edits · merge_bar 3, split_bar 1, insert_note 2, delete_note 102, rest 17, pitch 31, accidental 14, duration 1, tie 2, chord 3, grace 1, move 26

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [44] | pass |
| bar_lengths | FAIL [35, 36, 37, 40, 41, 42, 'count'] | pass |
| note_band | FAIL [30, 31, 35, 36, 37, 38, 41, 42, 'count'] | pass |
| meter_fill | FAIL [35, 36, 37, 40, 41, 42] | pass |

## bar 1
- pitch s1@0: B2 -> G2

## bar 3
- pitch s1@1/16: D3 -> F3
- accidental s1@1/16: 0 -> 1

## bar 6
- pitch s1@1/16: E3 -> G3
- delete_note s1@3/4: - G3/2
- insert_note s1@15/16: + G3/2

## bar 11
- pitch s1@1/8: D3 -> F3
- accidental s1@1/4: 1 -> 0
- accidental s1@5/8: 1 -> 0
- accidental s1@3/4: 1 -> 0

## bar 14
- pitch s1@1/8: G3 -> E3

## bar 16
- pitch s1@1/8: D3 -> F3
- accidental s1@1/4: 1 -> 0
- accidental s1@3/8: 1 -> 0
- pitch s1@5/8: D3 -> F3
- accidental s1@3/4: 1 -> 0
- pitch s1@7/8: D3 -> F3

## bar 17
- pitch s1@3/8: C3 -> E3
- pitch s1@7/8: C3 -> E3

## bar 21
- rest s1@0: - rest/16
- rest s1@0: - rest/16

## bar 22
- merge_bar: bar 22 + bar 23
- merge_bar: bar 22 + bar 23
- pitch s1@1/4: B3 -> A3
- tie s1@3/8: None -> start
- tie s1@1/2: None -> stop
- pitch s1@9/16: C3 -> A2
- rest s1@1: - rest/16
- rest s1@1: - rest/16
- rest s1@1: - rest/16
- rest s1@1: - rest/16
- delete_note s1@1: - C2/2
- delete_note s1@1: - C2/2
- delete_note s1@1: - A2/2
- delete_note s1@1: - A2/2
- delete_note s1@1: - D3/2
- delete_note s1@1: - D3/2
- delete_note s1@1: - D3/2
- delete_note s1@1: - E3/2
- delete_note s1@1: - C2/2
- delete_note s1@1: - A2/2
- delete_note s1@1: - B2/2
- delete_note s1@1: - C3/2
- delete_note s1@1: - C3/2
- delete_note s1@1: - D3/2
- delete_note s1@1: - D3/2
- delete_note s1@1: - D3/2
- delete_note s1@1: - E3/2
- delete_note s1@1: - E3/2
- delete_note s1@1: - E3/2
- delete_note s1@1: - E3/2
- delete_note s1@1: - F#3/2
- delete_note s1@1: - F#3/2
- delete_note s1@1: - F#3/2
- delete_note s1@1: - F#3/2
- delete_note s1@1: - F#3/2
- delete_note s1@1: - F#3/2
- delete_note s1@1: - G3/2
- delete_note s1@1: - B3/2
- delete_note s1@1: - C#4/2
- delete_note s1@1: - D4/4
- delete_note s1@1: - D4/2

## bar 27
- pitch s1@1/4: E3 -> G3
- pitch s1@5/16: D3 -> E3

## bar 28
- rest s1@0: - rest/16
- rest s1@0: - rest/2
- delete_note s1@0: - A2/2
- delete_note s1@0: - B2/2
- delete_note s1@0: - C#3/2
- delete_note s1@0: - B2/2
- delete_note s1@0: - A2/2
- delete_note s1@0: - G2/2
- delete_note s1@0: - D2/2

## bar 29
- rest s1@0: - rest/16
- rest s1@0: - rest/2
- rest s1@0: - rest/2
- delete_note s1@0: - B1/2
- delete_note s1@0: - A1/2
- delete_note s1@0: - A1/2
- delete_note s1@0: - A1/2
- delete_note s1@0: - A1/2
- delete_note s1@0: - A1/2

## bar 30
- pitch s1@0: E3 -> C3

## bar 31
- pitch s1@0: C3 -> A2

## bar 33
- rest s1@0: - rest/16
- rest s1@0: - rest/2
- delete_note s1@0: - A2/2
- delete_note s1@0: - A2/2
- delete_note s1@1/8: - B1/2
- delete_note s1@1/8: - B1/2
- pitch s1@0: A2 -> A3
- move s1@0: 0 -> 11/16
- move s1@11/16: 11/16 -> 3/4
- pitch s1@3/4: B1 -> A3
- move s1@3/4: 3/4 -> 13/16
- move s1@13/16: 13/16 -> 7/8

## bar 34
- pitch s1@0: A2 -> A3
- move s1@0: 0 -> 1/16
- delete_note s1@1/16: - B2/2
- delete_note s1@1/16: - B2/2
- delete_note s1@1/16: - B1/2
- delete_note s1@1/16: - B1/2
- delete_note s1@1/16: - B1/2
- delete_note s1@1/8: - B2/2
- delete_note s1@1/8: - C3/2
- delete_note s1@1/8: - D3/2
- delete_note s1@1/8: - D3/2
- delete_note s1@1/8: - D3/2
- delete_note s1@5/16: - A3/2
- pitch s1@1/16: B2 -> D3
- move s1@1/16: 1/16 -> 3/8
- move s1@3/8: 3/8 -> 7/16
- pitch s1@7/16: D3 -> D4
- move s1@7/16: 7/16 -> 3/4
- delete_note s1@3/4: - B3/2
- move s1@3/4: 3/4 -> 13/16

## bar 35
- delete_note s1@0: - C4/2
- delete_note s1@0: - A3/2
- move s1@0: 0 -> 1/8
- delete_note s1@1/8: - A3/2
- move s1@1/8: 1/8 -> 1/4
- delete_note s1@1/4: - A3/2
- move s1@1/4: 1/4 -> 3/8
- delete_note s1@3/8: - F#3/2
- delete_note s1@3/8: - D3/2
- delete_note s1@3/8: - A2/2
- delete_note s1@3/8: - A2/2
- delete_note s1@3/8: - B2/2
- delete_note s1@3/8: - A2/2
- delete_note s1@3/8: - G2/2
- rest s1@11/16: - rest/2
- pitch s1@3/8: A2 -> B3
- move s1@3/8: 3/8 -> 3/4
- move s1@3/4: 3/4 -> 13/16
- insert_note s1@7/8: + G3/2

## bar 36
- delete_note s1@0: - A2/2
- delete_note s1@0: - A2/2
- delete_note s1@0: - A2/2
- delete_note s1@0: - A2/2
- delete_note s1@0: - A2/2
- delete_note s1@0: - A2/2
- delete_note s1@0: - G2/2
- delete_note s1@0: - A2/2
- delete_note s1@0: - A2/2
- delete_note s1@0: - A2/2
- delete_note s1@0: - A2/2
- delete_note s1@0: - G2/2
- delete_note s1@0: - A2/2
- delete_note s1@0: - A2/2
- pitch s1@3/8: G3 -> F3
- accidental s1@3/8: 0 -> 1

## bar 38
- delete_note s1@1/8: - D4/2 chord
- accidental s1@1/4: 0 -> 1
- pitch s1@5/16: D4 -> D3
- pitch s1@5/16: F4 -> D4
- accidental s1@5/16: 1 -> 0
- chord s1@5/16: True -> False
- move s1@5/16: 5/16 -> 3/8
- accidental s1@1/2: 0 -> -1
- delete_note s1@1/2: - Gb4/2 chord
- pitch s1@5/8: G4 -> D3
- chord s1@5/8: True -> False
- move s1@5/8: 5/8 -> 11/16
- accidental s1@3/4: 1 -> 0
- delete_note s1@3/4: - A4/2 chord
- pitch s1@7/8: A4 -> D3
- accidental s1@7/8: 1 -> 0
- chord s1@7/8: True -> False
- move s1@7/8: 7/8 -> 15/16

## bar 39
- merge_bar: bar 39 + bar 40
- split_bar: bar 39 at 25/16
- move s1@1: 1 -> 1/2
- pitch s1@3/4: B4 -> G4
- pitch s1@7/8: B4 -> G4
- rest s1@1: - rest/16
- rest s1@1: - rest/2
- delete_note s1@1: - B4/2

## bar 40
- pitch s1@0: A3 -> G4
- rest s1@0: - rest/2
- move s1@0: 0 -> 1/16
- delete_note s1@1/16: - D3/2
- delete_note s1@1/16: - A3/2
- delete_note s1@1/8: - A3/2
- move s1@1/16: 1/16 -> 1/4
- delete_note s1@1/4: - E4/2
- move s1@1/4: 1/4 -> 5/16
- move s1@5/16: 5/16 -> 3/8
- move s1@3/8: 3/8 -> 1/2
- delete_note s1@1/2: - B4/2
- delete_note s1@1/2: - G4/2
- move s1@1/2: 1/2 -> 5/8
- delete_note s1@5/8: - E4/2
- delete_note s1@5/8: - A3/2
- delete_note s1@5/8: - G4/2
- delete_note s1@11/16: - A3/2
- delete_note s1@11/16: - G4/2
- delete_note s1@11/16: - A3/2
- move s1@5/8: 5/8 -> 11/16
- move s1@11/16: 11/16 -> 7/8

## bar 41
- pitch s1@1/2: A4 -> F4
- accidental s1@1/2: 0 -> 1

## bar 42
- grace s1@0: True -> False
- duration s1@0: 4 -> 32
