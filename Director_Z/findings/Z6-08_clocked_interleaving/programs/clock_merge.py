"""Z6-08, the case left open after ACR09: factors whose iterates are NOT
periodic. A four-state clock that branches and then merges at equal count.

Clock states (x, y, a, b) = (0, 1, 2, 3). U x = (a+b)/r2, U y = (a-b)/r2,
U a = y, U b = x; P1 = projection on {a, x}, P2 on {b, y}; T1 = P1 U,
T2 = P2 U (Corollary 4 form). To stay in integers the program uses
r2*T_i and unnormalised Hadamard factors, so weights are integers.

Factors: A_i = shift . (H (x) I) on a ring of L = 41 sites with two rails
(Hadamard walk, coin then shift, unnormalised: A_i* A_i = 2 I), sharp start
at site 0, rail 0. For n <= 16 < L/2 no path wraps, so the iterates have
strictly growing support (hypothesis (G) of Theorem 3 in the README).

Predicates, fixed before the first run (all exact: integers, or sympy with
a symbol z marking advances of factor 1):
 C1  in the class: T1*T2 = 0 and T1*T1 + T2*T2 = I (sympy, exact); and for
     a small pair (two 2x2 unnormalised Hadamards) A*A = 2 I on the joint
     step (with the normalised clock, sympy).
 C2  arcs: x and y have outgoing arcs of both labels; a has only label 2,
     b only label 1. (So the clock branches at two of four states.)
 C3  from start x, every clock component of (z T1 + T2)^n e_x is zero or a
     monomial in z, for n = 1..16.
 C4  the count is in superposition at n = 1 and n = 5 modulo 8 (two counts,
     weight 1/2 each) and definite at the other ticks; the state at n = 8
     is -z^4 e_x.
 C5  with the ring factors, the weight table given each clock state is
     rank one (W * sum(W) = rowsums x colsums, integers) at n = 1..16.
 C6  the same from clock starts y, a, b (C3 and C5).
 C7  control that the test can fail: the coined counter clock with m = 2
     (programs/clock_counter.py's clock) and the same ring factors is NOT
     rank one at some tick <= 6, and has a non-monomial component there.
 C8  instance of Theorem 3: for phi_k, chi_k the ring iterates, the table
     of |phi_1 (x) chi_0 + phi_0 (x) chi_1|^2 is not rank one.
"""
import sys, json
import numpy as np, sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
z = sp.Symbol('z'); r2 = sp.sqrt(2)
U = sp.Matrix([[0, 0, 0, 1], [0, 0, 1, 0], [1/r2, 1/r2, 0, 0], [1/r2, -1/r2, 0, 0]])   # columns x,y,a,b ; rows x,y,a,b
P1 = sp.diag(1, 0, 1, 0); P2 = sp.diag(0, 1, 0, 1)
T1 = P1*U; T2 = P2*U
H = sp.Matrix([[1, 1], [1, -1]]); kr = sp.kronecker_product
A = kr(H, sp.eye(2), T1) + kr(sp.eye(2), H, T2)
R['C1'] = bool((T1.H*T2).applyfunc(sp.simplify) == sp.zeros(4, 4) and (T1.H*T1 + T2.H*T2).applyfunc(sp.simplify) == sp.eye(4)
               and (A.H*A).applyfunc(sp.simplify) == 2*sp.eye(16))
arcs = {s: (bool(any(T1[:, s])), bool(any(T2[:, s]))) for s in range(4)}
R['C2'] = bool(arcs == {0: (True, True), 1: (True, True), 2: (False, True), 3: (True, False)}); R['C2_arcs'] = {str(k): v for k, v in arcs.items()}
def mono(e): 
    e = sp.expand(e); return e == 0 or len(sp.Poly(e, z).terms()) == 1
def orbit(Ta, Tb, start, N, m):
    v = sp.zeros(m, 1); v[start] = 1; res = []
    M = z*Ta + Tb
    for n in range(1, N+1):
        v = (M*v).applyfunc(lambda e: sp.expand(sp.simplify(e))); res.append(v)
    return res
orb = orbit(T1, T2, 0, 16, 4)
R['C3'] = bool(all(mono(e) for v in orb for e in v))
def counts(v):
    d = {}
    for e in v:
        if e != 0:
            (k,), c = sp.Poly(e, z).terms()[0]; d[k] = d.get(k, 0) + sp.simplify(abs(c)**2)
    return d
cl = [counts(v) for v in orb]
R['C4_counts'] = [{str(k): str(w) for k, w in c.items()} for c in cl]
R['C4'] = bool(all((len(c) == 2 and set(c.values()) == {sp.Rational(1, 2)}) if n % 8 in (1, 5) else len(c) == 1 for n, c in enumerate(cl, 1))
               and orb[7] == sp.Matrix([-z**4, 0, 0, 0]))
# integer evolution with ring factors
L = 41
def stepA(psi, axis):               # psi[..., site, rail] along given factor; coin then shift
    p = np.moveaxis(psi, (axis, axis+1), (0, 1))
    c0 = p[:, 0] + p[:, 1]; c1 = p[:, 0] - p[:, 1]
    q = np.empty_like(p); q[:, 0] = np.roll(c0, 1, axis=0); q[:, 1] = np.roll(c1, -1, axis=0)
    return np.moveaxis(q, (0, 1), (axis, axis+1))
def rank_one(W):
    return bool(np.array_equal(W*W.sum(), np.outer(W.sum(1), W.sum(0))))
