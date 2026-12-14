"""Z6-08, open question 3 (can counts drift apart on a finite clock under independence?). Theorem 4 in the
README says no, for counts of non-vanishing weight. This program checks the lemmas' inequalities on a clock with
the monomial property and a non-periodic M(1): the merge clock with a phase w on the arc a -> y.

Predicates, fixed before the first run:
 P1  exact (sympy, w a free symbol with conjugate 1/w): T1*T2 = 0, T1*T1 + T2*T2 = I.
 P2  exact: from each of the four basis starts, every component of (z T1 + T2)^n e is zero or one monomial in
     z (coefficients polynomial in w, 1/w), for n = 0..24.
 P3  numeric, w = exp(i): M(1)^n e_x never returns exactly (distance to e_x > 1e-9 for n = 1..2000; basis of the
     threshold: double precision error after 2000 products of 4x4 unitaries is below 1e-12) but comes within
     0.05 at some n <= 2000.
 P4  numeric, w = exp(i), eps in {0.3, 0.1, 0.05}: for every return time n <= 1500 (distance < eps) and every
     r in 0..60: max_k |q_{n+r}(k) - q_r(k - K)| <= 5 eps  (Lemma 4), with K the count at the start state.
     Counts are read from exact bookkeeping (each component carries one integer count), not from thresholds.
 P5  numeric: the largest gap between consecutive return times <= 1500 is reported for each eps (Lemma 5 says
     it is bounded; the bound itself is not tested).
 P6  control that Lemma 4 can fail without a return: for eps = 0.05 there are ticks n that are NOT return times
     where the inequality with K = count at the heaviest component fails for some r <= 60 (reported; if none
     fails, the control is void and is said so).
"""
import sys, json, cmath
import numpy as np, sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
z, w = sp.symbols('z w'); r2 = sp.sqrt(2)
def clock(wv):
    U = sp.Matrix([[0, 0, 0, 1], [0, 0, wv, 0], [1/r2, 1/r2, 0, 0], [1/r2, -1/r2, 0, 0]])
    P1 = sp.diag(1, 0, 1, 0); return P1*U, (sp.eye(4) - P1)*U
T1, T2 = clock(w)
star = lambda M: M.T.applyfunc(lambda e: e.subs(w, 1/sp.Symbol('wc')).subs(sp.Symbol('wc'), w) if False else sp.conjugate(e)).subs(sp.conjugate(w), 1/w)
R['P1'] = bool((star(T1)*T2).applyfunc(sp.simplify) == sp.zeros(4, 4) and (star(T1)*T1 + star(T2)*T2).applyfunc(sp.simplify) == sp.eye(4))
ok = True
for st in range(4):
    v = sp.zeros(4, 1); v[st] = 1
    for n in range(1, 25):
        v = ((z*T1 + T2)*v).applyfunc(sp.expand)
        for e in v:
            if e != 0 and len(sp.Poly(e, z).terms()) != 1: ok = False
R['P2'] = bool(ok)
wv = cmath.exp(1j)
A1 = np.array(clock(sp.exp(sp.I)) [0].evalf(30), dtype=complex); A2 = np.array(clock(sp.exp(sp.I))[1].evalf(30), dtype=complex)
N = 1600
amp = [np.array([1, 0, 0, 0], dtype=complex)]; cnt = [np.zeros(4, dtype=int)]
for n in range(N):
    a, c = amp[-1], cnt[-1]; na = np.zeros(4, dtype=complex); nc = np.full(4, -1)
    for s in range(4):
        if a[s] == 0: continue
        for Tm, inc in ((A1, 1), (A2, 0)):
            for t in range(4):
                if Tm[t, s] != 0:
                    k = c[s] + inc
                    assert nc[t] in (-1, k) or na[t] == 0, 'two counts met at one clock state'
                    nc[t] = k; na[t] += Tm[t, s]*a[s]
    amp.append(na); cnt.append(np.where(nc < 0, 0, nc))
def law(n):
    d = {}
    for s in range(4):
        p = abs(amp[n][s])**2
        if p > 0: d[int(cnt[n][s])] = d.get(int(cnt[n][s]), 0) + p
    return d
e = np.array([1, 0, 0, 0], dtype=complex)
dist = [float(np.linalg.norm(amp[n] - e)) for n in range(N + 1)]
R['P3_min_dist'] = min(dist[1:]); R['P3'] = bool(min(dist[1:]) > 1e-9 and min(dist[1:]) < 0.05)
P4 = {}; P5 = {}
for eps in (0.3, 0.1, 0.05):
    rets = [n for n in range(1, 1501) if dist[n] < eps]; worst = 0.0
    for n in rets:
        K = int(cnt[n][0])
        for r in range(0, 61):
            a_, b_ = law(n + r), law(r)
            ks = set(a_) | {k + K for k in b_}
            worst = max(worst, max(abs(a_.get(k, 0) - b_.get(k - K, 0)) for k in ks))
    P4[str(eps)] = dict(returns=len(rets), worst=worst, bound=5*eps, ok=bool(worst <= 5*eps))
    P5[str(eps)] = max(b - a for a, b in zip([0] + rets, rets)) if rets else None
R['P4'] = bool(all(v['ok'] and v['returns'] > 0 for v in P4.values())); R['P4_detail'] = P4; R['P5_max_gap'] = P5
fails = 0; tested = 0
for n in range(1, 1501):
    if dist[n] < 0.05: continue
    tested += 1; s = int(np.argmax(abs(amp[n]))); K = int(cnt[n][s]); bad = False
    for r in range(0, 61):
        a_, b_ = law(n + r), law(r); ks = set(a_) | {k + K for k in b_}
        if max(abs(a_.get(k, 0) - b_.get(k - K, 0)) for k in ks) > 0.25: bad = True; break
    fails += bad
R['P6'] = dict(non_return_ticks=tested, inequality_fails_at=fails, void=bool(fails == 0))
R['spread_max'] = max(max(law(n)) - min(law(n)) for n in range(N + 1))
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
