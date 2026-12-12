"""Self-challenge of clock_merge.py, written because all eight predicates
passed at the first run. The worry: the exact rank test over Q(sqrt 2)
(run2) might pass whatever the clock is. It had no failing control of its
own (C7 used the integer routine).

Planted variant: the same U, with the projections changed to P1 on {a, y},
P2 on {b, x}. Then from x the two branches meet at clock state a at tick 3
with counts 3 and 1 (worked by hand before the run).

Predicates, fixed before the run:
 V1  the variant is still in the class form (T1*T2 = 0, T1*T1+T2*T2 = I).
 V2  its first non-monomial tick from start x is 3.
 V3  the Q(sqrt 2) rank test with the ring factors passes at ticks 1, 2 and
     FAILS at tick 3.
 V4  the original clock with the same routine passes ticks 1..24 (three
     periods; L = 61 so that 24 < L/2).
 V5  the original clock with two DIFFERENT factors (factor 2 uses the coin
     [[1,1],[1,-1]] then shift with rails exchanged) passes ticks 1..16.
"""
import sys, json
import numpy as np, sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
z = sp.Symbol('z'); r2 = sp.sqrt(2)
U = sp.Matrix([[0, 0, 0, 1], [0, 0, 1, 0], [1/r2, 1/r2, 0, 0], [1/r2, -1/r2, 0, 0]])
def clock(p1):
    P1 = sp.diag(*p1); P2 = sp.eye(4) - P1; return P1*U, P2*U
def first_nonmono(T1, T2, N):
    v = sp.Matrix([1, 0, 0, 0]); M = z*T1 + T2
    for n in range(1, N+1):
        v = (M*v).applyfunc(lambda e: sp.expand(sp.simplify(e)))
        if any(e != 0 and len(sp.Poly(e, z).terms()) > 1 for e in v): return n
    return None
def stepA(psi, axis, swap=False):
    p = np.moveaxis(psi, (axis, axis+1), (0, 1))
    c0 = p[:, 0] + p[:, 1]; c1 = p[:, 0] - p[:, 1]
    if swap: c0, c1 = c1, c0
    q = np.empty_like(p); q[:, 0] = np.roll(c0, 1, axis=0); q[:, 1] = np.roll(c1, -1, axis=0)
    return np.moveaxis(q, (0, 1), (axis, axis+1))
def run2(T1, T2, N, L, swap2=False):
    """amplitudes p + q*sqrt2, clock matrices scaled by sqrt2 (entries then lie in Z[sqrt2])."""
    def coef(e):
        e = sp.nsimplify(sp.expand(e*r2)); a = e.subs(r2, 0); b = sp.simplify((e - a)/r2); return int(a), int(b)
    C1 = [[coef(T1[t, s]) for s in range(4)] for t in range(4)]; C2 = [[coef(T2[t, s]) for s in range(4)] for t in range(4)]
    psi = np.zeros((4, L, 2, L, 2, 2), dtype=object); psi[0, 0, 0, 0, 0, 0] = 1
    def mul(c, a):
        b = np.empty_like(a); b[..., 0] = c[0]*a[..., 0] + 2*c[1]*a[..., 1]; b[..., 1] = c[0]*a[..., 1] + c[1]*a[..., 0]; return b
    ok = []
    for n in range(1, N+1):
        new = np.zeros_like(psi)
        for s in range(4):
            if not psi[s].any(): continue
            a1 = stepA(psi[s], 0); a2 = stepA(psi[s], 2, swap2)
            for t in range(4):
                if C1[t][s] != (0, 0): new[t] = new[t] + mul(C1[t][s], a1)
                if C2[t][s] != (0, 0): new[t] = new[t] + mul(C2[t][s], a2)
        psi = new; good = True
        for s in range(4):
            p, q = psi[s][..., 0], psi[s][..., 1]
            Wp = (p*p + 2*q*q).reshape(2*L, 2*L); Wq = (2*p*q).reshape(2*L, 2*L)
            S = (Wp.sum(), Wq.sum()); lhs = (Wp*S[0] + 2*Wq*S[1], Wp*S[1] + Wq*S[0])
            r = (Wp.sum(1), Wq.sum(1)); c = (Wp.sum(0), Wq.sum(0))
            rhs = (np.outer(r[0], c[0]) + 2*np.outer(r[1], c[1]), np.outer(r[0], c[1]) + np.outer(r[1], c[0]))
            good &= bool(np.array_equal(lhs[0], rhs[0]) and np.array_equal(lhs[1], rhs[1]))
        ok.append(good)
    return ok
V1, V2 = clock((0, 1, 1, 0))            # order x, y, a, b : P1 on {a, y}
R['V1'] = bool((V1.H*V2).applyfunc(sp.simplify) == sp.zeros(4, 4) and (V1.H*V1 + V2.H*V2).applyfunc(sp.simplify) == sp.eye(4))
R['V2_first'] = first_nonmono(V1, V2, 8); R['V2'] = bool(R['V2_first'] == 3)
v3 = run2(V1, V2, 4, 41); R['V3_ticks'] = v3; R['V3'] = bool(v3[:3] == [True, True, False])
O1, O2 = clock((1, 0, 1, 0))
v4 = run2(O1, O2, 24, 61); R['V4'] = bool(all(v4))
v5 = run2(O1, O2, 16, 41, swap2=True); R['V5'] = bool(all(v5))
json.dump(R, fh, indent=1); fh.close(); print(R)
