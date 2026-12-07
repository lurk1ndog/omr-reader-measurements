"""MusicXML -> the edit model of lib/edits.py (for readers that emit MusicXML:
homr, Zeus, and any MusicXML/MXL file). Pure xml.etree, no music21.

Reads the first part (step 1 is one staff). Per measure: notes with pitch,
alter, octave, type, dots, time-modification, chord, rest, grace, ties
(<tie> or <tied>), and the clef / key / time attributes in force. <backup>
and <forward> are honored for position bookkeeping; the bar is then laid out
in time order as one stream (voices are step 1b).
"""
from __future__ import annotations

import io
import sys
import zipfile
from fractions import Fraction
from pathlib import Path
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score as S  # noqa: E402

import os
POSITIONS = os.environ.get('MXL_POSITIONS', 'voice')   # 'voice' (default) or 'backup'

CLEFS = {('F', 4, 0): 'bass', ('G', 2, 0): 'treble', ('C', 4, 0): 'tenor', ('C', 3, 0): 'alto', ('C', 1, 0): 'soprano',
         ('C', 2, 0): 'mezzosoprano', ('C', 5, 0): 'baritone', ('F', 3, 0): 'varbaritone', ('F', 5, 0): 'subbass',
         ('G', 1, 0): 'french', ('G', 2, -1): 'treble_8', ('F', 4, -1): 'bass_8', ('G', 2, 1): 'treble^8', ('F', 4, 1): 'bass^8'}


def read_xml(path):
    path = Path(path)
    data = path.read_bytes()
    if path.suffix.lower() == '.mxl' or data[:2] == b'PK':
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            names = [n for n in z.namelist() if n.lower().endswith('.xml') and not n.startswith('META-INF')]
            # container.xml names the rootfile; fall back to the first score xml
            try:
                c = ET.fromstring(z.read('META-INF/container.xml'))
                rf = c.find('.//rootfile')
                if rf is not None and rf.get('full-path') in z.namelist():
                    names = [rf.get('full-path')]
            except KeyError:
                pass
            data = z.read(names[0])
    return ET.fromstring(data)


def _text(el, tag, default=None):
    x = el.find(tag)
    return x.text.strip() if x is not None and x.text else default


def parse(root):
    """A parsed <score-partwise> -> model {'bars': [...]}."""
    if root.tag == 'score-timewise':
        raise ValueError('score-timewise not supported')
    parts = root.findall('part')
    if not parts:
        return dict(bars=[])
    # global staff index: parts top to bottom, each part's staves (<staves> or max <staff>) in order
    offsets = []
    off = 0
    for part in parts:
        n = 1
        for m in part.findall('measure'):
            st = m.find('attributes/staves')
            if st is not None and st.text and st.text.strip().isdigit():
                n = max(n, int(st.text))
            for nt in m.findall('note/staff'):
                if nt.text and nt.text.strip().isdigit():
                    n = max(n, int(nt.text))
        offsets.append(off)
        off += n
    bars = []
    per_part = []
    for pi, part in enumerate(parts):
        per_part.append(_parse_part(part, offsets[pi]))
    nbars = max((len(b) for b in per_part), default=0)
    for mi in range(nbars):
        evs = []
        key = time = None
        label = None
        for pb in per_part:
            if mi < len(pb):
                evs.extend(pb[mi]['events'])
                key = pb[mi]['key'] if key is None else key
                time = pb[mi]['time'] if time is None else time
                label = pb[mi].get('label') if label is None else label
        bars.append(dict(number=mi + 1, label=label, key=key, time=time, events=evs))
    return dict(bars=bars)


