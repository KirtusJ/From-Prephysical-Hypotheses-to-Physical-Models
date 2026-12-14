"""Z6-08: a coined counter clock. Idea written down before the run.

Clock states (i, j): i in {0,1} is which factor moved last, j in Z_m counts
(mod m) how often factor 1 has moved. One tick: from (i, j) the clock goes
to (0, j+1 mod m) with gain 1 while factor 1 advances, and to (1, j) with
gain +1 (from i = 0) or -1 (from i = 1) while factor 2 advances. In matrix
form T1 = P0 U', T2 = P1 U' with U' = (controlled count)(Hadamard on i),
which is Corollary 4's form with kappa = 2. Arc gains are 0, +1, -1.

Factors: the 4x4 pair of clock_indep.py (d = 4 each; (H'') holds, tested in
clock_struct.py). Start: factor vertices (0, 0), clock (0, 0).
"Independent at tick n": for every clock state, the 4x4 integer table of
|amplitude|^2 has all 2x2 minors zero (exact).

Predicates, fixed before the run, for m = 2, 3, 4, 5, 7:
 Q0  the joint step is in the class with d = 8, and the clock branches at
     every state.
 Q1  independent at every tick n <= m - 1.
 Q2  one tick past the counter's capacity and beyond: NOT independent at
     some tick n in m .. m + 3 (predicted, because states then mix counts k
     and k + m). The first such n is reported.
 Q3  for n <= m - 1 the weight at clock state (i, k) equals 4^n times an
     integer w(n, k, i) that does not depend on the factors: checked by
     recomputing with the second factor replaced by the first (same d).
     Reported: the law of the count k at n = m - 1 beside the binomial
     law binom(n, k)/2^n.
"""
import sys, json
from math import comb
import numpy as np
out = sys.argv[1]; fh = open(out, 'x'); R = {}
c = lambda M: np.array(M, dtype=complex)
H2 = c([[1, 1], [1, -1]]); S4 = np.kron(H2, H2)
P = c(np.roll(np.eye(4), 1, axis=0)); Q = c(np.eye(4)[[1, 0, 2, 3]]); Dg = c(np.diag([1, 1j, 1, 1]))
A1 = P @ S4; A2 = Q @ S4 @ Dg
def clock(m):
    T1 = np.zeros((2 * m, 2 * m), dtype=complex); T2 = np.zeros((2 * m, 2 * m), dtype=complex)
    idx = lambda i, j: i * m + j
    for i in (0, 1):
        for j in range(m):
            T1[idx(0, (j + 1) % m), idx(i, j)] = 1
            T2[idx(1, j), idx(i, j)] = 1 if i == 0 else -1
    return T1, T2
def step(B1, B2, T1, T2): return np.kron(np.kron(B1, np.eye(4)), T1) + np.kron(np.kron(np.eye(4), B2), T2)
def tables(A, m, n):
    v = np.zeros(16 * 2 * m, dtype=complex); v[0] = 1; res = []
    for _ in range(n):
        v = A @ v; res.append((v.real ** 2 + v.imag ** 2).reshape(4, 4, 2 * m))
    return res
def indep(W):
    return all(np.array_equal(np.einsum('ij,kl->ijkl', W[:, :, s], W[:, :, s]), np.einsum('il,kj->ijkl', W[:, :, s], W[:, :, s])) for s in range(W.shape[2]))
rows = {}; q0 = q1 = q2 = q3 = True
for m in (2, 3, 4, 5, 7):
    T1, T2 = clock(m); A = step(A1, A2, T1, T2); G = A.conj().T @ A
    inc = bool(np.array_equal(G, 8 * np.eye(len(G)))); br = all(T1[:, s].any() and T2[:, s].any() for s in range(2 * m)); q0 &= inc and br
    tb = tables(A, m, m + 3); ind = [indep(W) for W in tb]
    q1 &= all(ind[:m - 1]); first_fail = next((n + 1 for n, x in enumerate(ind) if not x), None); q2 &= first_fail is not None and m <= first_fail <= m + 3
    tb2 = tables(step(A1, A1, T1, T2), m, m - 1) if m > 1 else []
    same = all(np.array_equal(tb[n].sum(axis=(0, 1)), tb2[n].sum(axis=(0, 1))) for n in range(m - 1)); q3 &= same
    n = m - 1; Wc = tb[n - 1].sum(axis=(0, 1)) if n >= 1 else None
    law = [float((Wc[k] + Wc[m + k]) / 8 ** n) for k in range(m)] if n >= 1 else None
    rows[m] = dict(in_class=inc, branches=bool(br), independent_by_tick=ind, first_dependent_tick=first_fail, count_law_at_n=n, count_law=law, binomial=[comb(n, k) / 2 ** n for k in range(n + 1)])
R.update(Q0=bool(q0), Q1=bool(q1), Q2=bool(q2), Q3=bool(q3), rows=rows)
json.dump(R, fh, indent=1); fh.close(); print(R['Q0'], R['Q1'], R['Q2'], R['Q3'])
for m, r in rows.items(): print(m, r['independent_by_tick'], r['first_dependent_tick'], r['count_law'], r['binomial'])
