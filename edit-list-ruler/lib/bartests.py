"""Bar unit tests: mechanical pass or fail checks over any read, no judgment.
They run on every raw read and on every corrected read.

Each test returns {'pass': bool, 'failing': [bar numbers], 'detail': {...}}.
A read is a model as lib/edits.py defines it. The key is the truth model.

  bar_count        the read has as many bars as the key
  bar_lengths      every bar ends where the key's bar ends (pickup and final
                   bars included, since the key defines their length)
  note_band        per bar, the read's event count is within a band of the
                   key's: |read - truth| <= max(1, band * truth)
  meter_fill       key-free: every bar fills the meter in force; the first
                   bar may be short (pickup) and the last may be short
                   (final). Meter = the read's time signature when it has
                   one, else the meter given.
"""
from fractions import Fraction
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import edits as E  # noqa: E402


def bar_count(read, truth):
    ok = len(read['bars']) == len(truth['bars'])
    return dict(**{'pass': ok}, failing=[] if ok else [len(read['bars'])], detail=dict(read=len(read['bars']), truth=len(truth['bars'])))


def bar_lengths(read, truth):
    failing = []
    detail = {}
    n = min(len(read['bars']), len(truth['bars']))
    for i in range(n):
        a = E.content_length(read['bars'][i])
        b = E.content_length(truth['bars'][i])
        if a != b:
            failing.append(i + 1)
            detail[i + 1] = dict(read=str(a), truth=str(b))
    if len(read['bars']) != len(truth['bars']):
        failing.append('count')
    return {'pass': not failing, 'failing': failing, 'detail': detail}


def note_band(read, truth, band=0.25):
    failing = []
    detail = {}
    n = min(len(read['bars']), len(truth['bars']))
    for i in range(n):
        a = len(read['bars'][i]['events'])
        b = len(truth['bars'][i]['events'])
        if abs(a - b) > max(1, band * b):
            failing.append(i + 1)
            detail[i + 1] = dict(read=a, truth=b)
    if len(read['bars']) != len(truth['bars']):
        failing.append('count')
    return {'pass': not failing, 'failing': failing, 'detail': detail}


def meter_fill(read, meter=None):
    """meter: Fraction of a whole (4/4 -> 1). A bar's own time signature wins."""
    failing = []
    detail = {}
    bars = read['bars']
    for i, bar in enumerate(bars):
        m = meter
        if bar.get('time'):
            beats, beat_type = bar['time']
            m = Fraction(beats, beat_type)
        if m is None:
            continue
        L = E.content_length(bar)
        if L == m:
            continue
        if (i == 0 or i == len(bars) - 1) and L < m:
            continue  # pickup or final bar
        failing.append(i + 1)
        detail[i + 1] = dict(length=str(L), meter=str(m))
    return {'pass': not failing, 'failing': failing, 'detail': detail}


def modal_meter(truth):
    return E.modal_meter(truth)


def run_all(read, truth):
    return dict(bar_count=bar_count(read, truth), bar_lengths=bar_lengths(read, truth),
                note_band=note_band(read, truth), meter_fill=meter_fill(read, modal_meter(truth)))
