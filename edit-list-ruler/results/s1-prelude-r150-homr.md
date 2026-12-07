# Edit list: s1-prelude / r150 (homr)

**PROVEN** · 90 edits · split_bar 1, insert_note 41, delete_note 1, pitch 38, accidental 5, tie 2, clef 2

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [41] | pass |
| bar_lengths | FAIL [20, 24, 25, 40, 'count'] | pass |
| note_band | FAIL [20, 25, 40, 41, 'count'] | pass |
| meter_fill | FAIL [20, 24, 25, 40] | pass |

## bar 20
- insert_note s1@5/16: + E3/2
- accidental s1@3/8: 0 -> 1
- insert_note s1@7/16: + G3/2
- insert_note s1@1/2: + C#2/2
- insert_note s1@9/16: + A2/2
- insert_note s1@5/8: + E3/2
- insert_note s1@11/16: + F#3/2
- insert_note s1@3/4: + G3/2
- insert_note s1@13/16: + E3/2
- insert_note s1@7/8: + F#3/2
- insert_note s1@15/16: + G3/2

## bar 22
- tie s1@3/8: None -> start
- tie s1@1/2: None -> stop

## bar 24
- accidental s1@5/16: 1 -> 0
- accidental s1@7/16: 1 -> 0
- accidental s1@1/2: 1 -> 0
- insert_note s1@7/8: + B2/2
- insert_note s1@15/16: + C3/2

## bar 25
- pitch s1@0: B3 -> D2
- clef s1@0: treble -> bass
- pitch s1@1/16: E4 -> A2
- pitch s1@1/8: G4 -> D3
- pitch s1@3/16: B4 -> F3
- accidental s1@3/16: 0 -> 1
- pitch s1@1/4: E5 -> A3
- pitch s1@5/16: D5 -> B3
- insert_note s1@3/8: + C4/2
- pitch s1@7/16: A4 -> A3
- insert_note s1@1/2: + B3/2
- pitch s1@9/16: G4 -> G3
- pitch s1@5/8: E4 -> D3
- pitch s1@11/16: F4 -> C3
- insert_note s1@3/4: + B2/2
- pitch s1@13/16: G4 -> G2
- insert_note s1@7/8: + A2/2
- insert_note s1@15/16: + B2/2

## bar 26
- pitch s1@0: B3 -> D2
- pitch s1@1/16: E4 -> G2
- pitch s1@1/8: G4 -> B2
- pitch s1@3/16: B4 -> D3
- pitch s1@1/4: E5 -> G3
- pitch s1@5/16: F5 -> A3
- pitch s1@3/8: G5 -> B3
- pitch s1@7/16: E5 -> G3
- pitch s1@1/2: A5 -> C4
- pitch s1@9/16: G5 -> B3
- pitch s1@5/8: F5 -> A3
- pitch s1@11/16: G5 -> B3
- pitch s1@3/4: G5 -> B3
- pitch s1@13/16: F5 -> A3
- pitch s1@7/8: E5 -> G3
- pitch s1@15/16: F5 -> A3

## bar 40
- pitch s1@0: G5 -> G4
- clef s1@0: treble -> bass
- delete_note s1@0: - E6/2 chord
- pitch s1@1/16: A5 -> A3
- pitch s1@1/8: B5 -> D3
- pitch s1@3/16: A5 -> A3
- pitch s1@1/4: B5 -> G4
- pitch s1@5/16: A5 -> A3
- pitch s1@3/8: D6 -> G4
- pitch s1@7/16: A5 -> A3
- insert_note s1@1/2: + G4/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + G4/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + G4/2
- insert_note s1@15/16: + A3/2

## bar 41
- split_bar: bar 41 at 0
- insert_note s1@0: + F#4/2
- insert_note s1@1/16: + C4/2
- insert_note s1@1/8: + D3/2
- insert_note s1@3/16: + C4/2
- insert_note s1@1/4: + F#4/2
- insert_note s1@5/16: + C4/2
- insert_note s1@3/8: + F#4/2
- insert_note s1@7/16: + C4/2
- insert_note s1@1/2: + F#4/2
- insert_note s1@9/16: + C4/2
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + C4/2
- insert_note s1@3/4: + F#4/2
- insert_note s1@13/16: + C4/2
- insert_note s1@7/8: + F#4/2
- insert_note s1@15/16: + C4/2

## bar 42
- pitch s1@0: E4 -> G2
- pitch s1@0: G5 -> B3
- pitch s1@0: E6 -> G4
