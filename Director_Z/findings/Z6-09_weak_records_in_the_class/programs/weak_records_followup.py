"""Follow-up to weak_records.py, whose W1 failed. Diagnosis stated before this run: the write coin
Wc = [[1,1],[w,-w]] has the gain -w, which is an N-th root of unity only for even N; for odd N it is a root of
order 2N. The failure is the predicate's hypothesis ("gains N-th roots"), not the carrier's membership in the class.
The failed run is kept (runs/run1).

Predicates, fixed before this run, for N in {2, 3, 4, 5, 6, 8, 12}:
 W1a each of the three coins H, Wc, Wc* has columns of two unit-modulus gains, orthogonal columns, column norm^2 2
     (so each phase has A*A = 2 I): pass for every N.
 W1b the gains are roots of unity of order lcm(2, N) for every N; they are N-th roots exactly for the even N.
 W8  (new) the fringe is displaced, not only reduced: with a gain step g = conj(w)^r on S = 1 inserted before the
     last coin (a one-arc-per-vertex diagonal step is NOT a d = 2 step, so this is reported as outside the
     two-arc carrier and tested only as arithmetic): for N = 6, k = 2, j = 0, ov^2 = (3/4) w, and multiplying
     the S = 1 branch by conj(w) gives P(S=0) = (1 + 3/4)/2 = 7/8.
     Tested as the field identity Re(conj(w) * ov^2) = 3/4.
"""
import sys, json
import sympy as sp
from math import lcm
out = sys.argv[1]; fh = open(out, 'x'); R = {}; w = sp.Symbol('w')
det = {}
for N in (2, 3, 4, 5, 6, 8, 12):
    cyc = sp.Poly(sp.cyclotomic_poly(N, w), w)
    red = lambda e: sp.Poly(sp.expand(e), w).rem(cyc).as_expr()
    conj = lambda e: red(sp.Poly(sp.expand(e), w).as_expr().subs(w, w**(N - 1)))
    wb = red(w**(N - 1))
    coins = {'H': [[1, 1], [1, -1]], 'Wc': [[1, 1], [w, -w]], 'Wc*': [[1, wb], [1, -wb]]}
    a = True; ordN = True; ord2N = True
    for nm, M in coins.items():
        cols = [(M[0][c], M[1][c]) for c in (0, 1)]
        a &= all(red(conj(x)*x) == 1 for col in cols for x in col)
        a &= red(conj(cols[0][0])*cols[1][0] + conj(cols[0][1])*cols[1][1]) == 0
        ordN &= all(red(sp.expand(sp.Integer(1)*x)**N - 1) == 0 for col in cols for x in col)
        ord2N &= all(red(sp.expand(sp.Integer(1)*x)**lcm(2, N) - 1) == 0 for col in cols for x in col)
    det[N] = dict(W1a=bool(a), Nth=bool(ordN), lcm=bool(ord2N))
R['W1a'] = all(v['W1a'] for v in det.values())
R['W1b'] = all(v['lcm'] and (v['Nth'] == (N % 2 == 0)) for N, v in det.items()); R['detail'] = {str(k): v for k, v in det.items()}
N = 6; cyc = sp.Poly(sp.cyclotomic_poly(N, w), w); red = lambda e: sp.Poly(sp.expand(e), w).rem(cyc).as_expr()
conj = lambda e: red(sp.Poly(sp.expand(e), w).as_expr().subs(w, w**5))
ov2 = red(((1 + w)/2)**2); x = red(conj(w)*ov2)
R['W8'] = bool(red(ov2 - sp.Rational(3, 4)*w) == 0 and red((x + conj(x))/2 - sp.Rational(3, 4)) == 0)
json.dump(R, fh, indent=1); fh.close(); print(R)
