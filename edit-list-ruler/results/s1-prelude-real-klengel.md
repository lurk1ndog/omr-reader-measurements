# Edit list: s1-prelude / real-klengel (audiveris)

**PROVEN** · 52 edits · merge_bar 1, insert_note 34, delete_note 1, rest 1, pitch 5, accidental 3, duration 3, chord 1, move 3

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [43] | pass |
| bar_lengths | FAIL [13, 23, 33, 34, 35, 36, 39, 40, 42, 'count'] | pass |
| note_band | FAIL [34, 35, 39, 40, 41, 42, 'count'] | pass |
| meter_fill | FAIL [13, 23, 33, 34, 35, 36, 39, 40, 42] | pass |

## bar 8
- accidental s1@3/16: 0 -> 1
- accidental s1@11/16: 0 -> 1

## bar 13
- insert_note s1@13/16: + F#3/2

## bar 22
- rest s1@0: - rest/1
- pitch s1@1/4: B3 -> A3

## bar 23
- pitch s1@1/2: B3 -> C4
- duration s1@1/2: 4 -> 2

## bar 27
- pitch s1@1/4: E3 -> G3
- pitch s1@5/16: D3 -> E3

## bar 33
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 34
- insert_note s1@1/16: + A3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@5/16: + A3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 35
- insert_note s1@1/16: + A3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@3/8: + A3/2
- insert_note s1@7/16: + A3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + A3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 36
- insert_note s1@1/16: + A3/2
- delete_note s1@1/4: - F#3/2
- pitch s1@1/4: G3 -> A3
- insert_note s1@5/8: + F#3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + G3/2
- insert_note s1@13/16: + A3/2

## bar 37
- accidental s1@5/8: 0 -> 1

## bar 39
- merge_bar: bar 39 + bar 40
- move s1@1: 1 -> 1/2

## bar 40
- duration s1@1/2: 8 -> 2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + G4/2
- duration s1@13/16: 8 -> 2
- insert_note s1@7/8: + G4/2
- insert_note s1@15/16: + A3/2

## bar 41
- insert_note s1@1/16: + C4/2

## bar 42
- insert_note s1@0: + G2/32
- chord s1@1: False -> True
- move s1@1: 1 -> 0
- move s1@1: 1 -> 0
