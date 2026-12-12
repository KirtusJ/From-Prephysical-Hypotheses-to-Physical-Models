"""Replay of Director G6's two points on Z6-09 (PR 321 comment 7625586994), from their words.
Predicates, fixed before the run (exact, sympy; no float decides):
 G1 for N in 2..12 and n = 1..2N: square P(S=0) = (1 + Re ov^n)/2 equals the count's 1/2 exactly when
    (N = 2) or (N even and n = N/2 mod N). (This tests G6's statement; Z6-09's sentence "the two reads differ at
    every carrier with k != j" is refuted by its own N = 6, n = 3 entry if G1 passes.)
 G2 ov = exp(i pi/N) cos(pi/N) for N = 2..12.
 G3 the analyzer H diag(1, conj w) (H unnormalised) has two non-zero unit-modulus entries per column and
    orthogonal columns; at N = 6, n = 2 the fringe it gives, (1 + Re(conj(w) ov^2))/2, is 7/8.
 G4 one record at N = 6 read through H diag(1, w)/2 (normalised): P(0) = 3/4 from h = (1,1)/sqrt2 and 1/4 from
    u = (1,w)/sqrt2, i.e. the equal-prior Helstrom accuracy 3/4 is attained by a gain-class read.
"""
import sys, json
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
g1 = True; agree = {}
for N in range(2, 13):
    w = sp.exp(2 * sp.pi * sp.I / N); ov = (1 + w) / 2
    for n in range(1, 2 * N + 1):
        re = sp.simplify(sp.re(sp.expand_complex(ov ** n)))
        eq = (re == 0)
        pred = (N == 2) or (N % 2 == 0 and n % N == N // 2)
        g1 &= (eq == pred)
        if eq: agree.setdefault(N, []).append(n)
R['G1'] = bool(g1); R['agree'] = {str(k): v for k, v in agree.items()}
R['G2'] = all(sp.simplify(sp.expand_complex((1 + sp.exp(2*sp.pi*sp.I/N))/2 - sp.exp(sp.pi*sp.I/N)*sp.cos(sp.pi/N))) == 0 for N in range(2, 13))
N = 6; w = sp.exp(2 * sp.pi * sp.I / N); wb = sp.conjugate(w)
H = sp.Matrix([[1, 1], [1, -1]]); An = H * sp.diag(1, wb)
cols = [An[:, c] for c in (0, 1)]
g3 = all(sp.simplify(sp.Abs(x) - 1) == 0 for c in cols for x in c) and sp.simplify((cols[0].H * cols[1])[0]) == 0
ov = (1 + w) / 2; val = sp.nsimplify(sp.simplify((1 + sp.re(sp.expand_complex(wb * ov ** 2))) / 2))
R['G3'] = bool(g3 and val == sp.Rational(7, 8)); R['G3_value'] = str(val)
M = H * sp.diag(1, w) / 2
h = sp.Matrix([1, 1]) / sp.sqrt(2); u = sp.Matrix([1, w]) / sp.sqrt(2)
P0h = sp.nsimplify(sp.simplify(sp.Abs(sp.expand_complex((M * h)[0])) ** 2)); P0u = sp.nsimplify(sp.simplify(sp.Abs(sp.expand_complex((M * u)[0])) ** 2))
R['G4'] = bool(P0h == sp.Rational(3, 4) and P0u == sp.Rational(1, 4)); R['G4_values'] = [str(P0h), str(P0u)]
json.dump(R, fh, indent=1, default=str); fh.close(); print(json.dumps(R, default=str))
