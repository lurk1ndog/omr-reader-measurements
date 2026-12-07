"""Step 1 + 1b tests. Run: ../.venv/bin/python -I tests/test_edits.py
Plain asserts, no pytest. Every path the proof touches: the empty-list case,
apply on an already-correct read, one synthetic corruption per edit kind on
the cello key AND on the two-staff piano key, the converters, and every
cached Prélude read under every condition and reader."""
import copy
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

WB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WB / 'lib'))
import edits as E  # noqa: E402
import bartests as B  # noqa: E402
import kern as K  # noqa: E402
import musicxml as MX  # noqa: E402

CELLO = E.load_truth(json.loads((WB / 'keys/s1-prelude.json').read_text()))
PIANO_PATH = WB / 'keys/wtc1-prelude1.json'
PIANO = E.load_truth(json.loads(PIANO_PATH.read_text())) if PIANO_PATH.exists() else None
RESULTS = []


def check(name, cond, info=''):
    RESULTS.append((name, bool(cond), info))
    print(('PASS ' if cond else 'FAIL ') + name + (f'  {info}' if info else ''))


def as_read(truth):
    m = copy.deepcopy(truth)
    nid = 0
    for bar in m['bars']:
        for e in bar['events']:
            e['id'] = nid; nid += 1
    return m


def ev(m, bar, staff, pos, step=None):
    """One event of a model by bar (1-based), staff, position and optional step."""
    for e in m['bars'][bar - 1]['events']:
        if e['staff'] == staff and e['pos'] == Fraction(pos) and (step is None or e['step'] == step):
            return e
    raise KeyError((bar, staff, pos, step))


def stream(m, bar, staff, voice=None):
    return sorted((e for e in m['bars'][bar - 1]['events'] if e['staff'] == staff and (voice is None or e['voice'] == voice)), key=lambda e: (e['pos'], e['chord']))


def run_case(label, truth, fn, expect_kinds, max_edits=None):
    m = as_read(truth)
    fn(m)
    eds, applied, d = E.prove(m, truth)
    h = E.histogram(eds)
    ok = d == [] and all(h.get(k, 0) >= 1 for k in expect_kinds) and (max_edits is None or len(eds) <= max_edits)
    check(f'{label}: proven, histogram {h}', ok, '' if ok else f'diff {d[:3]}')


# ---------------------------------------------------------------------------
# 1. identity, empty list, apply on a correct read
for name, T in (('cello', CELLO), ('piano', PIANO)):
    if T is None:
        continue
    R0 = as_read(T)
    check(f'{name}: diff(key, key) is empty', E.diff(R0, T) == [], str(E.diff(R0, T)[:2]))
    check(f'{name}: emit(key, key) is the empty list', E.emit(R0, T) == [])
    check(f'{name}: apply(key, []) leaves it identical', E.diff(E.apply(R0, []), T) == [])
    bt = B.run_all(R0, T)
    check(f'{name}: bar tests all pass on the key', all(v['pass'] for v in bt.values()), str({k: v['failing'][:3] for k, v in bt.items() if not v['pass']}))

# ---------------------------------------------------------------------------
# 2. one corruption per kind, cello (single staff) — each must be found, applied and proven, ONE edit where one is due


def shift_after(m, bar, staff, pos, delta, voice='-'):
    for e in m['bars'][bar - 1]['events']:
        if e['staff'] == staff and e['voice'] == voice and e['pos'] > Fraction(pos):
            e['pos'] += delta


def c_pitch(m): ev(m, 5, 1, '3/16')['step'] = 'C'
def c_octave(m): ev(m, 5, 1, '3/16')['octave'] += 1
def c_acc(m):
    e = ev(m, 3, 1, '1/16'); e['alter'] = 0 if e['alter'] else 1
def c_dur(m):   # the reader read an eighth for a 16th: everything after it in the stream is late
    e = ev(m, 7, 1, '0'); e['units'] = Fraction(4); shift_after(m, 7, 1, '0', Fraction(1, 16))
