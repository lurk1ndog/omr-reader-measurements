# Edit list: s1-prelude / cam2 (legato2)

**PROVEN** · 39 edits · merge_bar 2, split_bar 1, insert_note 15, delete_note 1, rest 2, pitch 14, accidental 2, duration 1, move 1

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [43] | pass |
| bar_lengths | FAIL [34, 35, 36, 37, 'count'] | pass |
| note_band | FAIL [35, 36, 37, 42, 'count'] | pass |
| meter_fill | FAIL [34, 35, 36, 37] | pass |

## bar 3
- pitch s1@1/16: D3 -> F3
- accidental s1@1/16: 0 -> 1

## bar 12
- pitch s1@3/8: G3 -> E3
- pitch s1@7/16: F3 -> D3
- accidental s1@7/16: 1 -> 0

## bar 15
- pitch s1@9/16: A2 -> C3
- pitch s1@5/8: B2 -> D3

## bar 16
- pitch s1@5/8: D3 -> F3

## bar 22
- pitch s1@9/16: C3 -> A2
- pitch s1@5/8: D3 -> B2

## bar 26
- pitch s1@1/8: D3 -> B2

## bar 30
- pitch s1@0: E3 -> C3

## bar 31
- pitch s1@0: C3 -> A2

## bar 33
- insert_note s1@11/16: + A3/2
- duration s1@15/16: 4 -> 2

## bar 34
- insert_note s1@1/8: + B3/2
- insert_note s1@9/16: + A3/2
- insert_note s1@3/4: + D4/2

## bar 35
- merge_bar: bar 35 + bar 36
- split_bar: bar 35 at 11/16
- pitch s1@1/16: B3 -> A3
- insert_note s1@3/16: + A3/2
- delete_note s1@3/8: - B3/2
- insert_note s1@5/8: + A3/2
- insert_note s1@11/16: + A3/2
- insert_note s1@3/4: + B3/2
- insert_note s1@13/16: + A3/2
- insert_note s1@15/16: + A3/2

## bar 36
- merge_bar: bar 36 + bar 37
- pitch s1@0: B3 -> A3
- insert_note s1@3/16: + A3/2
- insert_note s1@1/4: + A3/2
- move s1@9/8: 9/8 -> 5/16
- insert_note s1@3/8: + F#3/2
- insert_note s1@5/8: + F#3/2
- insert_note s1@3/4: + G3/2
- rest s1@7/8: - rest/4
- pitch s1@7/8: G3 -> E3
- rest s1@1: - rest/8
