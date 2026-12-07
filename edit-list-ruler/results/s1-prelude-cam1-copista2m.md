# Edit list: s1-prelude / cam1 (copista2m)

**PROVEN** · 79 edits · split_bar 2, insert_note 31, delete_note 24, pitch 7, accidental 4, duration 6, move 5

| bar unit test | raw read | applied read |
|---|---|---|
| bar_count | FAIL [40] | pass |
| bar_lengths | FAIL [19, 20, 21, 22, 'count'] | pass |
| note_band | FAIL [19, 20, 22, 40, 'count'] | pass |
| meter_fill | FAIL [19, 20, 21, 22] | pass |

## bar 11
- accidental s1@7/8: 0 -> 1

## bar 19
- delete_note s1@1/4: - E3/2
- delete_note s1@5/16: - F#3/2
- delete_note s1@1/2: - E3/2
- delete_note s1@1/2: - F#3/2
- delete_note s1@15/16: - E3/2
- move s1@15/16: 15/16 -> 3/4
- delete_note s1@5/4: - F#3/2
- move s1@5/4: 5/4 -> 13/16
- delete_note s1@9/8: - E3/2
- move s1@9/8: 9/8 -> 15/16
- delete_note s1@19/16: - F#3/2

## bar 20
- split_bar: bar 20 at 0
- insert_note s1@0: + C#2/2
- insert_note s1@1/16: + A2/2
- insert_note s1@1/8: + E3/2
- insert_note s1@3/16: + F#3/2
- insert_note s1@1/4: + G3/2
- insert_note s1@5/16: + E3/2
- insert_note s1@3/8: + F#3/2
- insert_note s1@7/16: + G3/2
- insert_note s1@1/2: + C#2/2
- insert_note s1@9/16: + A2/2
- insert_note s1@5/8: + E3/2
- insert_note s1@11/16: + F#3/2
- insert_note s1@3/4: + G3/2
- insert_note s1@13/16: + E3/2
- insert_note s1@7/8: + F#3/2
- insert_note s1@15/16: + G3/2

## bar 21
- accidental s1@0: 1 -> 0
- pitch s1@1/8: E3 -> D3
- pitch s1@3/16: F3 -> E3
- accidental s1@3/16: 1 -> 0
- duration s1@3/16: 4/3 -> 2
- delete_note s1@5/16: - A3/4/3
- pitch s1@5/16: G3 -> D3
- duration s1@5/16: 4/3 -> 2
- delete_note s1@7/16: - C#4/2
- pitch s1@1/2: D4 -> C2
- pitch s1@9/16: G3 -> A2
- pitch s1@5/8: D4 -> D3
- delete_note s1@11/16: - C#2/2
- delete_note s1@11/16: - A2/2
- pitch s1@13/16: G3 -> D3
- delete_note s1@9/8: - E3/2
- delete_note s1@9/8: - F#3/2
- delete_note s1@11/8: - G3/2
- move s1@21/16: 21/16 -> 15/16
- delete_note s1@19/16: - G3/2

## bar 22
- split_bar: bar 22 at 0
- insert_note s1@0: + C2/2
- insert_note s1@1/16: + A2/2
- insert_note s1@1/8: + D3/2
- insert_note s1@3/16: + F#3/2
- insert_note s1@1/4: + A3/2
- insert_note s1@5/16: + C#4/2
- insert_note s1@3/8: + D4/4 tie=start
- insert_note s1@1/2: + D4/2 tie=stop
- insert_note s1@9/16: + A2/2
- insert_note s1@5/8: + B2/2
- insert_note s1@11/16: + C3/2
- insert_note s1@3/4: + D3/2
- insert_note s1@13/16: + E3/2
- insert_note s1@7/8: + F#3/2
- insert_note s1@15/16: + G3/2

## bar 23
- delete_note s1@0: - C2/2
- delete_note s1@1/8: - A2/2
- delete_note s1@9/16: - C2/2
- delete_note s1@5/8: - A2/2

## bar 24
- duration s1@0: 4/3 -> 2
- delete_note s1@1/16: - C2/4/3
- duration s1@1/16: 4/3 -> 2
- delete_note s1@1/8: - A2/4/3
- duration s1@1/8: 4/3 -> 2
- duration s1@3/16: 4/3 -> 2
- accidental s1@1/4: -1 -> 0
- delete_note s1@9/16: - A2/2
- delete_note s1@13/16: - B2/2
- move s1@13/16: 13/16 -> 11/16
