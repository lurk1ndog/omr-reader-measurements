"""Edit lists: the exact, ordered, applicable list of edits that turns a read
into its answer key, proven by applying the list and re-diffing to nothing.

Step 1 (Sat 2026-10-24) and step 1b (same day, evening): staves, voices and
systems. The vocabulary is in EDITS.md.

The model
  A read is {'bars': [bar, ...]}; a bar is {'number', 'key', 'time', 'events'};
  an event is a dict with
    rest   bool            grace  bool
    step   'A'..'G'        alter  int        octave  int     (notes only)
    units  Fraction        (32 = whole, 8 = quarter, 2 = 16th, as score.py)
    pos    Fraction        bar-relative position in whole notes, EXPLICIT
    staff  int             1-based, top to bottom within the system
    voice  str             the reader's or the key's voice id ('-' if none);
                           used only to decide which later events an edit shifts
    chord  bool            (shares an earlier event's position)
    tie    None | 'start' | 'stop' | 'both'
    clef   'bass' | 'tenor' | 'treble' | 'alto' | 'treble-7' ...  (clef in force)
    id     any             (read events only; survives every edit)

  Step 1 derived positions from durations in one stream. Step 1b stores
  them: every loader computes positions from its own format's timing
  (the LilyPond listener, MusicXML durations with backup, kern spines),
  and `apply` keeps a stream consistent: an insert, delete or duration
  edit shifts every later event in the same (staff, voice) of that bar by
  the change, so a wrong duration that moves ten later notes is one edit,
  as a person would count it. A `move` edit exists for the residue a
  stream rule cannot explain; it is reported like any other kind.

The proof
  diff(applied, truth) compares, bar by bar, the multiset of visible events
  (staff, pos, rest, grace, step, alter, octave, units, tie, clef) and the
  bar count. Voice is not compared (stem direction is engraving). Key
  signature is not compared (the key records none); the time signature is
  compared at the ratio level through `time_signature` edits. An empty
  diff is the only definition of PROVEN.
"""
from __future__ import annotations

import copy
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score as S  # noqa: E402

KINDS = ['merge_bar', 'split_bar', 'insert_note', 'delete_note', 'rest', 'pitch', 'accidental',
         'duration', 'tie', 'chord', 'grace', 'clef', 'move', 'key_signature', 'time_signature']

WHOLE = Fraction(32)   # score.py units per whole note; positions are fractions of a whole
EPS = Fraction(1, 10 ** 9)

# clef names as the truth listener writes them (corpus.clef_name)
CLEF_CANON = {'treble_8': 'treble-7', 'bass_8': 'bass-7', 'treble^8': 'treble+7', 'bass^8': 'bass+7'}


def canon_clef(c):
    return CLEF_CANON.get(c, c)


# ----------------------------------------------------------------------------
# loading

def _fr(x):
    return x if isinstance(x, Fraction) else Fraction(str(x))


def load_truth(truth):
    """truth.json -> model bars. Positions are the listener's explicit ones."""
    bars = []
    for m in truth['measures']:
        evs = []
        for n in m['notes']:
            e = dict(rest=bool(n['rest']), grace=bool(n['grace']), units=_fr(n['units']), chord=bool(n.get('chord', False)),
                     tie=n.get('tie'), clef=canon_clef(n.get('clef')), voice=str(n.get('voice', '-')), staff=int(n.get('staff', 1)),
                     pos=_fr(n['pos']), id=None)
            if not e['rest']:
                e.update(step=n['step'], alter=int(n['alter']), octave=int(n['octave']))
            else:
                e.update(step=None, alter=None, octave=None)
            evs.append(e)
        bars.append(dict(number=m['number'], key=None, time=None, events=evs))
    return sort_bars(dict(bars=bars))


def sort_key(e):
    return (e['staff'], e['pos'], 0 if e['rest'] else 1, e.get('octave') or 0, S.STEP_IDX.get(e.get('step') or 'C', 0), e.get('alter') or 0)


def sort_bars(model):
    for bar in model['bars']:
        bar['events'].sort(key=sort_key)
    return model


def end_of(e):
    return e['pos'] + (Fraction(0) if e['grace'] else e['units'] / WHOLE)


def content_length(bar):
    ends = [end_of(e) for e in bar['events']]
    return max(ends) if ends else Fraction(0)


