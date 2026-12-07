# Edit list: s1-prelude / real-klengel (homr)

**PROVEN** · 145 edits · merge_bar 3, split_bar 4, insert_note 31, delete_note 3, pitch 77, accidental 19, tie 2, chord 1, clef 2, move 3

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [41] | pass |
| bar_lengths | FAIL [26, 38, 'count'] | pass |
| note_band | FAIL [38, 41, 'count'] | pass |
| meter_fill | FAIL [26, 38] | pass |

## bar 22
- pitch s1@1/4: B3 -> A3
- tie s1@3/8: None -> start
- tie s1@1/2: None -> stop

## bar 25
- split_bar: bar 25 at 5/16
- pitch s1@0: B3 -> D2
- clef s1@0: treble -> bass
- pitch s1@1/16: E4 -> A2
- pitch s1@1/8: G4 -> D3
- insert_note s1@3/16: + F#3/2
- insert_note s1@1/4: + A3/2
- pitch s1@5/16: B4 -> B3
- pitch s1@3/8: E5 -> C4
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + B3/2
- insert_note s1@9/16: + G3/2
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + C3/2
- insert_note s1@3/4: + B2/2
- insert_note s1@13/16: + G2/2
- insert_note s1@7/8: + A2/2
- insert_note s1@15/16: + B2/2

## bar 26
- pitch s1@0: F5 -> D2
- pitch s1@1/16: G5 -> G2
- pitch s1@1/8: E5 -> B2
- pitch s1@3/16: A5 -> D3
- accidental s1@3/16: 1 -> 0
- pitch s1@1/4: G5 -> G3
- accidental s1@1/4: -1 -> 0
- pitch s1@5/16: F5 -> A3
- pitch s1@3/8: G5 -> B3
- accidental s1@3/8: -1 -> 0
- pitch s1@7/16: G5 -> G3
- accidental s1@7/16: -1 -> 0
- pitch s1@1/2: F5 -> C4
- accidental s1@1/2: 0 -> 1
- pitch s1@9/16: E5 -> B3
- accidental s1@9/16: 1 -> -1
- pitch s1@5/8: F5 -> A3
- insert_note s1@11/16: + Bb3/2
- insert_note s1@3/4: + Bb3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + G#3/2
- insert_note s1@15/16: + A3/2

## bar 27
- merge_bar: bar 27 + bar 28
- split_bar: bar 27 at 11/8
- pitch s1@0: A4 -> A3
- pitch s1@1/16: G4 -> G3
- pitch s1@1/8: F4 -> F3
- pitch s1@3/16: E4 -> G3
- pitch s1@1/4: D4 -> G3
- accidental s1@1/4: 1 -> 0
- pitch s1@5/16: F4 -> E3
- accidental s1@5/16: 1 -> 0
- pitch s1@3/8: A4 -> C3
- accidental s1@3/8: 0 -> 1
- pitch s1@7/16: E5 -> B2
- pitch s1@1/2: F5 -> A2
- pitch s1@9/16: A5 -> C3
- pitch s1@5/8: B5 -> E3
- pitch s1@11/16: A5 -> G3
- accidental s1@11/16: 1 -> 0
- delete_note s1@1: - B5/2
- delete_note s1@1: - F5/2
- pitch s1@1: D5 -> A3
- move s1@1: 1 -> 3/4
- pitch s1@13/16: C5 -> C4
- accidental s1@13/16: 0 -> 1
- pitch s1@7/8: D5 -> D4
- pitch s1@15/16: F5 -> C4
- accidental s1@15/16: 0 -> 1

## bar 28
- pitch s1@0: B4 -> D4
- pitch s1@1/16: D5 -> A3
- pitch s1@1/8: F4 -> F3
- accidental s1@1/8: 0 -> 1
- pitch s1@3/16: B4 -> E3
- insert_note s1@1/4: + F#3/2
- pitch s1@5/16: A4 -> A3
- accidental s1@5/16: 1 -> 0
- pitch s1@3/8: G4 -> D3
- pitch s1@7/16: F4 -> F3
- accidental s1@7/16: 0 -> 1
- pitch s1@1/2: E4 -> A2
- pitch s1@9/16: D4 -> D3
- pitch s1@5/8: C4 -> C3
- accidental s1@5/8: 0 -> 1
- insert_note s1@11/16: + B2/2
- insert_note s1@3/4: + A2/2
- insert_note s1@13/16: + G2/2
- insert_note s1@7/8: + F#2/2
- insert_note s1@15/16: + E2/2

## bar 39
- merge_bar: bar 39 + bar 40
- split_bar: bar 39 at 11/8
- insert_note s1@1/2: + G4/2
- pitch s1@17/16: E6 -> B3
- move s1@17/16: 17/16 -> 9/16
- clef s1@9/16: treble -> bass
- pitch s1@5/8: F5 -> D3
- pitch s1@11/16: B4 -> B3
- insert_note s1@3/4: + G4/2
- pitch s1@13/16: F5 -> B3
- pitch s1@7/8: E6 -> G4
- pitch s1@15/16: F5 -> B3

## bar 40
- merge_bar: bar 40 + bar 41
- split_bar: bar 40 at 11/8
- pitch s1@0: E6 -> G4
- pitch s1@1/16: F5 -> A3
- pitch s1@1/8: E6 -> D3
- pitch s1@3/16: F5 -> A3
- pitch s1@1/4: B4 -> G4
- pitch s1@5/16: F5 -> A3
- pitch s1@3/8: E6 -> G4
- pitch s1@7/16: F5 -> A3
- pitch s1@1/2: E6 -> G4
- pitch s1@9/16: F5 -> A3
- pitch s1@1: D6 -> D3
- move s1@1: 1 -> 5/8
- pitch s1@11/16: A5 -> A3
- pitch s1@3/4: B4 -> G4
- pitch s1@13/16: A5 -> A3
- pitch s1@7/8: D6 -> G4
- pitch s1@15/16: A5 -> A3

## bar 41
- pitch s1@0: D6 -> F4
- accidental s1@0: 0 -> 1
- pitch s1@1/16: A5 -> C4
- pitch s1@1/8: D6 -> D3
- pitch s1@3/16: A5 -> C4
- pitch s1@1/4: B4 -> F4
- accidental s1@1/4: 0 -> 1
- pitch s1@5/16: A5 -> C4
- pitch s1@3/8: D6 -> F4
- accidental s1@3/8: 0 -> 1
- pitch s1@7/16: A5 -> C4
- insert_note s1@1/2: + F#4/2
- insert_note s1@9/16: + C4/2
- pitch s1@5/8: D6 -> D3
- pitch s1@11/16: A5 -> C4
- insert_note s1@3/4: + F#4/2
- insert_note s1@13/16: + C4/2
- insert_note s1@7/8: + F#4/2
- insert_note s1@15/16: + C4/2

## bar 42
- pitch s1@0: G5 -> G2
- chord s1@0: True -> False
- insert_note s1@0: + B3/32 chord
- pitch s1@0: E6 -> G4
- delete_note s1@0: - E4/4
