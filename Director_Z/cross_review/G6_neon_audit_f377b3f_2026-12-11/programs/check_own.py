"""Own check of four statements in Director G6's audit of the Gemini Neon
review (commit f377b3f, Director_G/reviews/gemini_neon_321/README.md, section
"Why the thermal witness is optimal" and the next). Written from the note's
text; G6's program was not read. Exact: sympy rationals and a symbol s, with
polynomials in s reduced modulo q(s) = s^4 - 4s^2 + 12s - 5 (the root is used
only through q). No float decides a predicate.

Conventions the note fixes: per copy A = X(x)Z, B = Z(x)X, C = Y(x)Y, D = A+B;
qubit order (A1, B1, A2, B2); stations (A1, A2) and (B1, B2).

Predicates, fixed before the first run:
 N1  D has eigenvalues 2, 0, 0, -2; the two rank-one projectors P+, P- have
     reduced state I/2 (maximally entangled).
 N2  the score W = K - V + 2S - 4 is, on each sector P_i (x) P_j, the scalar
     4*(1, 0, 0; 0, -1, -3; 0, -3, -5) in order (+, 0, -).
 N3  for the table P = [[a,b,c],[b,a,0],[c,0,0]], b = (1-s^4)/4, c = 1/2 - s,
     a = s - b: entries sum to 1; the lifted state sigma has <K> = s^4,
     <V> = (2s-1)^2, <D_1> = <D_2> = 2s and <W> = 0, each modulo q.
 N4  each copy marginal of sigma is Bell diagonal with weights
     {1/2, s/2, s/2, c} (as a multiset, modulo nothing: identically in s).
 N5  of the 256 Pauli coefficients of sigma - rho(s)(x)rho(s), exactly six
     are non-zero modulo q; they are C(x)Q and Q(x)C for Q in {I, A, B}; each
     has an odd number of Y at both stations.
 N6  control: with c replaced by c + 1/100 (a different table, b unchanged,
     a = 1/2 - b - c) N3's <W> = 0 still holds (the table stays on the face)
     but <D_1> = 2s fails. (A predicate that must fail on a changed input.)
"""
import sys, json, itertools
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
s = sp.symbols('s'); q = s**4 - 4*s**2 + 12*s - 5
red = lambda e: sp.rem(sp.expand(e), q, s)
I2 = sp.eye(2); X = sp.Matrix([[0,1],[1,0]]); Y = sp.Matrix([[0,-sp.I],[sp.I,0]]); Z = sp.Matrix([[1,0],[0,-1]])
kr = lambda *m: sp.kronecker_product(*m)
A = kr(X, Z); B = kr(Z, X); C = kr(Y, Y); D = A + B; I4 = sp.eye(4)
assert A*B == C
ev = D.eigenvals()
Pp = (D*D + 2*D)/8; Pm = (D*D - 2*D)/8; P0 = I4 - Pp - Pm
def red1(P): return sp.Matrix(2, 2, lambda i, j: sum(P[2*i+k, 2*j+k] for k in range(2)))
R['N1'] = bool(ev == {2: 1, -2: 1, 0: 2} and Pp*Pp == Pp and Pm*Pm == Pm and Pp.trace() == 1 and Pm.trace() == 1 and P0.trace() == 2
               and D*Pp == 2*Pp and D*Pm == -2*Pm and red1(Pp) == I2/2 and red1(Pm) == I2/2)
I16 = sp.eye(16)
K = kr(C, C); V = kr(D - I4, D - I4); S = kr(D, I4) + kr(I4, D); W = K - V + 2*S - 4*I16
PR = [Pp, P0, Pm]; coef = [[4, 0, 0], [0, -4, -12], [0, -12, -20]]
R['N2'] = bool(all(W*kr(PR[i], PR[j]) == coef[i][j]*kr(PR[i], PR[j]) for i in range(3) for j in range(3)))
rk = [1, 2, 1]
def lift(T): 
    M = sp.zeros(16, 16)
    for i in range(3):
        for j in range(3):
            if T[i][j] != 0: M += T[i][j]*kr(PR[i], PR[j])/(rk[i]*rk[j])
    return M
