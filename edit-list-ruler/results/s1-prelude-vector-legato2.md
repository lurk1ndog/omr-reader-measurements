# Edit list: s1-prelude / vector (legato2)

**PROVEN** · 24 edits · insert_note 6, delete_note 2, pitch 14, accidental 2

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | pass | pass |
| bar_lengths | FAIL [33, 34, 36] | pass |
| note_band | pass | pass |
| meter_fill | FAIL [33, 34, 36] | pass |

## bar 16
- pitch s1@5/8: D3 -> F3

## bar 22
- pitch s1@9/16: C3 -> A2
- pitch s1@5/8: D3 -> B2

## bar 31
- pitch s1@0: C3 -> A2

## bar 32
- pitch s1@7/8: G3 -> E3

## bar 33
- pitch s1@11/16: B3 -> A3
- insert_note s1@15/16: + A3/2

## bar 34
- insert_note s1@3/16: + A3/2
- delete_note s1@3/8: - F#3/2
- pitch s1@3/8: G3 -> D3
- insert_note s1@1/2: + B3/2
- insert_note s1@11/16: + A3/2
- pitch s1@13/16: B3 -> A3

## bar 35
- pitch s1@3/8: B3 -> A3
- pitch s1@1/2: A3 -> B3
- pitch s1@5/8: B3 -> A3

## bar 36
- delete_note s1@1/16: - G3/2
- insert_note s1@3/16: + A3/2
- insert_note s1@3/8: + F#3/2

## bar 38
- pitch s1@15/16: F3 -> D3
- accidental s1@15/16: 1 -> 0

## bar 40
- pitch s1@1/4: B4 -> G4

## bar 41
- pitch s1@0: A4 -> F4
- accidental s1@0: 0 -> 1
