r"""check_src_own.py OUT -- Director Z6, 11 December 2026. Own check of Director G6's candidate "Signed record classes"
v0.1 at 61d4d7b (README.md only as input). Exact (Fractions / integers) except H4 and H7, which use scipy's binomial
and say so.
Model as stated (S1-S3): each arm i has a class c_i and a sign s_i; response of mask M on one assignment is
sum_c (sum_{i in M, c_i = c} g_i s_i)^2; with unit strengths, C_ij = (P_ij - P_i - P_j)/(2 sqrt(P_i P_j)) averages
s_i s_j 1[c_i = c_j].
Predicates, fixed before the first run:
 H1 for every deterministic assignment of 3 arms (classes in {0,1,2}, signs +-1: 27 * 8 = 216), the triple
    (C_BC, C_CA, C_AB) satisfies 1 + v.x >= 0 for all four v with v1 v2 v3 = 1 (necessity on extreme points; the
    region is convex, so mixtures follow).
 H2 sufficiency at the vertices: each of the four v-triples (as contrasts (v1, v2, v3)) is attained by some assignment,
    and the origin is attained (all classes distinct).
 H3 the stated counterexamples: three integer class-vectors (1,-1,0), (0,1,-1), (-1,0,1) give pairwise contrast -1/2
    exactly, sum -3/2 < -1.
 H4 binomial design: n = 2400, p0 = 2/3 + 1/100: P(X >= 1695) <= 0.000969 and P(X >= 1694) > 0.001; with p1 =
    0.75 * 0.96, P(X >= 1695) = 0.93558 to 5 decimals. (scipy.stats.binom.sf; floats)
 H5 the yield threshold: 3q/4 > 2/3 iff q > 8/9 (exact).
 H6 eraser table, two alternatives, port difference after a permutation pi on route A = sum_a M[a, pi(a)], with
    M_ab = E[s_A s_B 1(a_A = a, a_B = b, e_A = e_B)]; best |.| over the two bit permutations for the four listed
    preparations equals 1, 0, 0, 1/2. Computed by direct enumeration of the port weights [1 +- s s 1(c = c)]/2,
    not from the M formula; the M formula is then compared (H6b).
 H7 (reported) the win ceiling: the minimum of C_AB + C_BC + C_CA over the 216 assignments.
"""
import sys, os, json
from fractions import Fraction as F
from itertools import product
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
def contrasts(cs, ss):
    P = lambda M: sum(sum(ss[i] for i in M if cs[i] == c) ** 2 for c in set(cs))
    C = lambda i, j: F(P((i, j)) - P((i,)) - P((j,)), 2)
    return (C(1, 2), C(2, 0), C(0, 1))
vs = [v for v in product((1, -1), repeat=3) if v[0] * v[1] * v[2] == 1]
pts = set(); bad = 0; mins = F(9)
for cs in product(range(3), repeat=3):
    for ss in product((1, -1), repeat=3):
        x = contrasts(cs, ss); pts.add(x); mins = min(mins, sum(x))
        bad += any(1 + sum(a * b for a, b in zip(v, x)) < 0 for v in vs)
R['H1'] = {'pass': bad == 0, 'violations': bad, 'of': 216}
R['H2'] = {'pass': all(tuple(F(a) for a in v) in pts for v in vs) and (F(0), F(0), F(0)) in pts, 'distinct points': len(pts)}
vec = [(1, -1, 0), (0, 1, -1), (-1, 0, 1)]
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
cc = [F(dot(vec[i], vec[j]), 2) for i, j in ((1, 2), (2, 0), (0, 1))]   # (P_ij - P_i - P_j)/(2 sqrt(P_i P_j)) with P_i = 2
R['H3'] = {'pass': all(dot(v, v) == 2 for v in vec) and cc == [F(-1, 2)] * 3 and sum(cc) < -1, 'contrasts': [str(c) for c in cc]}
from scipy.stats import binom
p0 = 2 / 3 + 0.01; a = binom.sf(1694, 2400, p0); b = binom.sf(1693, 2400, p0); pw = binom.sf(1694, 2400, 0.75 * 0.96)
R['H4'] = {'pass': bool(a <= 0.000969 and b > 0.001 and round(pw, 5) == 0.93558), 'P(X>=1695)': a, 'P(X>=1694)': b, 'power': pw}
R['H5'] = {'pass': F(3, 4) * F(8, 9) == F(2, 3)}
# H6: a value is (a, e); route A accessible bit can be permuted (identity or flip).
def best(prep):
    # prep: list of (weight, (sA, aA, eA), (sB, aB, eB))
    res = {}
    for name, pi in (('id', lambda a: a), ('flip', lambda a: 1 - a)):
        diff = F(0); viaM = F(0)
        for w, (sA, aA, eA), (sB, aB, eB) in prep:
            same = (pi(aA), eA) == (aB, eB)
            plus = F(1 + sA * sB * same, 2); minus = F(1 - sA * sB * same, 2)
            diff += w * (plus - minus)
            viaM += w * sA * sB * (eA == eB) * (pi(aA) == aB)
        res[name] = (diff, viaM)
    return max(abs(v[0]) for v in res.values()), all(v[0] == v[1] for v in res.values())
preps = {
 'different accessible bits, same inaccessible': [(F(1), (1, 0, 0), (1, 1, 0))],
 'same, with a differing inaccessible copy': [(F(1), (1, 0, 0), (1, 1, 1))],
 'identical marks, fair random relative sign': [(F(1, 2), (1, 0, 0), (1, 0, 0)), (F(1, 2), (1, 0, 0), (-1, 0, 0))],
 'two independent uniform accessible bits': [(F(1, 4), (1, x, 0), (1, y, 0)) for x in (0, 1) for y in (0, 1)],
}
got = {k: best(v) for k, v in preps.items()}
R['H6'] = {'pass': [g[0] for g in got.values()] == [F(1), F(0), F(0), F(1, 2)], 'values': {k: str(v[0]) for k, v in got.items()}}
R['H6b'] = {'pass': all(g[1] for g in got.values())}
R['H7'] = {'pass': None, 'min of the sum over 216 assignments': str(mins), 'win ceiling (1 - min/3... ) as stated 2/3': str(F(1, 2) - mins / 6)}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps(R, indent=1, default=str))
