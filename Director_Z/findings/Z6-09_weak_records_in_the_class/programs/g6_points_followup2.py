"""Second follow-up: G2 (g6_points.py) and G2a (g6_points_followup.py) both failed. Diagnosis before this run:
sympy leaves exp(2 i pi/N) and exp(i pi/N)^2 as unrelated atoms, so expand() cannot reach 0; the identity is
algebraic and is decided exactly by the minimal polynomial of the difference (an algebraic number is 0 iff its
minimal polynomial is x). Both failed runs are kept.
Predicate, fixed before this run:
 G2b for N = 2..12, minimal_polynomial(exp(i pi/N) cos(pi/N) - (1 + exp(2 i pi/N))/2, x) == x.
 G2c control with a forced failure: the same with cos(pi/N) replaced by cos(2 pi/N) is non-zero for N = 3..12
     (its minimal polynomial is not x).
"""
import sys, json
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}; x = sp.Symbol('x')
def mp(e): return sp.minimal_polynomial(e, x)
R['G2b'] = all(mp(sp.exp(sp.I*sp.pi/N)*sp.cos(sp.pi/N) - (1 + sp.exp(2*sp.I*sp.pi/N))/2) == x for N in range(2, 13))
R['G2c'] = all(mp(sp.exp(sp.I*sp.pi/N)*sp.cos(2*sp.pi/N) - (1 + sp.exp(2*sp.I*sp.pi/N))/2) != x for N in range(3, 13))
json.dump(R, fh, indent=1, default=str); fh.close(); print(json.dumps(R, default=str))