def c_missing(m):  # the reader dropped a note: everything after it is early
    e = ev(m, 8, 1, '5/16'); m['bars'][7]['events'].remove(e); shift_after(m, 8, 1, '5/16', Fraction(-1, 16))
def c_extra(m):    # the reader invented a note
    shift_after(m, 8, 1, '4/16', Fraction(1, 16))
    m['bars'][7]['events'].append(dict(rest=False, grace=False, step='E', alter=0, octave=3, units=Fraction(2), chord=False, tie=None, clef='bass', voice='-', staff=1, pos=Fraction(5, 16), id=9001))
def c_rest_extra(m):
    shift_after(m, 10, 1, '-1', Fraction(1, 16))
    m['bars'][9]['events'].append(dict(rest=True, grace=False, step=None, alter=None, octave=None, units=Fraction(2), chord=False, tie=None, clef='bass', voice='-', staff=1, pos=Fraction(0), id=9002))
def c_tie(m): ev(m, 22, 1, '3/8')['tie'] = None; ev(m, 22, 1, '1/2')['tie'] = None
def c_chord(m):  # the reader put the chord's top note a 16th later as its own note
    e = ev(m, 42, 1, '0', 'G'); e2 = [x for x in m['bars'][41]['events'] if x['octave'] == 4][0]; e2['chord'] = False; e2['pos'] = Fraction(1, 16)
def c_grace(m): ev(m, 4, 1, '1/8')['grace'] = True
def c_clef(m):
    for bar in m['bars'][30:]:
        for e in bar['events']:
            e['clef'] = 'tenor'
def c_merge(m):  # dropped barline: bars 11 and 12 read as one
    L = E.content_length(m['bars'][10])
    for e in m['bars'][11]['events']:
        e['pos'] += L
    m['bars'][10]['events'] += m['bars'][11]['events']; del m['bars'][11]
def c_split(m):  # phantom barline in the middle of bar 15
    evs = m['bars'][14]['events']; keep = [e for e in evs if e['pos'] < Fraction(7, 16)]; move = [e for e in evs if e['pos'] >= Fraction(7, 16)]
    for e in move:
        e['pos'] -= Fraction(7, 16)
    m['bars'][14]['events'] = keep; m['bars'].insert(15, dict(number=16, key=None, time=None, events=move))
def c_dropped_bar(m): del m['bars'][20]
def c_phantom_bar(m): m['bars'].insert(5, dict(number=6, key=None, time=None, events=[]))
def c_page2_gone(m):
    for bar in m['bars'][26:]:
        bar['events'] = [e for e in bar['events'] if e['pos'] < Fraction(1, 8)]
def c_tail_gone(m): del m['bars'][30:]
def c_timesig(m): m['bars'][12]['time'] = (2, 4)
def c_move(m):   # the last four notes of a bar sit a 32nd late with no duration to blame: the residue kind
    for e in m['bars'][8]['events']:
        if e['pos'] >= Fraction(3, 4):
            e['pos'] += Fraction(1, 32)