def _parse_part(part, staff_offset):
    bars = []
    clef = {}
    key = None
    time = None
    divisions = Fraction(1)
    for mi, m in enumerate(part.findall('measure')):
        attrs = m.find('attributes')
        bar_clef_changes = {}
        if attrs is not None:
            d = _text(attrs, 'divisions')
            if d:
                divisions = Fraction(d)
            k = attrs.find('key')
            if k is not None and _text(k, 'fifths') is not None:
                key = int(_text(k, 'fifths'))
            t = attrs.find('time')
            if t is not None and _text(t, 'beats') and _text(t, 'beat-type'):
                time = (int(_text(t, 'beats')), int(_text(t, 'beat-type')))
            for c in attrs.findall('clef'):
                sn = int(c.get('number', '1') or 1)
                sign = _text(c, 'sign', 'G'); line = int(_text(c, 'line', '2') or 2); oc = int(_text(c, 'clef-octave-change', '0') or 0)
                clef[sn] = CLEFS.get((sign, line, oc), f'{sign}{line}')
        events = []
        t = Fraction(0)
        prev_pos = Fraction(0)
        vt, vprev = {}, {}
        for el in m:
            if el.tag == 'attributes' and el is not attrs:
                for c in el.findall('clef'):
                    sn = int(c.get('number', '1') or 1)
                    sign = _text(c, 'sign', 'G'); line = int(_text(c, 'line', '2') or 2); oc = int(_text(c, 'clef-octave-change', '0') or 0)
                    clef[sn] = CLEFS.get((sign, line, oc), f'{sign}{line}')
            elif el.tag == 'backup':
                t -= Fraction(_text(el, 'duration', '0')) / divisions / 4
            elif el.tag == 'forward':
                d = Fraction(_text(el, 'duration', '0')) / divisions / 4
                t += d
                if POSITIONS == 'voice' and _text(el, 'voice'):
                    # a forward that names a voice advances that voice's stream (Audiveris writes these)
                    vk = (int(_text(el, 'staff', '1') or 1), _text(el, 'voice'))
                    vt[vk] = vt.get(vk, Fraction(0)) + d
            elif el.tag == 'note':
                sn = int(_text(el, 'staff', '1') or 1)
                voice = _text(el, 'voice', '-') or '-'
                rest = el.find('rest') is not None
                grace = el.find('grace') is not None
                chord = el.find('chord') is not None
                typ = _text(el, 'type')
                dots = len(el.findall('dot'))
                tm = el.find('time-modification')
                time_mod = None
                if tm is not None and _text(tm, 'actual-notes') and _text(tm, 'normal-notes'):
                    time_mod = dict(actual=int(_text(tm, 'actual-notes')), normal=int(_text(tm, 'normal-notes')))
                dur_el = _text(el, 'duration')
                if typ:
                    units = S.units_of(typ, dots, time_mod)
                elif dur_el and not grace:
                    units = Fraction(dur_el) / divisions * 8   # quarter = 8 units
                else:
                    units = Fraction(0)
                tie = None
                kinds = {x.get('type') for x in el.findall('tie')} | {x.get('type') for x in el.iter('tied')}
                if 'start' in kinds and 'stop' in kinds:
                    tie = 'both'
                elif 'start' in kinds:
                    tie = 'start'
                elif 'stop' in kinds:
                    tie = 'stop'
                e = dict(rest=rest, grace=grace, units=units, chord=chord, tie=tie, clef=clef.get(sn, clef.get(1)), voice=voice,
                         staff=staff_offset + sn, id=None)
                if rest:
                    e.update(step=None, alter=None, octave=None)
                else:
                    p = el.find('pitch')
                    if p is None:
                        continue
                    e.update(step=_text(p, 'step', 'C').upper(), alter=int(round(float(_text(p, 'alter', '0') or 0))), octave=int(_text(p, 'octave', '4')))
                adv = Fraction(dur_el) / divisions / 4 if dur_el else units / 32
                if POSITIONS == 'voice':
                    # each (staff, voice) is its own stream from the bar's start; <backup> is ignored.
                    # homr writes backups that do not add up (and a 5/4 signature on a 4/4 page) while
                    # its per-voice note order is right; Audiveris agrees with itself either way.
                    vk = (sn, voice)
                    vpos = vt.get(vk, Fraction(0))
                    pos = vprev.get(vk, Fraction(0)) if chord else vpos
                    if not chord and not grace:
                        vt[vk] = pos + adv
                    vprev[vk] = pos
                else:
                    pos = prev_pos if chord else t
                e['pos'] = pos
                events.append(e)
                if not chord and not grace:
                    t = (prev_pos if chord else t) + adv if POSITIONS != 'voice' else t + adv
                prev_pos = pos
        bars.append(dict(number=mi + 1, label=m.get('number'), key=key, time=time, events=events))
    return bars


def load(path):
    return parse(read_xml(path))
