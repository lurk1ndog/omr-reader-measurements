"""The generic part of note alignment the edit-list ruler uses: pitch and length helpers, the
cost of pairing two notes, and a Needleman-Wunsch alignment of two note sequences."""
from fractions import Fraction

STEP_SEMIS = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
STEP_IDX = {s: i for i, s in enumerate('CDEFGAB')}
UNITS = {'whole': 32, 'half': 16, 'quarter': 8, 'eighth': 4, '16th': 2, '32nd': 1, '64th': Fraction(1, 2), 'breve': 64}
PILES = ['missing', 'extra', 'wrong_pitch', 'wrong_octave', 'wrong_accidental', 'wrong_duration', 'clef', 'merged_bar', 'split_bar', 'scan_noise']


def midi_of(e):
    return (e['octave'] + 1) * 12 + STEP_SEMIS[e['step']] + e['alter']


def diatonic(e):
    return e['octave'] * 7 + STEP_IDX[e['step']]


def units_of(type_, dots, time_mod):
    u = Fraction(UNITS.get(type_, 8))
    if dots == 1:
        u *= Fraction(3, 2)
    elif dots and dots >= 2:
        u *= Fraction(7, 4)
    if time_mod and time_mod.get('actual') and time_mod.get('normal'):
        u = u * time_mod['normal'] / time_mod['actual']
    return u




def pair_cost(a, b):
    if a['midi'] == b['midi'] and a['step'] == b['step']:
        return 0.0
    if a['midi'] == b['midi']:
        return 0.2            # enharmonic spelling
    if a['step'] == b['step'] and a['octave'] == b['octave']:
        return 0.25           # accidental
    if a['step'] == b['step']:
        return 0.5            # octave
    return 1.0


def align(truth, read, gap=1.0):
    """Banded Needleman-Wunsch over the pitched, non-grace events. Returns
    list of (ti, ri) pairs; unmatched indexes are those absent from the pairs."""
    T = [i for i, e in enumerate(truth) if not e['rest'] and not e['grace']]
    R = [j for j, e in enumerate(read) if not e['rest']]
    n, m = len(T), len(R)
    if n == 0 or m == 0:
        return []
    band = max(120, abs(n - m) + 120)
    W = 2 * band + 1
    INF = float('inf')
    # D[i][k] holds column j = i - band + k
    D = [[INF] * W for _ in range(n + 1)]
    B = [[0] * W for _ in range(n + 1)]   # 1 diag, 2 up (truth gap), 3 left (read gap)
    def col(i, j): return j - i + band
    D[0][col(0, 0)] = 0.0
    for j in range(1, min(m, band) + 1):
        D[0][col(0, j)] = j * gap; B[0][col(0, j)] = 3
    tm = [truth[t]['midi'] for t in T]; ts = [truth[t]['step'] for t in T]; to = [truth[t]['octave'] for t in T]
    rm = [read[r]['midi'] for r in R]; rs = [read[r]['step'] for r in R]; ro = [read[r]['octave'] for r in R]
    for i in range(1, n + 1):
        Di, Dp, Bi = D[i], D[i - 1], B[i]
        lo, hi = max(0, i - band), min(m, i + band)
        ti_m, ti_s, ti_o = tm[i - 1], ts[i - 1], to[i - 1]
        for j in range(lo, hi + 1):
            k = j - i + band
            best, bk = INF, 0
            if j >= 1:
                kp = k  # same k in the previous row is column j-1
                if Dp[kp] < INF:
                    a, b = ti_m, rm[j - 1]
                    if a == b and ti_s == rs[j - 1]: c = 0.0
                    elif a == b: c = 0.2
                    elif ti_s == rs[j - 1] and ti_o == ro[j - 1]: c = 0.25
                    elif ti_s == rs[j - 1]: c = 0.5
                    else: c = 1.0
                    c += Dp[kp]
                    if c < best: best, bk = c, 1
            if k + 1 < W and Dp[k + 1] < INF:
                c = Dp[k + 1] + gap
                if c < best: best, bk = c, 2
            if k >= 1 and Di[k - 1] < INF:
                c = Di[k - 1] + gap
                if c < best: best, bk = c, 3
            Di[k] = best; Bi[k] = bk
    i, j = n, m
    if D[n][col(n, m)] == INF:
        j = max(range(max(0, n - band), min(m, n + band) + 1), key=lambda jj: -D[n][col(n, jj)])
    pairs = []
    while i > 0 or j > 0:
        bk = B[i][col(i, j)] if 0 <= col(i, j) < W else 0
        if bk == 1:
            pairs.append((T[i - 1], R[j - 1])); i -= 1; j -= 1
        elif bk == 2 or (bk == 0 and i > 0):
            i -= 1
        else:
            j -= 1
    pairs.reverse()
    return pairs


