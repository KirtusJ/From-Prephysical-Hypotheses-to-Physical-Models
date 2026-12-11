"""Own check of G6's scalar_read note (README.md and proof.md at ad73da1), written from the text only.
Real dyadic sector: states are integer vectors a of m modes with sum a_i^2 = N = 2^t; the coordinate is a_i/sqrt(N),
identified here by its squared value q = a_i^2 / N (a reduced rational). This check ASSUMES what G6 derives first
(port independence and sign insensitivity of g = f - beta: the swap argument of proof.md), so the unknown is one
function g(q) with g(0) = 0, and each state gives sum_i g(q_i) = C. Exact rationals throughout.

Predicates, fixed before the first run:
 K1 (six modes force the square, finite levels) with m = 6 and all states at levels t = 0..T (T = 6, N <= 64): the
    solution space of {g(0) = 0, sum g(q_i) = C for every state} in the unknowns (C, g(q) for every attained q) is
    one-dimensional and spanned by g(q) = q, C = 1.
 K1b the same with T = 8 (N <= 256).
 K2 (five modes leave a rival) with m = 5 and T = 8: the solution space has dimension >= 2, and G6's rival
    (h_0 = 1, h_1 = 1/2, h_2 = 1/4, h_t = (1 - h_{t-2})/4, assigned at the least level of an odd numerator; 0 at a
    blank) satisfies every five-mode equation with C = 1, is positive at every attained q > 0, and gives 3/16 at
    both q = 9/16 and q = 1/16.
 K3 (residue read) for every six-mode state at even level t = 2, 4, 6, 8 (N = 4, 16, 64, 256), the number of
    coordinates with a_i != 0 mod 3 is 1 or 4; and the two states (1,6,3,3,3,0)/8, (1,7,3,2,1,0)/8 give first-port
    residue probabilities 1 and 1/4 and square 1/64 in both.
 K4 control with a forced failure: dropping every state at level t = 6 from K1 (keeping t <= 5 only) leaves the
    six-mode solution space of dimension >= 2 (G6's base needs the eighth grid, N = 64).
"""
import sys, json, itertools
from fractions import Fraction as Fr
from math import isqrt
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
def multisets(m, N):
    # nonincreasing tuples of nonnegative integers of length m with sum of squares N
    res = []
    def rec(prefix, left, maxv):
        if len(prefix) == m:
            if left == 0: res.append(tuple(prefix))
            return
        for v in range(min(maxv, isqrt(left)), -1, -1):
            rec(prefix + [v], left - v * v, v)
    rec([], N, isqrt(N)); return res
def system(m, levels):
    states = []
    for t in levels:
        N = 2 ** t
        for a in multisets(m, N): states.append([Fr(v * v, N) for v in a])
    qs = sorted({q for s in states for q in s})
    idx = {q: i + 1 for i, q in enumerate(qs)}          # column 0 = C
    rows = []
    for s in states:
        r = [0] * (len(qs) + 1); r[0] = -1
        for q in s: r[idx[q]] += 1
        rows.append(r)
    z = [0] * (len(qs) + 1); z[idx[Fr(0)]] = 1; rows.append(z)
    M = sp.Matrix(rows)
    ns = M.nullspace()
    return qs, ns, len(states)
def check_square(qs, ns):
    if len(ns) != 1: return False
    v = ns[0]; v = v / v[0]
    return all(v[i + 1] == sp.Rational(q.numerator, q.denominator) for i, q in enumerate(qs))
qs, ns, n6 = system(6, range(0, 7)); R['K1'] = check_square(qs, ns); R['K1_info'] = dict(states=n6, unknowns=len(qs) + 1, null=len(ns))
qs, ns, n6b = system(6, range(0, 9)); R['K1b'] = check_square(qs, ns); R['K1b_info'] = dict(states=n6b, unknowns=len(qs) + 1, null=len(ns))
qs5, ns5, n5 = system(5, range(0, 9))
def least_level(q):
    # q = a^2 / 2^t reduced: denominator 2^k; G6's level t is the least t with a odd: q = m^2/2^t, m odd
    d = q.denominator; k = d.bit_length() - 1
    return k
h = {0: Fr(1), 1: Fr(1, 2), 2: Fr(1, 4)}
for t in range(3, 12): h[t] = (1 - h[t - 2]) / 4
def hval(q): return Fr(0) if q == 0 else h[least_level(q)]
ok5 = True
for t in range(0, 9):
    for a in multisets(5, 2 ** t):
        ok5 &= sum(hval(Fr(v * v, 2 ** t)) for v in a) == 1
pos = all(hval(q) > 0 for q in qs5 if q > 0)
R['K2'] = bool(len(ns5) >= 2 and ok5 and pos and hval(Fr(9, 16)) == Fr(3, 16) and hval(Fr(1, 16)) == Fr(3, 16))
R['K2_info'] = dict(states=n5, null=len(ns5), rival_normalised=bool(ok5), rival_positive=bool(pos))
k3 = True; counts = {}
for t in (2, 4, 6, 8):
    for a in multisets(6, 2 ** t):
        c = sum(1 for v in a if v % 3); counts[c] = counts.get(c, 0) + 1; k3 &= c in (1, 4)
def residue_p1(a):
    nz = [i for i, v in enumerate(a) if v % 3]; return Fr(1, len(nz)) if 0 in nz else Fr(0)
A = (1, 6, 3, 3, 3, 0); B = (1, 7, 3, 2, 1, 0)
k3 &= sum(v * v for v in A) == 64 and sum(v * v for v in B) == 64
k3 &= residue_p1(A) == 1 and residue_p1(B) == Fr(1, 4)
R['K3'] = bool(k3); R['K3_counts'] = {str(k): v for k, v in counts.items()}
qs4, ns4, _ = system(6, range(0, 6)); R['K4'] = len(ns4) >= 2; R['K4_info'] = dict(null=len(ns4))
json.dump(R, fh, indent=1, default=str); fh.close(); print(json.dumps(R, default=str))
