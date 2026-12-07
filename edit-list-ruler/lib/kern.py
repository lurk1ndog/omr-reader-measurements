"""**kern (Humdrum) text -> the edit model of lib/edits.py.

Written for the step 1 baselines (Transcoda emits **kern, SMT emits bekern,
which joins back into **kern lines). Covers what a reader's output needs:
spines, barlines, clef / key / time interpretations, notes with duration,
dots, tuplet durations, accidentals, chords, rests, ties, grace notes, beams
and slurs (ignored). Spine splits (*^ / *v) are read as voices; since step 1
positions are one stream, voices are laid out in time order and anything
that overlaps shows up as edits against the reader. That is a model limit
(step 1b), stated in EDITS.md, not hidden.
"""
from __future__ import annotations

import re
from fractions import Fraction

CLEFS = {'F4': 'bass', 'G2': 'treble', 'C4': 'tenor', 'C3': 'alto', 'C1': 'soprano', 'C2': 'mezzosoprano',
         'C5': 'baritone', 'F3': 'varbaritone', 'F5': 'subbass', 'G1': 'french', 'Gv2': 'treble_8', 'Fv4': 'bass_8',
         'G^2': 'treble^8', 'F^4': 'bass^8'}

NOTE_RE = re.compile(r'(?P<dur>\d+)(?P<dots>\.*)|(?P<pitch>[a-gA-G]+)(?P<acc>[#\-n]*)|(?P<rest>r)|(?P<tie>[\[\]_])|(?P<grace>[qQ])|.')


def parse_token(tok, clef):
    """One kern note or rest token -> an event, or None for things that are
    not notes (e.g. a lone slur)."""
    dur = None
    dots = 0
    pitch = None
    acc = ''
    rest = False
    tie_start = tie_stop = False
    grace = False
    for m in NOTE_RE.finditer(tok):
        if m.group('dur'):
            dur = int(m.group('dur')); dots = len(m.group('dots') or '')
        elif m.group('pitch'):
            pitch = m.group('pitch'); acc = m.group('acc') or ''
        elif m.group('rest'):
            rest = True
        elif m.group('tie'):
            t = m.group('tie')
            if t == '[':
                tie_start = True
            elif t == ']':
                tie_stop = True
            else:
                tie_start = tie_stop = True
        elif m.group('grace'):
            grace = True
    if pitch is None and not rest:
        return None
    if dur is None or dur == 0:
        units = Fraction(0) if grace else Fraction(8)   # a grace note has no length; an unlabeled note is called a quarter
    else:
        units = Fraction(32, dur)
        if dots == 1:
            units *= Fraction(3, 2)
        elif dots >= 2:
            units *= Fraction(7, 4)
    e = dict(rest=rest, grace=grace, units=units, chord=False, clef=clef, voice='-', id=None,
             tie=('both' if tie_start and tie_stop else 'start' if tie_start else 'stop' if tie_stop else None))
    if rest:
        e.update(step=None, alter=None, octave=None)
    else:
        letter = pitch[0]
        if letter.islower():
            octave = 3 + len(pitch)          # c = C4, cc = C5
        else:
            octave = 4 - len(pitch)          # C = C3, CC = C2
        alter = acc.count('#') - acc.count('-')
        e.update(step=letter.upper(), alter=alter, octave=octave)
    return e