def bar_length(bar):
    """Where the bar ends: its declared meter if it has one, else max(pos + units)."""
    if bar.get('time'):
        return Fraction(int(bar['time'][0]), int(bar['time'][1]))
    return content_length(bar)


def modal_meter(truth):
    """The meter the key implies: its most common bar length."""
    from collections import Counter
    c = Counter(content_length(b) for b in truth['bars'])
    return c.most_common(1)[0][0] if c else None


def visible(bar):
    out = [(e['staff'], e['pos'], e['rest'], e['grace'], e['step'], e['alter'], e['octave'], e['units'], e['tie'], e['clef']) for e in bar['events']]
    return sorted(out, key=lambda t: tuple(str(x) for x in t))


def _fmt(t):
    staff, p, rest, grace, step, alter, octave, units, tie, clef = t
    what = 'rest' if rest else f"{step}{'#' if alter == 1 else 'b' if alter == -1 else '' if not alter else f'({alter:+d})'}{octave}"
    return f"s{staff}@{p}:{what}/{units}{' grace' if grace else ''}{' tie=' + tie if tie else ''}{' ' + clef if clef else ''}"


def diff(read, truth):
    """Discrepancies between a read and the key. Empty list == identical."""
    out = []
    rb, tb = read['bars'], truth['bars']
    if len(rb) != len(tb):
        out.append(f"bar count: read {len(rb)} vs truth {len(tb)}")
    for i in range(min(len(rb), len(tb))):
        a, b = visible(rb[i]), visible(tb[i])
        if a == b:
            continue
        ca, cb = list(a), list(b)
        for t in b:
            if t in ca:
                ca.remove(t)
        for t in a:
            if t in cb:
                cb.remove(t)
        out.append(f"bar {i + 1}: missing [{', '.join(_fmt(t) for t in cb)}] extra [{', '.join(_fmt(t) for t in ca)}]")
    return out


# ----------------------------------------------------------------------------
# apply

def _ev_json(e):
    if e is None:
        return None
    d = {k: e[k] for k in ('rest', 'grace', 'step', 'alter', 'octave', 'chord', 'tie', 'clef') if k in e}
    d['units'] = str(e['units'])
    return d


def _ev_from_json(d, staff, pos, voice, clef=None):
    e = dict(rest=bool(d.get('rest')), grace=bool(d.get('grace')), units=_fr(d['units']), chord=bool(d.get('chord')),
             tie=d.get('tie'), clef=canon_clef(d.get('clef') or clef), voice=voice, staff=staff, pos=_fr(pos), id=None,
             step=d.get('step'), alter=d.get('alter'), octave=d.get('octave'))
    if e['rest']:
        e.update(step=None, alter=None, octave=None)
    return e


def _find(bar, ed):
    """The event an edit addresses: same staff and position, and the identity
    in `match` (or in `from` for delete / pitch edits): rest, or step + octave."""
    mm = ed.get('match')
    if mm is None:
        frm = ed.get('from')
        if isinstance(frm, dict) and ('step' in frm or 'rest' in frm):
            mm = dict(rest=bool(frm.get('rest')), step=frm.get('step'), octave=frm.get('octave'))
    pos = _fr(ed['pos'])
    hits = []
    for e in sorted(bar['events'], key=sort_key):
        if e['staff'] != ed['staff'] or e['pos'] != pos:
            continue
        if mm is not None:
            if e['rest'] != bool(mm.get('rest')):
                continue
            if not e['rest'] and (e['step'] != mm.get('step') or e['octave'] != int(mm.get('octave'))):
                continue
        hits.append(e)
    k = int(ed.get('ordinal', 0) or 0)
    if k < len(hits):
        return hits[k]   # twins (a reader's duplicate notes) are told apart by ordinal
    raise KeyError(f"no event at bar {ed['bar']} staff {ed['staff']} pos {ed['pos']} for {ed['kind']}")


def _shift(bar, staff, voice, after_pos, delta, exclude=None):
    """Move every event in (staff, voice) with pos > after_pos by delta."""
    if delta == 0:
        return
    for e in bar['events']:
        if e is exclude or e['staff'] != staff or e['voice'] != voice:
            continue
        if e['pos'] > after_pos:
            e['pos'] += delta