run_case('cello pitch (step)', CELLO, c_pitch, ['pitch'], 1)
run_case('cello pitch (octave)', CELLO, c_octave, ['pitch'], 1)
run_case('cello accidental', CELLO, c_acc, ['accidental'], 1)
run_case('cello duration shifts the stream (one edit)', CELLO, c_dur, ['duration'], 1)
run_case('cello insert_note (dropped note, stream early)', CELLO, c_missing, ['insert_note'], 1)
run_case('cello delete_note (invented note)', CELLO, c_extra, ['delete_note'], 1)
run_case('cello rest (invented rest)', CELLO, c_rest_extra, ['rest'], 1)
run_case('cello tie', CELLO, c_tie, ['tie'], 2)
run_case('cello chord', CELLO, c_chord, ['chord'], 3)
run_case('cello grace', CELLO, c_grace, ['grace'], 1)
run_case('cello clef', CELLO, c_clef, ['clef'], 1)
run_case('cello dropped barline -> split_bar', CELLO, c_merge, ['split_bar'], 1)
run_case('cello phantom barline -> merge_bar', CELLO, c_split, ['merge_bar'], 1)
run_case('cello dropped bar', CELLO, c_dropped_bar, ['split_bar', 'insert_note'])
run_case('cello phantom empty bar', CELLO, c_phantom_bar, ['merge_bar'], 1)
run_case('cello page 2 mostly gone', CELLO, c_page2_gone, ['insert_note'])
run_case('cello read ends early', CELLO, c_tail_gone, ['split_bar', 'insert_note'])
run_case('cello time_signature (2/4 declared in a 4/4 bar)', CELLO, c_timesig, ['time_signature'], 1)
run_case('cello move (residue kind, one move shifts the rest)', CELLO, c_move, ['move'], 1)

# ---------------------------------------------------------------------------
# 3. the same on the two-staff piano key: staff addressing, lower-staff edits, a whole staff missing
if PIANO is not None:
    def p_pitch_lower(m): s = [e for e in stream(m, 3, 2) if not e['rest']]; s[0]['step'] = 'A' if s[0]['step'] != 'A' else 'B'
    def p_dur_upper(m):
        s = [e for e in stream(m, 2, 1) if not e['rest'] and not e['chord']]
        e = s[1]; e['units'] = e['units'] * 2; shift_after(m, 2, 1, e['pos'], e['units'] / 64, voice=e['voice'])
    def p_missing_lower(m):
        s = [e for e in stream(m, 4, 2) if not e['rest'] and not e['chord']]
        e = s[0]; m['bars'][3]['events'].remove(e); shift_after(m, 4, 2, e['pos'], -(e['units'] / 32), voice=e['voice'])
    def p_staff2_gone(m):
        for bar in m['bars'][10:14]:
            bar['events'] = [e for e in bar['events'] if e['staff'] != 2]
    def p_staves_swapped(m):
        for bar in m['bars'][20:22]:
            for e in bar['events']:
                e['staff'] = 3 - e['staff']
    def p_merge(m):
        L = E.content_length(m['bars'][5])
        for e in m['bars'][6]['events']:
            e['pos'] += L
        m['bars'][5]['events'] += m['bars'][6]['events']; del m['bars'][6]
    run_case('piano pitch on the lower staff', PIANO, p_pitch_lower, ['pitch'], 1)
    run_case('piano duration on the upper staff shifts only that stream', PIANO, p_dur_upper, ['duration'], 1)
    run_case('piano dropped note on the lower staff', PIANO, p_missing_lower, ['insert_note'], 1)
    run_case('piano lower staff missing for four bars', PIANO, p_staff2_gone, ['insert_note'])
    run_case('piano staves swapped for two bars', PIANO, p_staves_swapped, ['insert_note', 'delete_note'])
    run_case('piano dropped barline (both staves) -> split_bar', PIANO, p_merge, ['split_bar'], 1)

# ---------------------------------------------------------------------------
# 4. bar unit tests catch each structural corruption on the raw side
for name, fn, test in [('merge', c_merge, 'bar_count'), ('split', c_split, 'bar_count'), ('dur', c_dur, 'bar_lengths'), ('missing', c_missing, 'bar_lengths'), ('page2', c_page2_gone, 'note_band'), ('dur', c_dur, 'meter_fill')]:
    m = as_read(CELLO); fn(m)
    bt = B.run_all(m, CELLO)
    check(f'bar test {test} catches {name}', not bt[test]['pass'])

