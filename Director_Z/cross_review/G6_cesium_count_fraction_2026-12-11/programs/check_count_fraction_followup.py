r"""check_count_fraction_followup.py PDF OUT -- Director Z6, 11 December 2026. Follow-up to check_count_fraction_own.py run1,
whose Y1, Y2 and Y5 FAILED and are kept. Diagnosis, written after the failure: (i) Y1's expected square numerators for the
retained arms, (2,10,2,2,0)/16 and (0,2,2,10,2)/16, were the director's guess; the program computed (1,5,1,1,0) and
(0,1,1,5,1), which over 8 are G's conditional table; (ii) Y2 and Y5 then normalized the square part of the retained arm
over 16 instead of 8 (the retained arm has half the mass), mixing a conditional count with an unconditioned square.
Corrected predicates (same model, retained-arm square numerators over 8):
 Y1' numerators as computed: (a) count (1,4,6,4,1)/16, square (1,10,2,2,1)/16; (b) count (1,3,3,1,0)/8, square
     (1,5,1,1,0)/8; (c) count (0,1,3,3,1)/8, square (0,1,1,5,1)/8.
 Y2' Theta(alpha) = (10 - 6 alpha)(5 - 2 alpha)/(2 + 2 alpha), decreasing from 25 to 3.
 Y5' the neighbour-error bound at rho = 0, 0.02, 0.04 rounds outward to 0.487884, 0.476894, 0.465733.
"""

import sys, os, json, importlib.util
from fractions import Fraction as Fr
from math import comb
import sympy as sp
import mpmath as mp
pdf, out = sys.argv[1], sys.argv[2]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
def walk(first=None):
    # state: (x, spin) -> (amplitude numerator, count); spin 0 = up moves -1, spin 1 = down moves +1
    C = [[1, -1], [1, 1]]   # C[out][in]
    st = {(0, 0): (1, 1)}
    for step in range(4):
        new = {}
        for (x, s), (a, n) in st.items():
            for o in (0, 1):
                if step == 0 and first is not None and o != first: continue
                key = (x + (-1 if o == 0 else 1), o)
                a0, n0 = new.get(key, (0, 0)); new[key] = (a0 + C[o][s] * a, n0 + n)
        st = new
    sq = {}; ct = {}
    for (x, s), (a, n) in st.items():
        j = Fr(x, 2); assert j.denominator == 1; j = int(j)
        sq[j] = sq.get(j, 0) + a * a; ct[j] = ct.get(j, 0) + n
    return [ct.get(j, 0) for j in range(-2, 3)], [sq.get(j, 0) for j in range(-2, 3)]
ca, sa = walk(); cb, sb = walk(first=0); cc, sc = walk(first=1)
# normalizations: count numerators over 2^4 (a) or 2^3 (b, c); square numerators over 2^4, retained arms over 2^4 / (1/2)
y1 = {'a count': ca, 'a square': sa, 'b count': cb, 'b square': sb, 'c count': cc, 'c square': sc}
ok1 = ca == [1, 4, 6, 4, 1] and sa == [1, 10, 2, 2, 1] and cb == [1, 3, 3, 1, 0] and sb == [1, 5, 1, 1, 0] \
      and cc == [0, 1, 3, 3, 1] and sc == [0, 1, 1, 5, 1]
R["Y1'"] = {'pass': ok1, 'value': y1 | {'note': 'retained-arm numerators over 8'}}
al = sp.symbols('alpha')
P = lambda c_, s_, den_c, den_s, j: al * sp.Rational(c_[j + 2], den_c) + (1 - al) * sp.Rational(s_[j + 2], den_s)
Pa = lambda j: P(ca, sa, 16, 16, j); Pc = lambda j: P(cc, sc, 8, 8, j)
Th = sp.simplify(Pa(-1) * Pc(1) / (Pa(1) * Pc(-1)))
ok2 = sp.simplify(Th - (10 - 6 * al) * (5 - 2 * al) / (2 + 2 * al)) == 0 and Th.subs(al, 0) == 25 and Th.subs(al, 1) == 3
ok2 &= all(sp.diff(Th, al).subs(al, sp.Rational(i, 20)) < 0 for i in range(21))
R["Y2'"] = {'pass': bool(ok2), 'value': {'Theta(alpha)': str(sp.factor(Th))}}
spec = importlib.util.spec_from_file_location('xc', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..',
                                              'G6_two_bins_2026-12-11', 'programs', 'check_cesium_own.py'))