def _voice_at(bar, staff, pos):
    """The voice of the stream an insert joins: the latest event in the staff
    at or before pos, else the first after, else '-'."""
    before = [e for e in bar['events'] if e['staff'] == staff and e['pos'] <= pos]
    if before:
        return max(before, key=lambda e: e['pos'])['voice']
    after = [e for e in bar['events'] if e['staff'] == staff]
    return min(after, key=lambda e: e['pos'])['voice'] if after else '-'


def _clef_at(bars, b, staff, pos):
    cands = [e for e in bars[b]['events'] if e['staff'] == staff and e['pos'] <= pos]
    if cands:
        return max(cands, key=lambda e: e['pos'])['clef']
    for j in range(b - 1, -1, -1):
        cs = [e for e in bars[j]['events'] if e['staff'] == staff]
        if cs:
            return max(cs, key=lambda e: e['pos'])['clef']
    for j in range(b, len(bars)):
        cs = [e for e in bars[j]['events'] if e['staff'] == staff]
        if cs:
            return min(cs, key=lambda e: e['pos'])['clef']
    return None


def apply_edit(model, ed):
    """One edit, in place. `bar` is 1-based, as the model stands when the edit applies."""
    bars = model['bars']
    k = ed['kind']
    if k not in KINDS:
        raise ValueError(f"unknown edit kind {k}")
    b = ed['bar'] - 1
    if k == 'merge_bar':
        if b + 1 >= len(bars):
            raise IndexError(f"merge_bar: no bar after {ed['bar']}")
        off = _fr(ed['offset']) if ed.get('offset') is not None else bar_length(bars[b])
        for e in bars[b + 1]['events']:
            e['pos'] += off
        bars[b]['events'].extend(bars[b + 1]['events'])
        if bars[b].get('time') is None:
            bars[b]['time'] = bars[b + 1].get('time')
        del bars[b + 1]
        for j in range(b + 1, len(bars)):
            bars[j]['number'] = j + 1
        bars[b]['events'].sort(key=sort_key)
        return
    if k == 'split_bar':
        at = _fr(ed['at'])
        src = bars[b]
        keep, move = [], []
        for e in src['events']:
            (move if e['pos'] >= at else keep).append(e)
        for e in move:
            e['pos'] -= at
        src['events'] = keep
        bars.insert(b + 1, dict(number=b + 2, key=src.get('key'), time=src.get('time'), events=move))
        for j in range(b + 1, len(bars)):
            bars[j]['number'] = j + 1
        return
    if k == 'key_signature':
        bars[b]['key'] = ed['to']
        return
    if k == 'time_signature':
        bars[b]['time'] = tuple(ed['to']) if ed['to'] else None
        return
    bar = bars[b]
    if k in ('insert_note', 'rest') and ed.get('to') is not None and ed.get('from') is None:
        staff, pos = int(ed['staff']), _fr(ed['pos'])
        voice = _voice_at(bar, staff, pos)
        e = _ev_from_json(ed['to'], staff, pos, voice, clef=_clef_at(bars, b, staff, pos))
        if k == 'insert_note' and e['rest']:
            raise ValueError('insert_note with a rest; use kind rest')
        shift = ed.get('shift', not e['chord'] and not e['grace'])
        if shift:
            _shift(bar, staff, voice, pos - EPS, e['units'] / WHOLE)   # everything at or after pos moves on
        bar['events'].append(e)
        bar['events'].sort(key=sort_key)
        return
    e = _find(bar, ed)
    if k in ('delete_note', 'rest') and ed.get('to') is None:
        bar['events'].remove(e)
        if ed.get('shift', not e['chord'] and not e['grace']):
            _shift(bar, e['staff'], e['voice'], e['pos'], -(e['units'] / WHOLE))
        return
    if k == 'pitch':
        e['step'] = ed['to']['step']; e['octave'] = int(ed['to']['octave'])
    elif k == 'accidental':
        e['alter'] = int(ed['to'])
    elif k == 'duration':
        new = _fr(ed['to'])
        if ed.get('shift', not e['chord'] and not e['grace']):
            _shift(bar, e['staff'], e['voice'], e['pos'], (new - e['units']) / WHOLE, exclude=e)
        e['units'] = new
    elif k == 'tie':
        e['tie'] = ed['to']
    elif k == 'chord':
        e['chord'] = bool(ed['to'])
    elif k == 'grace':
        e['grace'] = bool(ed['to'])
    elif k == 'move':
        new = _fr(ed['to'])
        if ed.get('shift', not e['chord'] and not e['grace']):
            _shift(bar, e['staff'], e['voice'], e['pos'], new - e['pos'], exclude=e)
        e['pos'] = new
    elif k == 'clef':
        frm, to = canon_clef(ed['from']), canon_clef(ed['to'])
        started = False
        for j in range(b, len(bars)):
            for x in sorted((x for x in bars[j]['events'] if x['staff'] == e['staff']), key=lambda x: x['pos']):
                if j == b and x['pos'] < e['pos']:
                    continue
                if x['clef'] != frm:
                    if started:
                        return
                    continue
                x['clef'] = to
                started = True
    else:
        raise ValueError(f"edit kind {k} needs from/to")
    bar['events'].sort(key=sort_key)


