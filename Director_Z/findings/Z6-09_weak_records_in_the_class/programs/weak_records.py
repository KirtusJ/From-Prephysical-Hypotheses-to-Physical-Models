"""Z6-09. Weak (noisy) records made by a step of the class. Map cell: records and measurement.
Question (posted to Director G6 first, PR 321 comment 7623015425): can a gain digraph step with A*A = d I write a
record of one bit that is individually noisy, so that the overlap governing recoverable phase is not put in by hand?

Carrier W(k, j, N): qubits S, R1..Rk; a vertex is (phase, bits); every phase is a two-arc step (d = 2) with gains
N-th roots of unity, w = exp(2 pi i / N):
  phase 1         coin H on S                      (H = [[1,1],[1,-1]], unnormalised)
  phases 2..k+1   controlled coin on R_i: H if S = 0, Wc = [[1,1],[w,-w]] if S = 1      ("write")
  next j phases   the inverse controlled coin on R_1..R_j: H if S = 0, Wc* = [[1,wbar],[1,-wbar]] if S = 1 ("undo")
  last phase      coin H on S
Read: the bit S at the end, from the sharp start with all bits 0, under the square (weights |amplitude|^2 summed
over the other bits) and under the count (number of paths, gains ignored).
Arithmetic: exact, in the cyclotomic field Q(w) (polynomials in w modulo the N-th cyclotomic polynomial;
conjugation w -> w^(N-1)). No float decides a predicate.

Predicates, fixed before the first run. N in {2, 3, 4, 6, 8, 12}, k in 1..4, j in 0..k (84 carriers).
 W1  every phase matrix has two non-zero entries per column, each an N-th root of unity, and A*A = 2 I.
 W2  the record states E0 = H|0>/r2, E1 = Wc|0>/r2 of one copy have overlap ov = (1 + w)/2, and
     1 - |ov|^2 = sin^2(pi/N) (checked as the field identity 1 - ov*conj(ov) = (2 - w - conj(w))/4).
 W3  square: P(S = 0) = (1 + Re(ov^(k-j)))/2 in all 84 carriers.
 W4  count: P(S = 0) = 1/2 in all 84 carriers.
 W5  N = 2: P(S = 0) = 1/2 unless j = k, and = 1 when j = k (Z6-05's all-or-nothing, here for k = 1..4).
 W6  N = 6: one copy's best read has accuracy (1 + sqrt(1 - |ov|^2))/2 = 3/4, i.e. 1 - |ov|^2 = 1/4; and
     |ov|^2 = 3/4 (Director G6's product model, B = (sqrt3/2)^n per lost copy).
 W7  control that W3 can fail: the formula with |ov|^(k-j) in place of Re(ov^(k-j)) is wrong for N = 6, k = 1,
     j = 0 (the fringe is displaced as well as reduced): P(S=0) = 7/8 there, not (1 + sqrt3/2)/2.
"""
import sys, json, itertools
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
w = sp.Symbol('w')
class F:
    def __init__(s, N): s.N = N; s.cyc = sp.Poly(sp.cyclotomic_poly(N, w), w)
    def red(s, e): return sp.Poly(e, w).rem(s.cyc).as_expr() if sp.Poly(e, w).degree() >= s.cyc.degree() else sp.expand(e)
    def conj(s, e): return s.red(sp.expand(sp.Poly(e, w).as_expr().subs(w, w**(s.N - 1)))) if e != 0 else 0
def run(N, k, j, count=False):
    f = F(N); n = k + 1                                   # bit 0 = S, bits 1..k = R
    wb = f.red(w**(N - 1))
    state = {tuple([0]*n): sp.Integer(1)}; ok_class = True
    def coin(q, mats):                                    # mats: function bits -> 2x2 matrix (columns = input value)
        nonlocal state, ok_class
        new = {}
        for b, a in state.items():
            Mx = mats(b)
            for o in (0, 1):
                g = Mx[o][b[q]]
                if g == 0: continue
                c = list(b); c[q] = o; c = tuple(c)
                new[c] = f.red(sp.expand(new.get(c, 0) + (1 if count else g)*a))
        state = {b: a for b, a in new.items() if a != 0}
    Hm = [[1, 1], [1, -1]]; Wc = [[1, 1], [w, f.red(-w)]]; Wi = [[1, wb], [1, f.red(-wb)]]
    def is_root(g): return f.red(sp.expand(g**N - 1)) == 0
    def check(M2):
        col = lambda c: (M2[0][c], M2[1][c])
        g = all(is_root(x) for c in (0, 1) for x in col(c))
        ip = f.red(sp.expand(f.conj(M2[0][0])*M2[0][1] + f.conj(M2[1][0])*M2[1][1]))
        nr = all(f.red(sp.expand(sum(f.conj(x)*x for x in col(c)))) == 2 for c in (0, 1))
        return g and ip == 0 and nr
    ok_class = check(Hm) and check(Wc) and check(Wi)
    coin(0, lambda b: Hm)
    for i in range(1, k + 1): coin(i, lambda b: Hm if b[0] == 0 else Wc)
    for i in range(1, j + 1): coin(i, lambda b: Hm if b[0] == 0 else Wi)
    coin(0, lambda b: Hm)
    tot = {0: 0, 1: 0}
    for b, a in state.items(): tot[b[0]] = f.red(sp.expand(tot[b[0]] + (a if count else f.conj(a)*a)))
    Z = f.red(sp.expand(tot[0] + tot[1]))
    return f, tot[0], Z, ok_class
res = {}; W1 = W3 = W4 = W5 = True; W2 = True
for N in (2, 3, 4, 6, 8, 12):
    f = F(N); ov2 = f.red(sp.expand((1 + w)*(1 + f.red(w**(N - 1)))/4))          # |ov|^2
    W2 &= f.red(sp.expand(1 - ov2 - (2 - w - f.red(w**(N - 1)))/4)) == 0
    for k in range(1, 5):
        for j in range(0, k + 1):
            f, p0, Z, okc = run(N, k, j); W1 &= okc
            ovp = f.red(sp.expand(((1 + w)/2)**(k - j))); target = f.red(sp.expand((1 + (ovp + f.conj(ovp))/2)/2))
            good = f.red(sp.expand(p0 - target*Z)) == 0; W3 &= good
            f2, c0, Zc, _ = run(N, k, j, count=True); W4 &= (sp.expand(2*c0 - Zc) == 0)
            if N == 2: W5 &= (sp.expand(p0 - (Z if j == k else Z/2)) == 0)
            res[f'{N},{k},{j}'] = [str(sp.nsimplify(p0/Z)) if sp.Poly(p0, w).degree() <= 0 else str(sp.factor(p0/Z)), bool(good)]
R.update(W1=bool(W1), W2=bool(W2), W3=bool(W3), W4=bool(W4), W5=bool(W5))
f = F(6); ov2 = f.red(sp.expand((1 + w)*(1 + f.red(w**5))/4)); R['W6'] = bool(ov2 == sp.Rational(3, 4)); R['W6_ov2'] = str(ov2)
f, p0, Z, _ = run(6, 1, 0); R['W7_value'] = str(sp.nsimplify(p0/Z)); R['W7'] = bool(sp.expand(p0/Z - sp.Rational(7, 8)) == 0)
R['table'] = res
json.dump(R, fh, indent=1); fh.close(); print({k: v for k, v in R.items() if k != 'table'}); print({k: v[0] for k, v in res.items() if k.startswith('6,')})