def table(c):
    b = (1 - s**4)/4; a = sp.Rational(1, 2) - b - c
    return [[a, b, c], [b, a, 0], [c, 0, 0]]
c0 = sp.Rational(1, 2) - s
T = table(c0); sig = lift(T)
E = lambda O, M: sp.expand((O*M).trace())
n3 = {'a_is_s_minus_b': sp.expand(T[0][0] - (s - (1 - s**4)/4)) == 0,
      'sum': sp.expand(sum(sum(r) for r in T) - 1) == 0,
      'K': red(E(K, sig) - s**4) == 0, 'V': red(E(V, sig) - (2*s - 1)**2) == 0,
      'D1': red(E(kr(D, I4), sig) - 2*s) == 0, 'D2': red(E(kr(I4, D), sig) - 2*s) == 0, 'W': red(E(W, sig)) == 0}
R['N3'] = bool(all(n3.values())); R['N3_parts'] = {k: bool(v) for k, v in n3.items()}
def marg1(M): return sp.Matrix(4, 4, lambda i, j: sum(M[4*i+k, 4*j+k] for k in range(4)))
def marg2(M): return sp.Matrix(4, 4, lambda i, j: sum(M[4*k+i, 4*k+j] for k in range(4)))
bell = [(I4 + e1*kr(X, X) + e2*kr(Y, Y) + e3*kr(Z, Z))/4 for (e1, e2, e3) in [(1,-1,1), (-1,1,1), (1,1,-1), (-1,-1,-1)]]
def bellw(M):
    w = [sp.expand((M*b).trace()) for b in bell]
    diag = sp.expand(M - sum((wi*b for wi, b in zip(w, bell)), sp.zeros(4, 4))) == sp.zeros(4, 4)
    return diag, w
target = sorted([sp.Rational(1, 2), s/2, s/2, c0], key=sp.default_sort_key)
d1, w1 = bellw(marg1(sig)); d2, w2 = bellw(marg2(sig))
R['N4'] = bool(d1 and d2 and sorted(w1, key=sp.default_sort_key) == [sp.expand(x) for x in target] and sorted(w2, key=sp.default_sort_key) == [sp.expand(x) for x in target])
R['N4_weights'] = [str(x) for x in w1]
rho = (I4 + s*D + s**2*C)/4; Delta = (sig - kr(rho, rho)).applyfunc(sp.expand)
PA = {'I': I2, 'X': X, 'Y': Y, 'Z': Z}; nz = []
for lab in itertools.product('IXYZ', repeat=4):
    P = kr(*[PA[l] for l in lab]); v = 0
    for i in range(16):
        for j in range(16):
            if P[j, i] != 0 and Delta[i, j] != 0: v += P[j, i]*Delta[i, j]
    v = red(v/16)
    if v != 0: nz.append((''.join(lab), str(sp.factor(v))))
names = {'YY': 'C', 'II': 'I', 'XZ': 'A', 'ZX': 'B'}
expect = sorted(['YY' + x for x in ('II', 'XZ', 'ZX')] + [x + 'YY' for x in ('II', 'XZ', 'ZX')])
oddY = all((l[0] + l[2]).count('Y') % 2 == 1 and (l[1] + l[3]).count('Y') % 2 == 1 for l, _ in nz)
R['N5'] = bool(sorted(l for l, _ in nz) == expect and oddY); R['N5_nonzero'] = nz
T2 = table(c0 + sp.Rational(1, 100)); sig2 = lift(T2)
R['N6'] = bool(red(E(W, sig2)) == 0 and red(E(kr(D, I4), sig2) - 2*s) != 0)
json.dump(R, fh, indent=1); fh.close()
print({k: v for k, v in R.items() if k[:2] in ('N1','N2','N3','N4','N5','N6')})