src = open(spec.origin).read().split("pairs = sorted(")[0]
src = src.replace("pdf, out = sys.argv[1], sys.argv[2]\nassert not os.path.exists(out), \"refusing to overwrite \" + out\n", "")
ns = {'__name__': 'xc', 'pdf': pdf}; exec(src, ns); panels = ns['panels']
y3 = {'a': (panels[0].get(-1), panels[0].get(1)), 'c': (panels[2].get(-1), panels[2].get(1))}
R['Y3'] = {'pass': y3 == {'a': (131, 35), 'c': (27, 115)}, 'value': y3}
mp.mp.dps = 50
nA, nC, m, k = 166, 142, 158, 131
lo, hi = max(0, m - nC), min(nA, m)
def tail(theta):
    w = [mp.mpf(comb(nA, x) * comb(nC, m - x)) * mp.mpf(theta) ** x for x in range(lo, hi + 1)]
    return sum(w[k - lo:]) / sum(w)
def theta_L(alpha_level):
    a, b = mp.mpf(1), mp.mpf(100)
    for _ in range(200):
        c = (a + b) / 2
        if tail(c) < alpha_level: a = c
        else: b = c
    return a
def alpha_max(theta_fn, level):
    a, b = mp.mpf(0), mp.mpf(1)
    for _ in range(200):
        c = (a + b) / 2
        if tail(theta_fn(c)) > level: a = c
        else: b = c
    return b
ThF = lambda a_: (10 - 6 * a_) * (5 - 2 * a_) / (2 + 2 * a_)
up6 = lambda x: mp.ceil(x * 10**6) / 10**6
t3 = tail(3); tL = theta_L(mp.mpf('0.05'))
am = {lev: alpha_max(ThF, mp.mpf('0.05') / lev) for lev in (1, 6, 12, 60)}
y4 = {'tail at Theta = 3': mp.nstr(t3, 10), 'Theta_L(0.05)': mp.nstr(tL, 12), 'alpha max': {str(l_): mp.nstr(v, 10) for l_, v in am.items()}}
ok4 = mp.nstr(t3, 8) == '4.0049312e-10' and mp.nstr(tL, 8) == '9.5646647'
ok4 &= [mp.nstr(up6(am[l_]), 6) for l_ in (1, 6, 12, 60)] == ['0.487884', '0.585974', '0.616924', '0.679303']
R['Y4'] = {'pass': bool(ok4), 'value': y4}
def read(c_, s_, dc, ds, a_, rho, j):
    p = lambda jj: (a_ * mp.mpf(c_[jj + 2]) / dc + (1 - a_) * mp.mpf(s_[jj + 2]) / ds) if -2 <= jj <= 2 else 0
    return (1 - rho) * p(j) + rho / 2 * (p(j - 1) + p(j + 1))
def ThRho(rho):
    return lambda a_: (read(ca, sa, 16, 16, a_, rho, -1) * read(cc, sc, 8, 8, a_, rho, 1)) / \
                      (read(ca, sa, 16, 16, a_, rho, 1) * read(cc, sc, 8, 8, a_, rho, -1))
y5 = {str(r): mp.nstr(alpha_max(ThRho(mp.mpf(r)), mp.mpf('0.05')), 10) for r in ('0', '0.02', '0.04')}
ok5 = [mp.nstr(up6(alpha_max(ThRho(mp.mpf(r)), mp.mpf('0.05'))), 6) for r in ('0', '0.02', '0.04')] == ['0.487884', '0.476894', '0.465733']
R["Y5'"] = {'pass': bool(ok5), 'value': y5}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps({k_: v['pass'] for k_, v in R.items()}))
