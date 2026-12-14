"""Follow-up to galois.py (written after its run 1; G7 FAILED and is kept: the control substituted
sqrt2 -> 3/2 after |psi|^2 had been simplified, and on those carriers the weights often contain no sqrt2).

Predicates (fixed before this run).
 H1 non-triviality: on the same 12 sampled carriers (same seed and construction), count end-vertex
    weights w with sigma(w) != w, t <= 5. G2/G4 are informative only if this count is > 0; report it.
 H2 non-trivial carriers: on H*diag(1, zeta8) (the HT family, N = 2, eighth roots), for t <= 8 from
    |0>, R_sigma = S3 on sigma(A), normalised, same dark vertices, and the number of sigma-moved
    weights is > 0.
 H3 control on amplitudes: substituting sqrt2 -> 3/2 in the AMPLITUDES (not a ring map respecting
    |.|) before squaring breaks normalisation on the HT family at some t <= 8.
Result file opened with 'x'.
"""
import sys, itertools, random
import sympy as sp
s2 = sp.sqrt(2); z8 = (1 + sp.I) / s2
def sx(e): return sp.expand(sp.sympify(e).xreplace({s2: -s2}))
def ab2(e): return sp.simplify(sp.expand(e * sp.conjugate(e)))
H = sp.Matrix([[1, 1], [1, -1]])
random.seed(20261211); N = 4
perms = list(itertools.permutations(range(N)))
def pm(p):
    M = sp.zeros(N, N)
    for i, j in enumerate(p): M[j, i] = 1
    return M
roots = [sp.expand(z8**k) for k in range(8)]
As = []
for _ in range(12):
    D = sp.diag(*[random.choice(roots) for _ in range(N)])
    As.append(sp.expand(pm(random.choice(perms)) * sp.kronecker_product(H, sp.eye(2)) * pm(random.choice(perms)) * D))
L = []; moved = tot = 0
for A in As:
    for v in range(N):
        psi = sp.zeros(N, 1); psi[v] = 1
        for t in range(1, 6):
            psi = sp.expand(A * psi / s2)
            for x in psi:
                w = ab2(x); tot += 1; moved += sp.simplify(sx(w) - w) != 0
L.append(f"H1 sampled carriers: sigma-moved weights {moved} of {tot}")
A = sp.expand(H * sp.diag(1, z8)); B = A.applyfunc(sx)
psi = sp.Matrix([1, 0]); phi = psi.copy(); ok = True; mv = 0; n = 0; ctrl = False
for t in range(1, 9):
    psi = sp.expand(A * psi / s2); phi = sp.expand(B * phi / s2)
    wS = [ab2(x) for x in psi]; wR = [ab2(sx(x)) for x in psi]; wB = [ab2(x) for x in phi]
    ok &= all(sp.simplify(a - b) == 0 for a, b in zip(wR, wB)) and sp.simplify(sum(wR) - 1) == 0 and all((a == 0) == (b == 0) for a, b in zip(wS, wR))
    for a in wS: n += 1; mv += sp.simplify(sx(a) - a) != 0
    c = sum(ab2(sp.expand(x).subs(s2, sp.Rational(3, 2))) for x in psi)
    ctrl |= sp.simplify(c - 1) != 0
L.append(f"H2 HT family t<=8: identity, normalisation, darkness {'PASS' if ok else 'FAIL'}; sigma-moved weights {mv} of {n}: {'PASS' if ok and mv > 0 else 'FAIL'}")
L.append(f"H3 control on amplitudes breaks normalisation: {'PASS' if ctrl else 'FAIL'}")
with open(sys.argv[1], 'x') as fh: fh.write("\n".join(L) + "\n")
print("\n".join(L))
