"""Follow-up to f10.py (written after run 1; H2 FAILED and is kept: (a) the class test on the
Fourier matrix used exp(2 pi i/3) and sympy did not simplify; (b) the port vectors were guessed as
(1, w^j) instead of Z6-11's arm amplitudes w^j).

Predicates (fixed before this run).
 H2a F (3x3, entries w^(ab), w = (-1 + i sqrt3)/2) is a class step: cube-root gains, degree 3, F*F = 3I.
 H2b the three arm amplitudes reaching one end vertex of F from a uniform launch over the three
    columns' arms -- taken as Z6-11's arm vectors v_j = F[1, j] = w^j (one-dimensional) -- give
    K_ij = -1/2 for each pair and sum K = -3/2 exactly, below the hidden-assignment floor -1.
Result file opened with 'x'.
"""
import sys, itertools
import sympy as sp
w = (-1 + sp.I*sp.sqrt(3))/2
F = sp.Matrix(3, 3, lambda a, b: sp.expand(w**(a*b)))
ok = all(sp.expand(e**3) == 1 for e in F) and sp.expand(F.H*F - 3*sp.eye(3)) == sp.zeros(3, 3)
L = [f"H2a F in class (cube roots, degree 3, F*F = 3I): {'PASS' if ok else 'FAIL'}"]
v = [F[1, j] for j in range(3)]
def K(a, b): return sp.nsimplify(sp.expand(2*sp.re(sp.expand(sp.conjugate(a)*b))/(sp.expand(a*sp.conjugate(a)) + sp.expand(b*sp.conjugate(b)))))
Ks = [K(v[i], v[j]) for i, j in itertools.combinations(range(3), 2)]
L.append(f"H2b K = {Ks}, sum {sum(Ks)}: {'PASS' if sum(Ks) == sp.Rational(-3, 2) else 'FAIL'}")
with open(sys.argv[1], 'x') as fh: fh.write("\n".join(L) + "\n")
print("\n".join(L))
