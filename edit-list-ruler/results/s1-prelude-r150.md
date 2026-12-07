# Edit list: s1-prelude / r150 (audiveris)

**PROVEN** · 65 edits · split_bar 3, insert_note 60, delete_note 1, pitch 1

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [39] | pass |
| bar_lengths | FAIL [33, 34, 35, 36, 'count'] | pass |
| note_band | FAIL [34, 35, 'count'] | pass |
| meter_fill | FAIL [33, 34, 35, 36] | pass |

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

## bar 39
- split_bar: bar 39 at 1

## bar 40
- split_bar: bar 40 at 1
- insert_note s1@0: + G4/2
- insert_note s1@1/16: + A3/2
- insert_note s1@1/8: + D3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@1/4: + G4/2
- insert_note s1@5/16: + A3/2
- insert_note s1@3/8: + G4/2
- insert_note s1@7/16: + A3/2
- insert_note s1@1/2: + G4/2
- insert_note s1@9/16: + A3/2
- insert_note s1@5/8: + D3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + G4/2
- insert_note s1@13/16: + A3/2
- insert_note s1@7/8: + G4/2
- insert_note s1@15/16: + A3/2

## bar 41
- split_bar: bar 41 at 1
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
- insert_note s1@0: + G2/32
- insert_note s1@0: + B3/32 chord
- insert_note s1@0: + G4/32 chord