def apply(model, edits):
    """A new model with every edit applied in order. Never mutates its input."""
    m = normalize_chords(copy.deepcopy(model))
    for ed in edits:
        apply_edit(m, ed)
    return m


def normalize_chords(model):
    """Chord notes at one (staff, pos, voice) in ascending pitch, first flag
    False, the rest True. The order of a chord's notes is a convention, not
    content, so both key and read get the same one before alignment."""
    for bar in model['bars']:
        groups = {}
        for e in bar['events']:
            if not e['rest']:
                groups.setdefault((e['staff'], e['pos'], e['voice']), []).append(e)
        for grp in groups.values():
            grp.sort(key=lambda e: (e['octave'], S.STEP_IDX[e['step']], e['alter']))
            for k, e in enumerate(grp):
                e['chord'] = k > 0
        bar['events'].sort(key=sort_key)
    return model


# ----------------------------------------------------------------------------
# the emitter

def _flat(model, staff=None):
    out = []
    for bi, bar in enumerate(model['bars']):
        for e in bar['events']:
            if staff is not None and e['staff'] != staff:
                continue
            x = dict(e)
            x['bar'] = bi + 1
            if not x['rest']:
                x['midi'] = S.midi_of(x)
            out.append(x)
    out.sort(key=lambda x: (x['bar'], x['staff'], x['pos'], sort_key(x)))
    return out


def _match(e):
    return dict(rest=bool(e['rest']), step=e.get('step'), octave=e.get('octave'))


def _addr(bar, x):
    """match + ordinal: which of the identical-looking events at this staff and position is meant."""
    twins = [e for e in sorted(bar['events'], key=sort_key) if e['staff'] == x['staff'] and e['pos'] == x['pos'] and e['rest'] == x['rest']
             and (x['rest'] or (e['step'] == x['step'] and e['octave'] == x['octave']))]
    k = next((i for i, e in enumerate(twins) if e is x), 0)
    return dict(match=_match(x), ordinal=k)


