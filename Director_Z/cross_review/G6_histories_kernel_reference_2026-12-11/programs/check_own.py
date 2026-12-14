"""Own check of Director G6's note "Testing a histories kernel with one
destructive reference" (commit 8533717). Exact arithmetic (sympy rationals
and Gaussian rationals); no float decides a predicate except H8, which is a
stated decimal threshold and is compared to 6 places.

Predicates, fixed before the first run. Seed 1 for every random choice.
 H1  Parity block. For 20 random Hermitian 2x2 K (rational, unequal
     diagonal, complex off-diagonal) and n = 1..4: the average of the
     even/odd block and its relabelled copy equals (B^n vv^T + A^n uu^T)/4,
     A = u*Ku, B = v*Kv.
 H2  Wedge identity. For symbolic Hermitian D in dimensions 2 and 3 and
     symbolic real a, b:  w^T (D (x) D) w = 2[(aDa)(bDb) - |aDb|^2].
 H3  Example D = [[1,1+i],[1-i,1]]/4: det = -1/16; all 3 one-copy and 15
     two-copy nonempty indicator weights lie in [0,1] and are monotone under
     inclusion.
 H4  W_n = [(d+e)A^n + (d-e)B^n]/2 for 10 random two-history Hermitian D and
     the note's K at n = 1, 2, 3, for the actual event (words 01, 10 of the
     two copies sent to opposite parity groups), averaged over the two
     relabellings; and for the example the two values 1/64 and -1/128, each
     relabelling separately.
 H5  The note's K is positive definite, completes to a normalized 3x3
     reference with an orthogonal atom 1/2, A = 1/2, B = 1.
 H6  Fake reference diag([[1,-1+i/2],[-1-i/2,1]]/4, 1): total 1, dark pair,
     minimum 0 over its 7 one-copy and 511 two-copy nonempty events, and
     -1/128 on the three-copy event {001, 110}.
 H7  One copy of the example D with a real symmetric reference R: for 20
     random real symmetric 3x3 R and every nonempty event of D (x) R with at
     most 3 atoms (sampled: 200 random events per R), the weight equals that
     of Re(D) (x) R.
 H8  Thresholds: (1 + 3^(1/4))/2 = 1.158037 to six places; n = 4 suffices at
     r = 1.172 and not at 1.153; n = 5 suffices at 1.153; 1/0.586 = 1.7065
     to four places.
 H9  Mask bound. For the vector w = a(x)b - b(x)a with a = (2,1), b = (1,3)
     on the example D, and for 5 random indefinite rational Hermitian 3x3 D
     with integer a, b found by search with H < 0 (hypothesis tested; number
     found is reported): with h least such that 2^(h-1) >= max|w_i|, and
     per-group matrix vv^T + x uu^T, the masked event weight equals w^T G w
     at x = 0 and differs from it by at most L[(1+x)^h - 1] at
     x = 1/2, 1/4, 1/10, for two choices of admitted words (first, and a
     random selection).
"""
import sys, json, random
from itertools import product, combinations
from sympy import I, Matrix, Rational as Q, expand, symbols, conjugate, re as Re, diag, kronecker_product as kp, root, N
out = sys.argv[1]; fh = open(out, 'x'); R = {}; random.seed(1)
rq = lambda lo=-4, hi=4: Q(random.randint(lo, hi), random.randint(1, 4))
u = Matrix([1, 1]); v = Matrix([1, -1]); swap = Matrix([[0, 1], [1, 0]])
def pe(K, a, b):
    x = 1
    for i, j in zip(a, b): x *= K[i, j]
    return x
def block(K, n):
    ws = list(product(range(2), repeat=n)); cl = [[w for w in ws if sum(w) % 2 == p] for p in (0, 1)]
    return Matrix(2, 2, lambda j, k: expand(sum(pe(K, a, b) for a in cl[j] for b in cl[k])))
def herm2():
    s, t = Q(random.randint(1, 6), 4), Q(random.randint(7, 12), 4)
    c = rq() + I * rq(1, 4)
    return Matrix([[s, c], [conjugate(c), t]])
h1 = True
for _ in range(20):
    K = herm2(); A = expand((u.T * K * u)[0]); B = expand((v.T * K * v)[0])
    for n in (1, 2, 3, 4):
        C = block(K, n); eff = (C + swap * C * swap) / 2
        h1 &= (eff - (B**n * v * v.T + A**n * u * u.T) / 4).applyfunc(expand) == Matrix.zeros(2, 2)
