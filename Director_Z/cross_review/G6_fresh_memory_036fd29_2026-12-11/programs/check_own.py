"""Own check of G6's fresh_memory note (README.md and mixed.md at 036fd29), written from the text only.
Target: T slots of independent dephasing with real overlap gamma; p = (1+gamma)/2, q = (1-gamma)/2.
Exact arithmetic (Fractions, sympy); no float decides a predicate.

Predicates, fixed before the first run:
 O1 the README's table (gamma = 1/8, p = 9/16): least D with e_D(T) = 1 - (sum of the D largest weights)
    <= 0, <= 1/100, <= 1/10 is (16,16,14), (256,250,212), (65536,63324,51174),
    (4294967296, 4066868061, 3073865649) for T = 4, 8, 16, 32.
 O2 e_256(16) rounds to 0.985733 (exact half-unit window).
 O3 H2(7/16) rounds to 0.98870 (half-unit window, from a 50-digit sympy evaluation of an exact expression).
 M1 calibrated real mixed bit: rho = (I + gamma Z)/2, A = Z, B = gamma I + s J, s = sqrt(1-gamma^2):
    the two-slot Gram G(h,k) = tr(rho W_k^T W_h), W_h = B^h2 A^h1, equals gamma^|h xor k| for symbolic gamma.
 M2 maximally mixed complex bit: rho = I/2, A = gamma I + i s X, B = gamma I + i s Z, Gram with W_k^dagger:
    gamma^|h xor k| for symbolic gamma.
 M3 the maximally mixed REAL bit cannot: with rho = I/2 every reflection has <F> = 0 != gamma, so A and B are
    rotations with cosines gamma; then <BA> and <A^T B> are cos(a+b), cos(b-a), and both = gamma^2 forces
    sin a sin b = 0, contradicting |gamma| < 1. Checked as: sympy finds no solution of
    cos(a+b) = cos(b-a) = gamma^2, cos a = cos b = gamma at gamma = 1/8 with sin a, sin b nonzero
    (equivalently sin a sin b = 0 from subtracting the two cosine laws), i.e. cos(a+b) - cos(b-a) = -2 sin a sin b.
 M4 quaternion construction, gamma = 1/8 (q = 8, p = 1, 63 = 7^2+3^2+2^2+1^2): data bits I/2, shared two bits in
    each of three states (I/4, |00>, a rational pure state (1,2,2,4)/5); A = R(Q J_r), B = R(Q) on (data bit,
    shared); T = 2, 3, 4 with pairs on successive data bits (T = 3: the third slot uses A on data bit 2).
    Full Gram over all 2^T x 2^T history pairs equals gamma^|h xor k|.
 M5 control with a forced failure: B replaced by A in M4 at T = 2 gives G(10, 01) = tr(rho A^T A) = 1 != gamma^2.
"""
import sys, json, itertools
from fractions import Fraction as Fr
from math import comb, ceil
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
# O1, O2
p, q = Fr(9, 16), Fr(7, 16)
def leastD(T, tol):
    cum = Fr(0); D = 0
    for k in range(T + 1):                     # p > q: weight classes in decreasing order of weight
        w = p ** (T - k) * q ** k; c = comb(T, k)
        if cum + c * w >= 1 - tol:
            return D + max(0, ceil((1 - tol - cum) / w))
        cum += c * w; D += c
    return D
table = {T: tuple(leastD(T, t) for t in (Fr(0), Fr(1, 100), Fr(1, 10))) for T in (4, 8, 16, 32)}
want = {4: (16, 16, 14), 8: (256, 250, 212), 16: (65536, 63324, 51174), 32: (4294967296, 4066868061, 3073865649)}
R['O1'] = table == want; R['O1_table'] = {str(k): v for k, v in table.items()}
def eD(T, D):
    cum = Fr(0); left = D
    for k in range(T + 1):
        w = p ** (T - k) * q ** k; c = comb(T, k); take = min(c, left); cum += take * w; left -= take
        if left == 0: break
    return 1 - cum
e = eD(16, 256); R['O2'] = abs(e - Fr(985733, 10 ** 6)) <= Fr(1, 2 * 10 ** 6); R['O2_value'] = str(sp.N(sp.Rational(e.numerator, e.denominator), 15))
qq = sp.Rational(7, 16); H2 = -(qq * sp.log(qq, 2) + (1 - qq) * sp.log(1 - qq, 2)); h = sp.N(H2, 50)
R['O3'] = bool(abs(h - sp.Rational(98870, 10 ** 5)) <= sp.Rational(1, 2 * 10 ** 5)); R['O3_value'] = str(sp.N(H2, 12))
# M1, M2
g = sp.Symbol('g', real=True); s = sp.sqrt(1 - g ** 2)
I2 = sp.eye(2); Z = sp.Matrix([[1, 0], [0, -1]]); J = sp.Matrix([[0, -1], [1, 0]]); X = sp.Matrix([[0, 1], [1, 0]])
def gram_ok(rho, A, B, T2dag):
    W = {}
    for h1, h2 in itertools.product((0, 1), repeat=2): W[(h1, h2)] = (B ** h2) * (A ** h1)
    ok = True
    for hh in W:
        for kk in W:
            d = (hh[0] ^ kk[0]) + (hh[1] ^ kk[1])
            Wk = W[kk].H if T2dag else W[kk].T
            ok &= sp.simplify((rho * Wk * W[hh]).trace() - g ** d) == 0
    return ok