def run(Ti1, Ti2, start, N, m):     # Ti integer clock matrices (scaled)
    psi = np.zeros((m, L, 2, L, 2), dtype=object); psi[start, 0, 0, 0, 0] = 1
    ok = []
    for n in range(1, N+1):
        new = np.zeros_like(psi)
        for s in range(m):
            if not psi[s].any(): continue
            a1 = stepA(psi[s], 0); a2 = stepA(psi[s], 2)
            for t in range(m):
                if Ti1[t][s]: new[t] = new[t] + Ti1[t][s]*a1
                if Ti2[t][s]: new[t] = new[t] + Ti2[t][s]*a2
        psi = new
        ok.append(all(rank_one((psi[s]**2).reshape(2*L, 2*L)) for s in range(m)))
    return ok
I1 = [[0, 0, 0, 1], [0, 0, 0, 0], [1, 1, 0, 0], [0, 0, 0, 0]]     # r2*T1 on columns x,y ; a,b columns scaled by r2 too (see below)
I2 = [[0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0], [1, -1, 0, 0]]
# note: columns a, b of r2*T carry r2, not 1. A positive rescaling of a whole clock column multiplies every
# later amplitude descending from that clock state by the same positive number per visit, which cannot change
# whether a weight table at a fixed clock state is rank one ONLY IF all histories into that state pass the
# rescaled columns equally often. That is not assumed: the integer run below is therefore made with weights
# (1,1,2,2)-free bookkeeping by squaring the step: see run2.
def run2(start, N):
    """exact run with true weights: amplitudes in Z[r2] kept as pairs (p, q) = p + q*r2, scaled by r2^n."""
    psi = np.zeros((4, L, 2, L, 2, 2), dtype=object); psi[start, 0, 0, 0, 0, 0] = 1
    def mulr2(a): 
        b = np.empty_like(a); b[..., 0] = 2*a[..., 1]; b[..., 1] = a[..., 0]; return b
    ok = []
    for n in range(1, N+1):
        new = np.zeros_like(psi)
        for s in range(4):
            if not psi[s].any(): continue
            a1 = stepA(psi[s], 0); a2 = stepA(psi[s], 2)
            for t in range(4):
                for Ti, a in ((I1, a1), (I2, a2)):
                    c = Ti[t][s]
                    if c: new[t] = new[t] + c*(a if s in (0, 1) else mulr2(a))   # r2*T: columns x,y integer; a,b times r2
        psi = new
        good = True
        for s in range(4):
            p, q = psi[s][..., 0], psi[s][..., 1]
            Wp = (p*p + 2*q*q).reshape(2*L, 2*L); Wq = (2*p*q).reshape(2*L, 2*L)   # |p + q r2|^2 = Wp + Wq r2
            # rank one of W = Wp + Wq*r2 over Q(r2): compare both components of W*sum(W) and outer(rows, cols)
            def mul(a, b): return (a[0]*b[0] + 2*a[1]*b[1], a[0]*b[1] + a[1]*b[0])
            S = (Wp.sum(), Wq.sum()); lhs = (Wp*S[0] + 2*Wq*S[1], Wp*S[1] + Wq*S[0])
            r = (Wp.sum(1), Wq.sum(1)); c_ = (Wp.sum(0), Wq.sum(0))
            rhs = (np.outer(r[0], c_[0]) + 2*np.outer(r[1], c_[1]), np.outer(r[0], c_[1]) + np.outer(r[1], c_[0]))
            good &= bool(np.array_equal(lhs[0], rhs[0]) and np.array_equal(lhs[1], rhs[1]))
        ok.append(good)
    return ok
c5 = run2(0, 16); R['C5'] = bool(all(c5)); R['C5_ticks'] = c5
c6 = {}
for st in (1, 2, 3):
    o = orbit(T1, T2, st, 16, 4); c6[str(st)] = [bool(all(mono(e) for v in o for e in v)), bool(all(run2(st, 16)))]
R['C6'] = bool(all(all(v) for v in c6.values())); R['C6_parts'] = c6
# control: counter clock m = 2, states (i, j) -> index 2*i + j ; integer gains, true weights (common scale only)
m = 2; K1 = [[0]*4 for _ in range(4)]; K2 = [[0]*4 for _ in range(4)]
for i in (0, 1):
    for j in range(m):
        K1[0*2 + (j+1) % m][2*i + j] = 1
        K2[1*2 + j][2*i + j] = 1 if i == 0 else -1
ctl = run(K1, K2, 0, 6, 4)
oc = orbit(sp.Matrix(K1), sp.Matrix(K2), 0, 6, 4)
nonmono = [n for n, v in enumerate(oc, 1) if not all(mono(e) for e in v)]
R['C7_rank_one_by_tick'] = ctl; R['C7_first_nonmonomial_tick'] = nonmono[0] if nonmono else None
R['C7'] = bool((not all(ctl)) and nonmono and ctl.index(False) + 1 == nonmono[0])
e0 = np.zeros((L, 2), dtype=object); e0[0, 0] = 1
ph1 = stepA(e0, 0)
amp = np.multiply.outer(ph1.reshape(-1), e0.reshape(-1)) + np.multiply.outer(e0.reshape(-1), ph1.reshape(-1))
R['C8'] = bool(not rank_one(amp**2))
json.dump(R, fh, indent=1); fh.close()
print({k: v for k, v in R.items() if len(k) == 2}); print(R['C4_counts'][:8]); print(R['C7_rank_one_by_tick'], R['C7_first_nonmonomial_tick'])