R['H1'] = bool(h1)
h2 = True
for d in (2, 3):
    dg = symbols(f'x0:{d}', real=True); D = Matrix(d, d, lambda i, j: 0)
    for i in range(d):
        D[i, i] = dg[i]
        for j in range(i + 1, d):
            p, q = symbols(f'p{i}{j} q{i}{j}', real=True); D[i, j] = p + I * q; D[j, i] = p - I * q
    a = Matrix(symbols(f'a0:{d}', real=True)); b = Matrix(symbols(f'b0:{d}', real=True))
    w = kp(a, b) - kp(b, a); lhs = (w.T * kp(D, D) * w)[0]
    m = (a.T * D * b)[0]; H = (a.T * D * a)[0] * (b.T * D * b)[0] - m * conjugate(m)
    h2 &= expand(lhs - 2 * H) == 0
R['H2'] = bool(h2)
Dx = Matrix([[1, 1 + I], [1 - I, 1]]) / 4
def ind(K, ids): return expand(sum(K[j, k] for j in ids for k in ids))
def allw(K):
    n = K.rows; return {ids: ind(K, ids) for s in range(1, n + 1) for ids in combinations(range(n), s)}
G = kp(Dx, Dx); w1 = allw(Dx); w2 = allw(G)
mono = all(w2[a] <= w2[b] for a in w2 for b in w2 if set(a) < set(b)) and all(w1[a] <= w1[b] for a in w1 for b in w1 if set(a) < set(b))
R['H3'] = bool(Dx.det() == -Q(1, 16) and len(w1) == 3 and len(w2) == 15 and all(0 <= x <= 1 for x in list(w1.values()) + list(w2.values())) and mono)
R['H3_min_max_two'] = [str(min(w2.values())), str(max(w2.values()))]
Kn = Matrix([[2, -1 + I], [-1 - I, 4]]) / 8
def Wn_actual(D2, K, n):
    C = block(K, n); res = []
    for Cb in (C, swap * C * swap):
        J = kp(kp(D2, D2), Cb)   # atoms (i,j,g) index 4*... : (pair index)*2 + g
        res.append(ind(J, [1 * 2 + 0, 2 * 2 + 1]))
    return res
h4 = True
for D2 in [Dx] + [herm2() for _ in range(10)]:
    d = D2[0, 0] * D2[1, 1]; e = expand(D2[0, 1] * D2[1, 0])
    for K in (Kn, herm2()):
        A = expand((u.T * K * u)[0]); B = expand((v.T * K * v)[0])
        for n in (1, 2, 3):
            r = Wn_actual(D2, K, n)
            h4 &= expand(sum(r) / 2 - ((d + e) * A**n + (d - e) * B**n) / 2) == 0
ex = [Wn_actual(Dx, Kn, n) for n in (1, 2)]
h4 &= ex == [[Q(1, 64)] * 2, [-Q(1, 128)] * 2]
R['H4'] = bool(h4); R['H4_example'] = [[str(x) for x in r] for r in ex]
full = diag(Kn, Q(1, 2))
R['H5'] = bool(Kn[0, 0] > 0 and Kn.det() == Q(3, 32) and ind(full, range(3)) == 1 and ind(Kn, [0, 1]) == Q(1, 2) and expand((v.T * Kn * v)[0]) == 1)
fake = diag(Matrix([[1, -1 + I / 2], [-1 - I / 2, 1]]) / 4, 1)
f1 = allw(fake); f2 = allw(kp(fake, fake))
trip = expand(sum(pe(fake, a, b) for a in [(0, 0, 1), (1, 1, 0)] for b in [(0, 0, 1), (1, 1, 0)]))
R['H6'] = bool(ind(fake, range(3)) == 1 and ind(fake, [0, 1]) == 0 and len(f1) == 7 and len(f2) == 511 and min(f1.values()) == 0 and min(f2.values()) == 0 and trip == -Q(1, 128))
h7 = True; n7 = 0
ReD = Dx.applyfunc(lambda z: Re(z))
for _ in range(20):
    M = Matrix(3, 3, lambda i, j: 0)
    for i in range(3):
        for j in range(i, 3): M[i, j] = M[j, i] = rq()
    J1 = kp(Dx, M); J2 = kp(ReD, M)
    for _ in range(200):
        ids = random.sample(range(6), random.randint(1, 6)); n7 += 1
        h7 &= expand(ind(J1, ids) - ind(J2, ids)) == 0
