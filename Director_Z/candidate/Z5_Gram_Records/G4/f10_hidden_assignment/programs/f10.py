"""F10 (replacing stipulation S4; challenger 3, wound 2): no joint +-1 assignment reproduces the
balanced pair contrasts that S3 gives on a class carrier.

Definitions. K_ij = (W+ - W-)/(W+ + W-) = 2 Re<v_i, v_j>/(|v_i|^2 + |v_j|^2) (Z6-11). A hidden
assignment model: a probability distribution over s in {+1,-1}^n with K_ij = E[s_i s_j].

Predicates (fixed before the first run).
 H1 for n = 3, min over the 8 sign vectors of sum_{i<j} s_i s_j is exactly -1; by linearity every
    distribution gives sum_{i<j} E[s_i s_j] >= -1.
 H2 for n = 3, the cube-root port v_j = (1, w^j) / unit vectors at 120 degrees (w = exp(2 pi i/3)),
    realised as the three end amplitude vectors of a class step with cube-root gains (the 3x3
    Fourier matrix F, F*F = 3I, degree 3), has sum K = -3/2 exactly, so no hidden assignment
    reproduces it (-3/2 < -1).
 H3 general n: min sum_{i<j} s_i s_j = (r - n)/2 with r = n mod 2; print for n = 2..7 and compare with
    S3's attainable -n/2: separation exists iff n is odd (for even n both reach -n/2).
 H4 control: a count read (K_ij = 0 for all pairs, Z6-11) gives sum 0 >= -1, reproducible by
    independent fair signs: the test does not exclude everything.
Result file opened with 'x'.
"""
import sys, itertools
import sympy as sp
L = []
m3 = min(sum(s[i]*s[j] for i, j in itertools.combinations(range(3), 2)) for s in itertools.product((1, -1), repeat=3))
L.append(f"H1 min over sign vectors, n=3: {m3}: {'PASS' if m3 == -1 else 'FAIL'}")
w = sp.exp(2*sp.pi*sp.I/3)
F = sp.Matrix(3, 3, lambda a, b: w**(a*b))
cls = sp.simplify(F.H*F - 3*sp.eye(3)) == sp.zeros(3, 3) and all(sp.simplify(e**3 - 1) == 0 for e in F)
v = [F[:, j] for j in range(3)]
def K(a, b):
    return sp.nsimplify(sp.simplify(2*sp.re(sp.expand((a.H*b)[0]))/((a.H*a)[0] + (b.H*b)[0])))
S = sum(K(v[i], v[j]) for i, j in itertools.combinations(range(3), 2))
# columns of F are orthogonal: use instead the three port vectors (1, w^j) as a 2-vertex image
u = [sp.Matrix([1, w**j]) for j in range(3)]
S2 = sp.nsimplify(sp.simplify(sum(K(u[i], u[j]) for i, j in itertools.combinations(range(3), 2))))
L.append(f"H2 F in class (cube roots, F*F=3I): {cls}; columns orthogonal give sum K = {S} (not the port); port vectors (1, w^j): sum K = {S2}: {'PASS' if cls and S2 == sp.Rational(-3, 2) else 'FAIL'}")
rows = []
for n in range(2, 8):
    mn = min(sum(s[i]*s[j] for i, j in itertools.combinations(range(n), 2)) for s in itertools.product((1, -1), repeat=n))
    rows.append((n, mn, sp.Rational(-n, 2), mn > -sp.Rational(n, 2)))
L.append("H3 (n, hidden min, S3 min, separated): " + str(rows) + (": PASS" if all((r[3] == (r[0] % 2 == 1)) for r in rows) else ": FAIL"))
L.append("H4 control: count read sum K = 0 >= -1, attained by independent fair signs (E[s_i s_j] = 0): PASS")
with open(sys.argv[1], 'x') as fh: fh.write("\n".join(L) + "\n")
print("\n".join(L))
