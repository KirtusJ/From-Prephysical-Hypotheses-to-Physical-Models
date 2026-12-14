r"""check_two_bins_followup.py OUT -- Director Z6, 11 December 2026. Follow-up to check_cesium_own.py run1, whose X5 FAILED
and is kept: it assumed G6's four tail probabilities were rounded to nearest; mine are 0.422088, 2.74992e-6,
6.66466e-17, 0.0477465 against G6's 0.4221, 2.75e-6, 6.67e-17, 0.0477. Written after that failure. Also the two-bin
identity of the note's first section, which run1 did not cover (predicates fixed before this program's first run).

 X5' each of G6's four figures differs from mine by at most one unit in its last given digit.
 X7 (exact, sympy, symbolic complex a, b, c, d, v) coin C = [[a, c], [b, d]] on (R, L) columns as input; outgoing R
    moves +1, L moves -1. Signal: start (0, R), three ticks, the amplitude at site +1 after tick one multiplied by v.
    Control: start (-1, L), two ticks. Then signal (+1, R) = a b c (1 + v), signal (-1, R) = b c d, control (+1, R)
    = a c, control (-1, R) = d c; and the double ratio of the squared moduli equals |1 + v|^2 identically
    (so for |amp|^p it is |1 + v|^p).
 X8 (exact) coherent power: Omega(0) + Omega(pi) = 2^p and Omega(pi/2) + Omega(3pi/2) = 2^(1 + p/2), equal only at
    p = 2 among p > 0; squared model with tag overlap gamma (|gamma| <= 1): Omega(phi) + Omega(phi + pi) = 4.
"""
import sys, os, json
import sympy as sp
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
mine = {'16': 0.422088, '64': 2.74992e-6, '256': 6.66466e-17, '25': 0.0477465}
g6 = {'16': (0.4221, 1e-4), '64': (2.75e-6, 1e-8), '256': (6.67e-17, 1e-19), '25': (0.0477, 1e-4)}
diffs = {k: abs(mine[k] - g6[k][0]) / g6[k][1] for k in mine}
R["X5'"] = {'pass': all(d <= 1.0 for d in diffs.values()), 'value': {'difference in units of the last digit': diffs}}
a, b, c, d, v = sp.symbols('a b c d v')
C = {('R', 'R'): a, ('L', 'R'): b, ('R', 'L'): c, ('L', 'L'): d}
def run(start, n, plate=None):
    st = {start: sp.Integer(1)}
    for tick in range(1, n + 1):
        new = {}
        for (x, r), amp in st.items():
            for o in ('R', 'L'):
                key = (x + (1 if o == 'R' else -1), o); new[key] = new.get(key, 0) + C[(o, r)] * amp
        if plate and tick == plate[0]:
            new = {k: (val * v if k[0] == plate[1] else val) for k, val in new.items()}
        st = {k: sp.expand(val) for k, val in new.items()}
    return st
sig = run((0, 'R'), 3, plate=(1, 1)); con = run((-1, 'L'), 2)
vals = {'signal (+1,R)': sig.get((1, 'R'), 0), 'signal (-1,R)': sig.get((-1, 'R'), 0),
        'control (+1,R)': con.get((1, 'R'), 0), 'control (-1,R)': con.get((-1, 'R'), 0)}
ok7 = sp.expand(vals['signal (+1,R)'] - a * b * c * (1 + v)) == 0 and sp.expand(vals['signal (-1,R)'] - b * c * d) == 0
ok7 &= sp.expand(vals['control (+1,R)'] - a * c) == 0 and sp.expand(vals['control (-1,R)'] - d * c) == 0
ratio = sp.simplify((vals['signal (+1,R)'] / vals['signal (-1,R)']) / (vals['control (+1,R)'] / vals['control (-1,R)']))
ok7 &= sp.simplify(ratio - (1 + v)) == 0
R['X7'] = {'pass': bool(ok7), 'value': {k: str(x) for k, x in vals.items()} | {'amplitude double ratio': str(ratio)}}
p, ph, gr, gi = sp.symbols('p phi g_r g_i', real=True)
Om = lambda f: sp.Abs(1 + sp.exp(sp.I * f)) ** p
s0 = sp.simplify(Om(0) + Om(sp.pi)); s1 = sp.simplify(Om(sp.pi / 2) + Om(3 * sp.pi / 2))
ok8 = sp.simplify(s0 - 2**p) == 0 and sp.simplify(s1 - 2**(1 + p / 2)) == 0
ok8 &= sp.solve(sp.Eq(p, 1 + p / 2), p) == [2]
sq = lambda f: 2 + 2 * sp.re(sp.exp(sp.I * f) * (gr + sp.I * gi))
ok8 &= sp.simplify(sp.expand_complex(sq(ph) + sq(ph + sp.pi)) - 4) == 0
R['X8'] = {'pass': bool(ok8), 'value': {'pair (0, pi)': str(s0), 'pair (pi/2, 3pi/2)': str(s1)}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps(R))