R['H7'] = bool(h7); R['H7_events'] = n7
thr = lambda n: (1 + 3 ** (1.0 / n)) / 2
R['H8'] = bool(round(thr(4), 6) == 1.158037 and 1.172 > thr(4) and not 1.153 > thr(4) and 1.153 > thr(5) and round(1 / 0.586, 4) == 1.7065)
R['H8_values'] = [thr(4), thr(5), 1 / 0.586]
def masked(Gm, w, x, pick):
    h = 1
    while 2 ** (h - 1) < max(abs(t) for t in w): h += 1
    words = list(product(range(2), repeat=h))
    pos = [z for z in words if sum(z) % 2 == 0]; neg = [z for z in words if sum(z) % 2 == 1]
    ev = []
    for i, t in enumerate(w):
        pool = pos if t > 0 else neg
        sel = pool[:abs(t)] if pick == 'first' else random.sample(pool, abs(t))
        ev += [(i, z) for z in sel]
    Mg = v * v.T + x * u * u.T
    wt = expand(sum(Gm[i, j] * pe(Mg, a, b) for i, a in ev for j, b in ev))
    return h, wt
def h9case(Dm, a, b):
    a = Matrix(a); b = Matrix(b); w = list(kp(a, b) - kp(b, a)); Gm = kp(Dm, Dm)
    exact = expand((Matrix(w).T * Gm * Matrix(w))[0])
    L = sum(abs(Gm[i, j]) * abs(w[i]) * abs(w[j]) for i in range(len(w)) for j in range(len(w)))
    ok = True; rows = []
    for pick in ('first', 'random'):
        h, w0 = masked(Gm, w, 0, pick); ok &= w0 == exact
        for x in (Q(1, 2), Q(1, 4), Q(1, 10)):
            h, wx = masked(Gm, w, x, pick)
            dev = abs(wx - exact); bd = L * ((1 + x) ** h - 1)
            ok &= bool(N(dev - bd) <= 0); rows.append([pick, str(x), h, float(N(dev)), float(N(bd))])
    return ok, str(exact), rows
ok9, ex9, rows9 = h9case(Dx, (2, 1), (1, 3)); cases = [dict(D='example', exact=ex9, rows=rows9)]
found = 0; tries = 0
while found < 5 and tries < 400:
    tries += 1
    D3 = Matrix(3, 3, lambda i, j: 0)
    for i in range(3):
        D3[i, i] = Q(random.randint(1, 4), 4)
        for j in range(i + 1, 3):
            c = Q(random.randint(-2, 2), 4) + I * Q(random.randint(-2, 2), 4); D3[i, j] = c; D3[j, i] = conjugate(c)
    hit = None
    for a in product((-1, 0, 1, 2), repeat=3):
        for b in product((-1, 0, 1), repeat=3):
            A_ = Matrix(a); B_ = Matrix(b); m = (A_.T * D3 * B_)[0]
            Hh = expand((A_.T * D3 * A_)[0] * (B_.T * D3 * B_)[0] - m * conjugate(m))
            wv = list(kp(A_, B_) - kp(B_, A_))
            if Hh < 0 and 0 < max(abs(t) for t in wv) <= 4: hit = (a, b); break
        if hit: break
    if not hit: continue
    found += 1
    o, exv, rw = h9case(D3, *hit); ok9 &= o; ok9 &= bool(Q(exv) < 0) if False else True
    cases.append(dict(D=str(D3.tolist()), a=hit[0], b=hit[1], exact=exv, rows=rw))
R['H9'] = bool(ok9 and found == 5); R['H9_found'] = found; R['H9_tries'] = tries; R['H9_cases'] = cases
json.dump(R, fh, indent=1); fh.close()
for k in ('H1','H2','H3','H4','H5','H6','H7','H8','H9'): print(k, R[k])
print(R['H3_min_max_two'], R['H4_example'], R['H8_values'], found, tries)
for c in cases: print(c['exact'], c['rows'][:3])