# ---------------------------------------------------------------------------
# 5. converters
txt = K.to_kern(CELLO)
check('kern: key -> kern -> model is identical', E.diff(K.parse(txt), CELLO) == [], str(E.diff(K.parse(txt), CELLO)[:2]))
sample = "**kern\n*clefF4\n*k[f#]\n*M4/4\n=1\n16G\n16d\n8.b\n32a\n12c 12e 12g\n12d\n12f\n4r\nqa\n[2b\n=2\n2b]\n==\n*-\n"
m2 = K.parse(sample)
b1 = sorted(m2['bars'][0]['events'], key=lambda e: (e['pos'], e['chord']))
check('kern: bars cut at barlines', len(m2['bars']) == 2)
check('kern: pitch, octave (G3 d4 b4 a4)', [(e['step'], e['octave']) for e in b1[:4]] == [('G', 3), ('D', 4), ('B', 4), ('A', 4)])
check('kern: dotted and 32nd durations', [str(e['units']) for e in b1[:4]] == ['2', '2', '6', '1'])
check('kern: triplet chord at one position', [(str(e['units']), e['chord'], str(e['pos'])) for e in b1[4:7]] == [('8/3', False, '11/32'), ('8/3', True, '11/32'), ('8/3', True, '11/32')])
check('kern: rest, grace, tie start / stop', b1[9]['rest'] and b1[10]['grace'] and b1[11]['tie'] == 'start' and m2['bars'][1]['events'][0]['tie'] == 'stop')
check('kern: clef, key, time read', b1[0]['clef'] == 'bass' and m2['bars'][0]['key'] == 1 and m2['bars'][0]['time'] == (4, 4))
two = "**kern\t**kern\n*clefF4\t*clefG2\n=1\t=1\n4C\t4e\n4D\t4f\n==\t==\n*-\t*-\n"
m3 = K.parse(two)
check('kern: two spines are two staves, left spine is the lower staff', sorted((e['staff'], str(e['pos']), e['step']) for e in m3['bars'][0]['events']) == [(1, '0', 'E'), (1, '1/4', 'F'), (2, '0', 'C'), (2, '1/4', 'D')])
d = WB / 'reads/s1-prelude/r300/audiveris'
if (d / 'movements/0.mxl').exists():
    r = MX.load(d / 'movements/0.mxl')
    check('musicxml: Audiveris MXL of the Prélude loads with ties and 42 bars', len(r['bars']) == 42 and any(e['tie'] for b in r['bars'] for e in b['events']))

# ---------------------------------------------------------------------------
# 6. every cached Prélude read, every reader
for cd in sorted((WB / 'reads/s1-prelude').iterdir()):
    c = cd.name
    for rd in sorted(cd.iterdir()):
        reader = rd.name
        bars = []
        for mp in sorted((rd / 'movements').glob('*.mxl'), key=lambda p: int(p.stem)) + sorted((rd / 'pages').glob('*.musicxml'), key=lambda p: int(p.stem)):
            bars += MX.load(mp)['bars']
        for kp in sorted((rd / 'pages').glob('*.kern'), key=lambda p: int(p.stem)):
            bars += K.parse(kp.read_text())['bars']
        for i, b in enumerate(bars):
            b['number'] = i + 1
        read = dict(bars=bars)
        eds, applied, dd = E.prove(read, CELLO)
        check(f'prelude/{c}/{reader}: PROVEN ({len(eds)} edits)', dd == [], '' if dd == [] else str(dd[:2]))
        bt = B.run_all(applied, CELLO)
        check(f'prelude/{c}/{reader}: bar tests pass on the applied read', all(v['pass'] for v in bt.values()), str({k: v['failing'][:3] for k, v in bt.items() if not v['pass']}))
        check(f'prelude/{c}/{reader}: emit on the applied read is empty', E.emit(applied, CELLO) == [])

n_fail = sum(1 for _, ok, _ in RESULTS if not ok)
print(f'\n{len(RESULTS) - n_fail} passed, {n_fail} failed')
sys.exit(1 if n_fail else 0)