def parse(text):
    """kern text (one or more spines) -> model {'bars': [...]}. Bars are cut
    at barline records; content before the first barline is a pickup bar
    only if it holds notes."""
    lines = [ln.rstrip('\n') for ln in text.splitlines()]
    bars = []
    cur = dict(number=1, key=None, time=None, events=[])
    clef = [None]
    key = None
    time = None
    spine_time = [Fraction(0)]
    staff_of = [0]      # top-level spine index each column belongs to
    voice_of = ['-']    # voice id within that spine ('-' when unsplit)
    n_spines = 1
    seen_note = False

    def flush():
        nonlocal cur, spine_time
        if cur['events'] or bars:
            bars.append(cur)
        cur = dict(number=len(bars) + 1, key=key, time=time, events=[])
        spine_time = [Fraction(0)] * max(n_spines, len(clef))

    for ln in lines:
        if not ln or ln.startswith('!'):
            continue
        cells = ln.split('\t')
        if ln.startswith('**'):
            n_spines = len(cells)
            clef = [None] * n_spines
            spine_time = [Fraction(0)] * n_spines
            staff_of = list(range(n_spines)); voice_of = ['-'] * n_spines
            continue
        if ln.startswith('*'):
            # spine manipulators and interpretations
            if any(c == '*^' for c in cells):
                new_clef, new_time, new_staff, new_voice = [], [], [], []
                for i, c in enumerate(cells):
                    st = staff_of[i] if i < len(staff_of) else i
                    new_clef.append(clef[i] if i < len(clef) else None); new_time.append(spine_time[i] if i < len(spine_time) else Fraction(0))
                    new_staff.append(st); new_voice.append('1' if c == '*^' else (voice_of[i] if i < len(voice_of) else '-'))
                    if c == '*^':
                        new_clef.append(clef[i] if i < len(clef) else None); new_time.append(spine_time[i] if i < len(spine_time) else Fraction(0))
                        new_staff.append(st); new_voice.append('2')
                clef, spine_time, staff_of, voice_of, n_spines = new_clef, new_time, new_staff, new_voice, len(new_clef)
                continue
            if any(c == '*v' for c in cells):
                new_clef, new_time, new_staff, new_voice = [], [], [], []
                i = 0
                while i < len(cells):
                    if cells[i] == '*v':
                        j = i
                        while j < len(cells) and cells[j] == '*v':
                            j += 1
                        new_clef.append(clef[i] if i < len(clef) else None)
                        new_time.append(max(spine_time[i:j]) if spine_time[i:j] else Fraction(0))
                        new_staff.append(staff_of[i] if i < len(staff_of) else i); new_voice.append('-')
                        i = j
                    else:
                        new_clef.append(clef[i] if i < len(clef) else None); new_time.append(spine_time[i] if i < len(spine_time) else Fraction(0))
                        new_staff.append(staff_of[i] if i < len(staff_of) else i); new_voice.append(voice_of[i] if i < len(voice_of) else '-')
                        i += 1
                clef, spine_time, staff_of, voice_of, n_spines = new_clef, new_time, new_staff, new_voice, len(new_clef)
                continue
            for i, c in enumerate(cells):
                if i >= len(clef):
                    clef.append(None); spine_time.append(Fraction(0))
                m = re.match(r'\*clef([A-G])(v|\^)?(\d)', c)
                if m:
                    name = m.group(1) + (m.group(2) or '') + m.group(3)
                    clef[i] = CLEFS.get(name, name)
                    continue
                m = re.match(r'\*k\[([^\]]*)\]', c)
                if m and i == 0:
                    acc = m.group(1)
                    key = acc.count('#') - acc.count('-')
                    if cur['key'] is None:
                        cur['key'] = key
                    continue
                m = re.match(r'\*M(\d+)/(\d+)', c)
                if m and i == 0:
                    time = (int(m.group(1)), int(m.group(2)))
                    if cur['time'] is None:
                        cur['time'] = time
            continue
        if cells[0].startswith('='):
            # a barline: close the bar (a leading barline before any note is just the start)
            if seen_note or cur['events']:
                flush()
            continue
        # a data record: one cell per spine, in time order within the line
        row = []
        for i, c in enumerate(cells):
            while i >= len(clef):
                clef.append(clef[-1] if clef else None)
            while i >= len(spine_time):
                spine_time.append(Fraction(0))
            while i >= len(staff_of):
                staff_of.append(len(staff_of)); voice_of.append('-')
            if c == '.' or c == '':
                continue
            toks = c.split(' ')
            first = True
            cell_pos = spine_time[i]
            for tok in toks:
                e = parse_token(tok, clef[i])
                if e is None:
                    continue
                e['voice'] = voice_of[i] if i < len(voice_of) else '-'
                e['_spine'] = staff_of[i] if i < len(staff_of) else i
                e['chord'] = not first
                e['_pos'] = cell_pos
                row.append(e)
                if first and not e['grace']:
                    spine_time[i] += e['units'] / 32
                first = False
        if row:
            seen_note = True
            cur['events'].extend(row)
    if cur['events']:
        bars.append(cur)
    # staves: kern spines run left (lowest staff) to right (highest); each
    # top-level spine is a staff, a split spine's children are voices of it
    for bar in bars:
        for e in bar['events']:
            e['pos'] = e.pop('_pos', Fraction(0))
            sp = e.pop('_spine', 0)
            e['staff'] = sp
    maxsp = max((e['staff'] for b in bars for e in b['events']), default=0)
    for bar in bars:
        for e in bar['events']:
            e['staff'] = maxsp - e['staff'] + 1
    for i, bar in enumerate(bars):
        bar['number'] = i + 1
    return dict(bars=bars)


def bekern_to_kern(tokens):
    """SMT output tokens -> kern text (its README's own joining rule)."""
    return ''.join(tokens).replace('<b>', '\n').replace('<s>', ' ').replace('<t>', '\t')


def to_kern(model):
    """Single-spine kern text from a single-staff model (round-trip tests).
    Clef / key / time are written when they change. Events are written in
    position order; a model with gaps or voices is not representable here."""
    out = ['**kern']
    clef = None
    for bi, bar in enumerate(model['bars']):
        if bi > 0:
            out.append(f'={bi + 1}')
        if bar.get('time') and (bi == 0 or model['bars'][bi - 1].get('time') != bar['time']):
            out.append(f"*M{bar['time'][0]}/{bar['time'][1]}")
        cells = []
        for e in sorted(bar['events'], key=lambda e: (e['pos'], e['chord'])):
            if e['clef'] != clef and e['clef']:
                if cells:
                    out.append(' '.join(cells)); cells = []
                inv = {v: k for k, v in CLEFS.items()}
                out.append(f"*clef{inv.get(e['clef'], e['clef'])}")
                clef = e['clef']
            u = e['units']
            if e['grace']:
                dur = 'q'
            else:
                for dots, mult in ((0, Fraction(1)), (1, Fraction(3, 2)), (2, Fraction(7, 4))):
                    base = u / mult
                    if base and (Fraction(32) / base).denominator == 1:
                        dur = str(int(Fraction(32) / base)) + '.' * dots
                        break
                else:
                    dur = str(Fraction(32) / u)
            if e['rest']:
                tok = dur + 'r'
            else:
                o = e['octave']
                letter = e['step'].lower() * (o - 3) if o >= 4 else e['step'].upper() * (4 - o)
                acc = '#' * e['alter'] if e['alter'] > 0 else '-' * (-e['alter'])
                tok = dur + letter + acc
            if e['tie'] in ('start', 'both'):
                tok = '[' + tok if e['tie'] == 'start' else tok + '_'
            if e['tie'] == 'stop':
                tok = tok + ']'
            if e['chord'] and cells:
                cells[-1] += ' ' + tok
            else:
                cells.append(tok)
        out.extend(cells)
    out.append('*-')
    return '\n'.join(out) + '\n'