def _align_pos(T, R, gap=1.0, w=0.5):
    """Needleman-Wunsch over one bar's pitched events of one staff: the pitch
    cost of score.py plus a position term (w * min(1, 4 * |pos difference|)),
    so a bar of repeated figures pairs each note with the one at its own
    place rather than any like-pitched note. Returns (ti, ri) pairs."""
    n, m = len(T), len(R)
    if n == 0 or m == 0:
        return []
    INF = float('inf')
    D = [[INF] * (m + 1) for _ in range(n + 1)]
    Bk = [[0] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0.0
    for j in range(1, m + 1):
        D[0][j] = j * gap; Bk[0][j] = 3
    for i in range(1, n + 1):
        D[i][0] = i * gap; Bk[i][0] = 2
        t = T[i - 1]
        for j in range(1, m + 1):
            r = R[j - 1]
            c = S.pair_cost(t, r) + w * min(1.0, 4.0 * abs(float(t['pos'] - r['pos'])))
            best, bk = D[i - 1][j - 1] + c, 1
            if D[i - 1][j] + gap < best:
                best, bk = D[i - 1][j] + gap, 2
            if D[i][j - 1] + gap < best:
                best, bk = D[i][j - 1] + gap, 3
            D[i][j] = best; Bk[i][j] = bk
    i, j = n, m
    pairs = []
    while i > 0 or j > 0:
        bk = Bk[i][j]
        if bk == 1:
            pairs.append((i - 1, j - 1)); i -= 1; j -= 1
        elif bk == 2:
            i -= 1
        else:
            j -= 1
    pairs.reverse()
    return pairs


def _pair_local(T, R):
    """Pair one bar's events of one staff: pitched notes by alignment, rests
    and grace notes by exact (pos, units) then by position order. Returns
    {truth index: read event}."""
    Tp = [t for t in T if not t['rest'] and not t['grace']]
    Rp = [r for r in R if not r['rest'] and not r['grace']]
    for x in Tp + Rp:
        x['midi'] = S.midi_of(x)
    pairs = {}
    for ti, ri in _align_pos(Tp, Rp):
        pairs[id(Tp[ti])] = Rp[ri]
    # a note the read flagged grace (or the key did) and the alignment left out: same pitch, same position
    used = set(id(r) for r in pairs.values())
    for t in (t for t in T if not t['rest'] and id(t) not in pairs):
        m = next((r for r in R if id(r) not in used and not r['rest'] and r['pos'] == t['pos'] and r['step'] == t['step'] and r['octave'] == t['octave'] and r['grace'] != t['grace']), None)
        if m is not None:
            pairs[id(t)] = m; used.add(id(m))
    To = [t for t in T if t['rest'] or t['grace']]
    Ro = [r for r in R if r['rest'] or r['grace']]
    for t in To:
        m = next((r for r in Ro if id(r) not in used and r['rest'] == t['rest'] and r['grace'] == t['grace'] and r['pos'] == t['pos'] and r['units'] == t['units']), None)
        if m is not None:
            pairs[id(t)] = m; used.add(id(m))
    rest_t = sorted((t for t in To if id(t) not in pairs), key=lambda t: t['pos'])
    rest_r = sorted((r for r in Ro if id(r) not in used), key=lambda r: r['pos'])
    for t, r in zip(rest_t, rest_r):
        if r['rest'] == t['rest'] and r['grace'] == t['grace']:
            pairs[id(t)] = r; used.add(id(r))
    return pairs


def emit(read, truth):
    """The ordered edit list that turns `read` into `truth`, simulated on a
    working copy so every edit addresses the model as it stands. The bar
    structure comes from a global per-staff alignment (each read bar votes
    for the truth bar its paired notes belong to); the notes are then paired
    bar by bar, staff by staff, so no pairing ever crosses a bar."""
    work = normalize_chords(copy.deepcopy(read))
    truth = normalize_chords(copy.deepcopy(truth))
    nid = 0
    for bar in work['bars']:
        for e in bar['events']:
            e['id'] = ('r', nid); nid += 1
    staves = sorted({e['staff'] for b in truth['bars'] for e in b['events']} | {e['staff'] for b in work['bars'] for e in b['events']})
    nT = len(truth['bars'])
    meter = modal_meter(truth)

    # ---- bars: a global per-staff alignment gives every read event a truth bar
    bar_of = {}
    for st in staves:
        T = _flat(truth, st); R = _flat(work, st)
        for ti, ri in S.align(T, R):
            bar_of[R[ri]['id']] = T[ti]['bar']
    # each read bar keeps only the truth bars that hold a real share of its paired notes
    for bar in work['bars']:
        from collections import Counter
        c = Counter(bar_of[e['id']] for e in bar['events'] if e['id'] in bar_of)
        if not c:
            continue
        total = sum(c.values())
        real = {tb for tb, n in c.items() if n >= max(2, 0.3 * total)} or {c.most_common(1)[0][0]}
        evs = sorted(bar['events'], key=lambda e: e['pos'])
        anchors = [(e['pos'], bar_of[e['id']]) for e in evs if e['id'] in bar_of and bar_of[e['id']] in real]
        for e in evs:
            if e['id'] in bar_of and bar_of[e['id']] in real:
                continue
            if anchors:
                bar_of[e['id']] = min(anchors, key=lambda a: abs(a[0] - e['pos']))[1]
    # unassigned events: the nearest assigned event in the same read bar, else the previous assigned anywhere
    R = _flat(work); R.sort(key=lambda x: (x['bar'], x['pos'], x['staff']))
    last = None
    for i, r in enumerate(R):
        if r['id'] in bar_of:
            last = bar_of[r['id']]; continue
        same = [x for x in R if x['bar'] == r['bar'] and x['id'] in bar_of]
        if same:
            bar_of[r['id']] = bar_of[min(same, key=lambda x: abs(x['pos'] - r['pos']))['id']]
        else:
            nxt = next((bar_of[x['id']] for x in R[i + 1:] if x['id'] in bar_of), None)
            bar_of[r['id']] = last if last is not None else (nxt if nxt is not None else 1)
        last = bar_of[r['id']]
    prev = 0
    for r in R:
        if bar_of[r['id']] < prev:
            bar_of[r['id']] = prev
        prev = bar_of[r['id']]

    edits = []

    def do(ed):
        apply_edit(work, ed)
        edits.append(ed)

    def merge(b1):
        bar, nxt = work['bars'][b1 - 1], work['bars'][b1]
        a, c = content_length(bar), content_length(nxt)
        if bar.get('time'):
            off = Fraction(int(bar['time'][0]), int(bar['time'][1]))
        elif meter is not None and a + c > meter:
            off = meter
        else:
            off = a
        do(dict(bar=b1, kind='merge_bar', offset=str(off), staff=None, pos=None, **{'from': None, 'to': None}))

    def assigned(bar, default):
        return [bar_of.get(e['id'], default) for e in bar['events']]

    b = 0
    for i in range(nT):
        tb = i + 1
        if b >= len(work['bars']):
            last = len(work['bars'])
            do(dict(bar=last, kind='split_bar', at=str(bar_length(work['bars'][last - 1])), staff=None, pos=None, **{'from': None, 'to': None}))
            b = last + 1
            continue
        while b + 1 < len(work['bars']) and any(a == tb for a in assigned(work['bars'][b + 1], tb + 1)) and all(a <= tb for a in assigned(work['bars'][b], tb)):
            merge(b + 1)
        later = [e for e in work['bars'][b]['events'] if bar_of.get(e['id'], tb) > tb]
        if later:
            at = min(e['pos'] for e in later)
            do(dict(bar=b + 1, kind='split_bar', at=str(at), staff=None, pos=None, **{'from': None, 'to': None}))
        elif work['bars'][b]['events'] and not any(a == tb for a in assigned(work['bars'][b], tb)):
            do(dict(bar=b + 1, kind='split_bar', at='0', staff=None, pos=None, **{'from': None, 'to': None}))
        b += 1
    while len(work['bars']) > nT:
        merge(nT)
    assert len(work['bars']) == nT

    # ---- notes, bar by bar, staff by staff, paired locally ---------------------
    for bi in range(nT):
        for st in staves:
            T = sorted((t for t in truth['bars'][bi]['events'] if t['staff'] == st), key=lambda e: (e['pos'], sort_key(e)))
            for t in T:
                if not t['rest']:
                    t['midi'] = S.midi_of(t)
            Rl = [e for e in work['bars'][bi]['events'] if e['staff'] == st]
            for r in Rl:
                if not r['rest']:
                    r['midi'] = S.midi_of(r)
            pairs = _pair_local(T, Rl)
            paired_ids = {r['id'] for r in pairs.values()}

            def cur():
                return sorted((e for e in work['bars'][bi]['events'] if e['staff'] == st), key=lambda e: (e['pos'], sort_key(e)))

            done = set()

            def can_shift(x):
                """An edit shifts the rest of its stream only while nothing later in that stream is already fixed."""
                if x['chord'] or x['grace']:
                    return False
                return not any(e['id'] in done and e['staff'] == st and e['voice'] == x['voice'] and e['pos'] > x['pos'] for e in work['bars'][bi]['events'])

            def drop_unpaired_before(limit_pos):
                while True:
                    ahead = [e for e in cur() if e['pos'] < limit_pos and e['id'] not in done and e['id'] not in paired_ids]
                    if not ahead:
                        return
                    x = ahead[0]
                    do(dict(bar=bi + 1, kind='rest' if x['rest'] else 'delete_note', staff=st, pos=str(x['pos']), shift=can_shift(x), **_addr(work['bars'][bi], x), **{'from': _ev_json(x), 'to': None}))

            for k, t in enumerate(T):
                r = pairs.get(id(t))
                if r is not None:
                    drop_unpaired_before(r['pos'])
                    if (r['step'], r['octave']) != (t['step'], t['octave']):
                        do(dict(bar=bi + 1, kind='pitch', staff=st, pos=str(r['pos']), **_addr(work['bars'][bi], r), **{'from': dict(step=r['step'], octave=r['octave']), 'to': dict(step=t['step'], octave=t['octave'])}))
                    if r['alter'] != t['alter']:
                        do(dict(bar=bi + 1, kind='accidental', staff=st, pos=str(r['pos']), **_addr(work['bars'][bi], r), **{'from': r['alter'], 'to': t['alter']}))
                    if bool(r['chord']) != bool(t['chord']):
                        do(dict(bar=bi + 1, kind='chord', staff=st, pos=str(r['pos']), **_addr(work['bars'][bi], r), **{'from': bool(r['chord']), 'to': bool(t['chord'])}))
                    if bool(r['grace']) != bool(t['grace']):
                        do(dict(bar=bi + 1, kind='grace', staff=st, pos=str(r['pos']), **_addr(work['bars'][bi], r), **{'from': bool(r['grace']), 'to': bool(t['grace'])}))
                    if r['pos'] != t['pos']:
                        do(dict(bar=bi + 1, kind='move', staff=st, pos=str(r['pos']), shift=can_shift(r), **_addr(work['bars'][bi], r), **{'from': str(r['pos']), 'to': str(t['pos'])}))
                    if r['units'] != t['units']:
                        do(dict(bar=bi + 1, kind='duration', staff=st, pos=str(r['pos']), shift=can_shift(r), **_addr(work['bars'][bi], r), **{'from': str(r['units']), 'to': str(t['units'])}))
                    if (r['tie'] or None) != (t['tie'] or None):
                        do(dict(bar=bi + 1, kind='tie', staff=st, pos=str(r['pos']), **_addr(work['bars'][bi], r), **{'from': r['tie'], 'to': t['tie']}))
                    if r['clef'] != t['clef']:
                        do(dict(bar=bi + 1, kind='clef', staff=st, pos=str(r['pos']), **_addr(work['bars'][bi], r), **{'from': r['clef'], 'to': t['clef']}))
                    done.add(r['id'])
                else:
                    drop_unpaired_before(t['pos'])
                    ins = {k2: t[k2] for k2 in ('rest', 'grace', 'step', 'alter', 'octave', 'chord', 'tie', 'clef')}
                    ins['units'] = str(t['units'])
                    first_here = not any(t2['pos'] == t['pos'] for t2 in T[:k])
                    probe = dict(t, voice=_voice_at(work['bars'][bi], st, t['pos']))
                    do(dict(bar=bi + 1, kind='rest' if t['rest'] else 'insert_note', staff=st, pos=str(t['pos']), shift=bool(first_here and can_shift(probe)), **{'from': None, 'to': ins}))
                    new = next(e for e in work['bars'][bi]['events'] if e['staff'] == st and e['pos'] == t['pos'] and e['id'] is None)
                    new['id'] = ('i', len(edits)); done.add(new['id']); paired_ids.add(new['id'])
            drop_unpaired_before(Fraction(10 ** 6))

    # ---- residue: anything the stream rules left wrong is fixed in place ------
    for _round in range(3):
        fixed_any = False
        for bi in range(nT):
            a, b2 = visible(work['bars'][bi]), visible(truth['bars'][bi])
            if a == b2:
                continue
            ca, cb = list(a), list(b2)
            for t in b2:
                if t in ca:
                    ca.remove(t)
            for t in a:
                if t in cb:
                    cb.remove(t)
            for t in ca:
                staff, p, rest, grace, step, alter, octave, units, tie, clef = t
                frm = dict(rest=rest, grace=grace, step=step, alter=alter, octave=octave, tie=tie, clef=clef, units=str(units))
                do(dict(bar=bi + 1, kind='rest' if rest else 'delete_note', staff=staff, pos=str(p), shift=False, match=dict(rest=rest, step=step, octave=octave), **{'from': frm, 'to': None}))
                fixed_any = True
            for t in cb:
                staff, p, rest, grace, step, alter, octave, units, tie, clef = t
                to = dict(rest=rest, grace=grace, step=step, alter=alter, octave=octave, tie=tie, clef=clef, units=str(units), chord=False)
                do(dict(bar=bi + 1, kind='rest' if rest else 'insert_note', staff=staff, pos=str(p), shift=False, **{'from': None, 'to': to}))
                fixed_any = True
        if not fixed_any:
            break
    normalize_chords(work)

    # ---- time signature, ratio level ------------------------------------------
    if meter is not None:
        for bi, bar in enumerate(work['bars']):
            tsig = bar.get('time')
            if tsig and Fraction(int(tsig[0]), int(tsig[1])) != meter:
                den = int(tsig[1]); num = meter * den
                to = [int(num), den] if num.denominator == 1 else [meter.numerator, meter.denominator]
                do(dict(bar=bi + 1, kind='time_signature', staff=None, pos=None, **{'from': [int(tsig[0]), int(tsig[1])], 'to': to}))
    return edits


def normalize_key(model):
    """Clean an encoding from the wild before it serves as a key (a rule
    learned on the Cellofun Prélude, Sat 2026-10-24): a rest that
    another voice of the same staff is sounding through is padding the
    engraver needed to make each voice add up; the page prints no such rest
    and no reader should be charged for omitting it. In place."""
    for bar in model['bars']:
        keep = []
        for e in bar['events']:
            if e['rest']:
                covered = any(not o['rest'] and not o['grace'] and o['staff'] == e['staff'] and o['voice'] != e['voice']
                              and o['pos'] <= e['pos'] < end_of(o) for o in bar['events'])
                if covered:
                    continue
            keep.append(e)
        bar['events'] = keep
    return model


def prove(read, truth, edits=None):
    if edits is None:
        edits = emit(read, truth)
    applied = apply(read, edits)
    return edits, applied, diff(applied, truth)


def histogram(edits):
    h = {k: 0 for k in KINDS}
    for ed in edits:
        h[ed['kind']] += 1
    return {k: v for k, v in h.items() if v}


# ----------------------------------------------------------------------------
# rendering

def _edit_line(ed):
    k = ed['kind']; f, t = ed.get('from'), ed.get('to')

    def ev(d):
        if d is None:
            return '-'
        if d.get('rest'):
            return f"rest/{d['units']}"
        a = d.get('alter') or 0
        return f"{d.get('step')}{'#' if a == 1 else 'b' if a == -1 else ''}{d.get('octave')}/{d['units']}{' chord' if d.get('chord') else ''}{' tie=' + d['tie'] if d.get('tie') else ''}"
    where = f"s{ed.get('staff')}@{ed.get('pos')}" if ed.get('staff') is not None else ''
    if k == 'merge_bar':
        return f"merge_bar: bar {ed['bar']} + bar {ed['bar'] + 1}"
    if k == 'split_bar':
        return f"split_bar: bar {ed['bar']} at {ed['at']}"
    if k in ('insert_note', 'rest') and f is None:
        return f"{k} {where}: + {ev(t)}"
    if k in ('delete_note', 'rest') and t is None:
        return f"{k} {where}: - {ev(f)}"
    if k == 'pitch':
        return f"pitch {where}: {f['step']}{f['octave']} -> {t['step']}{t['octave']}"
    return f"{k} {where}: {f} -> {t}"


def render_md(piece, condition, edits, proven, diff_lines, bartests_raw, bartests_applied, reader='audiveris'):
    h = histogram(edits)
    lines = [f"# Edit list: {piece} / {condition} ({reader})", '',
             f"**{'PROVEN' if proven else 'NOT PROVEN'}** · {len(edits)} edits · " + ', '.join(f"{k} {v}" for k, v in h.items()), '']
    if not proven:
        lines += ['Residual diff after apply:', ''] + [f"- {d}" for d in diff_lines[:40]] + ['']
    lines += ['| bar unit test | raw read | applied read |', '|---|---|---|']
    for name in bartests_raw:
        a, b = bartests_raw[name], bartests_applied[name]
        lines.append(f"| {name} | {'pass' if a['pass'] else 'FAIL ' + str(a['failing'][:12])} | {'pass' if b['pass'] else 'FAIL ' + str(b['failing'][:12])} |")
    lines.append('')
    by_bar = {}
    for ed in edits:
        by_bar.setdefault(ed['bar'], []).append(ed)
    for bar in sorted(by_bar):
        lines.append(f"## bar {bar}")
        for ed in by_bar[bar]:
            lines.append(f"- {_edit_line(ed)}")
        lines.append('')
    return '\n'.join(lines)