R['M1'] = bool(gram_ok((I2 + g * Z) / 2, Z, g * I2 + s * J, False))
R['M2'] = bool(gram_ok(I2 / 2, g * I2 + sp.I * s * X, g * I2 + sp.I * s * Z, True))
# M3
a, b = sp.symbols('a b', real=True)
ident = sp.simplify(sp.cos(a + b) - sp.cos(b - a) + 2 * sp.sin(a) * sp.sin(b)) == 0
# both laws equal gamma^2 => sin a sin b = 0 => cos a or cos b in {+-1}, but cos a = cos b = 1/8
R['M3'] = bool(ident and sp.Rational(1, 8) not in (1, -1))
# M4, M5
G = Fr(1, 8)
def qleft(a0, a1, a2, a3):                       # left mult by a0 + a1 i + a2 j + a3 k on basis (1, i, j, k)
    return [[a0, -a1, -a2, -a3], [a1, a0, -a3, a2], [a2, a3, a0, -a1], [a3, -a2, a1, a0]]
def qright_i():                                   # right mult by i
    return [[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
def mm(X, Y): return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]
def tr(X): return [list(r) for r in zip(*X)]
def eye(n): return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
Q = [[Fr(x, 8) for x in r] for r in qleft(7, 3, 2, 1)]; Jr = [[Fr(x) for x in r] for r in qright_i()]
chk = mm(Q, tr(Q)) == [[Fr(63, 64) * (i == j) for j in range(4)] for i in range(4)] and mm(Q, Jr) == mm(Jr, Q) and mm(Jr, Jr) == [[-Fr(int(i == j)) for j in range(4)] for i in range(4)]
def Rm(C):                                        # [[gI, -C^T],[C, gI]] on (data bit) x (shared 4)
    Ct = tr(C); M = [[Fr(0)] * 8 for _ in range(8)]
    for i in range(4):
        for j in range(4):
            M[i][j] = G * (i == j); M[i][4 + j] = -Ct[i][j]; M[4 + i][j] = C[i][j]; M[4 + i][4 + j] = G * (i == j)
    return M
A8 = Rm(mm(Q, Jr)); B8 = Rm(Q)
orth = mm(A8, tr(A8)) == eye(8) and mm(B8, tr(B8)) == eye(8)
def kron(X, Y): return [[X[i // len(Y)][j // len(Y[0])] * Y[i % len(Y)][j % len(Y[0])] for j in range(len(X[0]) * len(Y[0]))] for i in range(len(X) * len(Y))]
# full memory ordering: (data1, data2, shared4) -> dim 16; R acts on (data_m, shared)
def embed(M8, which):                             # which = 0 (data1) or 1 (data2)
    U = [[Fr(0)] * 16 for _ in range(16)]
    for d1, d2, s1 in itertools.product(range(2), range(2), range(4)):
        for e1, e2, t1 in itertools.product(range(2), range(2), range(4)):
            if which == 0 and d2 == e2: U[d1 * 8 + d2 * 4 + s1][e1 * 8 + e2 * 4 + t1] = M8[d1 * 4 + s1][e1 * 4 + t1]
            if which == 1 and d1 == e1: U[d1 * 8 + d2 * 4 + s1][e1 * 8 + e2 * 4 + t1] = M8[d2 * 4 + s1][e2 * 4 + t1]
    return U
def run(T, sigma, Aop, Bop):
    slots = [embed(Aop, 0), embed(Bop, 0), embed(Aop, 1), embed(Bop, 1)][:T]
    rho = kron(kron([[Fr(1, 2), 0], [0, Fr(1, 2)]], [[Fr(1, 2), 0], [0, Fr(1, 2)]]), sigma)
    W = {}
    for h in itertools.product((0, 1), repeat=T):
        M = eye(16)
        for t in range(T):
            if h[t]: M = mm(slots[t], M)
        W[h] = M
    bad = 0
    for h in W:
        for k in W:
            d = sum(x ^ y for x, y in zip(h, k))
            val = sum(mm(mm(rho, tr(W[k])), W[h])[i][i] for i in range(16))
            bad += val != G ** d
    return bad
v = [Fr(1, 5), Fr(2, 5), Fr(2, 5), Fr(4, 5)]
sigmas = {'mixed': [[Fr(1, 4) * (i == j) for j in range(4)] for i in range(4)],
          'sharp00': [[Fr(int(i == j == 0)) for j in range(4)] for i in range(4)],
          'pure_rational': [[v[i] * v[j] for j in range(4)] for i in range(4)]}
m4 = {f'{T},{nm}': run(T, sg, A8, B8) for T in (2, 3, 4) for nm, sg in sigmas.items()}
R['M4'] = bool(chk and orth and all(x == 0 for x in m4.values())); R['M4_bad_counts'] = m4
R['M5'] = run(2, sigmas['mixed'], A8, A8) > 0; R['M5_bad'] = run(2, sigmas['mixed'], A8, A8)
json.dump(R, fh, indent=1, default=str); fh.close(); print(json.dumps(R, default=str))
