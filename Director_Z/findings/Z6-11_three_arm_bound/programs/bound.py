"""Z6-11: lower bound on the sum of balanced pair contrasts under the square. Predicates fixed before the first run.
K_ij = 2 Re<v_i, v_j> / (|v_i|^2 + |v_j|^2) for non-zero vectors v_i (amplitudes, or amplitude times record vector).
Claim: sum_{i<j} K_ij >= -n/2, with equality for equal norms and sum of unit vectors 0.
Proof route: K_ij = t_ij c_ij with c the real correlation matrix (PSD, unit diagonal) and t_ij = 2 a_i a_j/(a_i^2+a_j^2);
if T = [t_ij] (unit diagonal) is PSD then <T, c> >= 0, i.e. 2 sum_{i<j} K_ij + n >= 0.
 B1 (exact, n = 3): det T * (a1^2+a2^2)^2 (a1^2+a3^2)^2 (a2^2+a3^2)^2 is a polynomial in a1, a2, a3 that sympy factors
    into a product of squares and positive factors; the 2x2 minors 1 - t_ij^2 = ((a_i^2-a_j^2)/(a_i^2+a_j^2))^2 >= 0.
    (Together: T is PSD for n = 3.) Print the factorisation before judging it.
 B2 (exact): phases 1, w, w^2 at equal norms give sum K = -3/2; phases 1, i, -1, -i give -2 for n = 4.
 B3 (exact rationals): 3000 random triples of Gaussian-rational vectors in C^2 (seed 7), and 1000 quadruples:
    sum K >= -n/2 in exact rational arithmetic; record the minimum found.
 B4 control (forced failure): the non-realisable "correlation" c_ij = -1 for all pairs with t = 1 gives -3 < -3/2.
"""
import sys, json, random, itertools
import sympy as sp
from fractions import Fraction as Fr
out = sys.argv[1]; fh = open(out, 'x'); R = {}
a1, a2, a3 = sp.symbols('a1 a2 a3', positive=True)
A = [a1, a2, a3]
t = {(i, j): 2*A[i]*A[j]/(A[i]**2 + A[j]**2) for i in range(3) for j in range(3) if i < j}
T = sp.Matrix(3, 3, lambda i, j: 1 if i == j else t[(min(i, j), max(i, j))])
den = ((a1**2+a2**2)*(a1**2+a3**2)*(a2**2+a3**2))**2
poly = sp.factor(sp.cancel(T.det()*den))
R['B1_factor'] = str(poly)
minors = [sp.factor(1 - t[k]**2) for k in t]
R['B1_minors'] = [str(m) for m in minors]
w = sp.exp(2*sp.pi*sp.I/3)
def Ksum(vs):
    s = 0
    for i, j in itertools.combinations(range(len(vs)), 2):
        s += 2*sp.re(sp.expand_complex(vs[i]*sp.conjugate(vs[j]))) / (sp.Abs(vs[i])**2 + sp.Abs(vs[j])**2)
    return sp.nsimplify(sp.simplify(s))
R['B2'] = bool(Ksum([1, w, w**2]) == sp.Rational(-3, 2) and Ksum([1, sp.I, -1, -sp.I]) == -2)
random.seed(7)
def rq(): return Fr(random.randint(-9, 9), random.randint(1, 5))
def vec(): 
    while True:
        v = [(rq(), rq()), (rq(), rq())]
        if any(x != 0 or y != 0 for x, y in v): return v
def ip(u, v): return sum(x1*x2 + y1*y2 for (x1, y1), (x2, y2) in zip(u, v))  # Re <u, v>
def KS(vs):
    return sum(2*ip(vs[i], vs[j]) / (ip(vs[i], vs[i]) + ip(vs[j], vs[j])) for i, j in itertools.combinations(range(len(vs)), 2))
m3 = min(KS([vec() for _ in range(3)]) for _ in range(3000)); m4 = min(KS([vec() for _ in range(4)]) for _ in range(1000))
R['B3_min3'] = str(m3); R['B3_min4'] = str(m4); R['B3'] = bool(m3 >= Fr(-3, 2) and m4 >= -2)
R['B4'] = bool(3*(-1) < Fr(-3, 2))
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R, indent=1))
