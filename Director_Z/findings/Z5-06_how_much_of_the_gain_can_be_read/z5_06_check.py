"""Z5-06: how much of the gain can be read while a square rule stays consistent, and what is left of the
choice of character class afterwards.

Carriers: two vertices, all four arcs (loops included), gains g[x][y] in Z_K (arc x->y), root 0, out-degree 2.
Character psi_k(g) = exp(2 pi i k g / K).  U(D) = {k : the step A_k (A_k[y][x] = psi_k(g[x][y])) has A_k^* A_k = 2 I}.
Reading the gain modulo m (m | K), i.e. modulo the subgroup H = mZ_K: an event's histories are grouped by
(end vertex, total gain mod m) and mu_{k,m}(S) = sum over groups of |sum psi_k(gain)|^2.   m = 1: nothing read;
m = K: gain fully read.  H-perp = {multiples of K/m} (the characters trivial on H).
ONE rule (the square, same psi) and ONE notion of weight throughout; only what is read changes.

Hypothesis per carrier (H0): U(D) non-empty.  Reported: how many carriers qualify.
Predicates, fixed before the first run, for K in {2,3,4,6,8}, every carrier with H0, every k in U(D), every m | K:
 P1 (matrix) the step of the read carrier (on C^{V x Z_m}) is norm-preserving  <=>  k + (K/m)Z_K is inside U(D).  expect True
 P2 (events) all events of lengths 1,2 (every subset of walks from the root) satisfy mu(Ext S) = 2 mu(S)
     <=> the right side of P1.   Reported separately: [agree, disagree]; a disagreement where the matrix is not
     norm-preserving but no short event shows it is a coverage miss, counted and kept.                     expect disagree = 0
 P3 for every k' in k + (K/m)Z_K, mu_{k',m}(S) = mu_{k,m}(S) for all events of lengths 1..3.                  expect True
 P4 m = K (gain fully read) is never norm-preserving.                                                       expect True
 P5 the carrier g = [[0,0],[1,1+K/2]], K = 8: U(D) = {1,3,5,7}; readable exactly for m in {1,2,4}; with m = 4
     the event {0->0->0, 0->1->0} has weight 2 for every odd k, while with m = 1 it has weight 2+2cos(2 pi k/8).  expect True
Tolerance 1e-9 on sums of at most 16 unit complex numbers in double precision.  Exit 0 iff all as expected.
Refuses to overwrite its result file.
"""
import itertools, json, sys, cmath, math
import numpy as np
TOL = 1e-9; res = {}
def psi(K, k, g): return cmath.exp(2j * math.pi * k * g / K)
def U_of(K, g):
    out = []
    for k in range(K):
        A = np.array([[psi(K, k, g[x][y]) for x in (0, 1)] for y in (0, 1)])
        if np.allclose(A.conj().T @ A, 2 * np.eye(2), atol=TOL): out.append(k)
    return out
def read_step_ok(K, g, k, m):
    n = 2 * m; T = np.zeros((n, n), complex)
    for x in (0, 1):
        for c in range(m):
            for y in (0, 1): T[y * m + (c + g[x][y]) % m, x * m + c] += psi(K, k, g[x][y])
    return bool(np.allclose(T.conj().T @ T, 2 * np.eye(n), atol=TOL))
def walks(n): return list(itertools.product((0, 1), repeat=n))      # sequence of vertices visited after the root
def gain(K, g, w):
    x, t = 0, 0
    for y in w: t += g[x][y]; x = y
    return t % K
def mu(K, g, k, m, S):
    acc = {}
    for w in S:
        t = gain(K, g, w); key = (w[-1], t % m); acc[key] = acc.get(key, 0) + psi(K, k, t)
    return sum(abs(v) ** 2 for v in acc.values())
def subsets(W):
    for b in range(1, 1 << len(W)): yield [W[i] for i in range(len(W)) if b >> i & 1]
def events_consistent(K, g, k, m):
    for n in (1, 2):
        for S in subsets(walks(n)):
            E = [w + (y,) for w in S for y in (0, 1)]
            if abs(mu(K, g, k, m, E) - 2 * mu(K, g, k, m, S)) > 1e-7: return False
    return True
tot = {}; p1 = p3 = p4 = True; p2 = [0, 0, 0]
for K in (2, 3, 4, 6, 8):
    divs = [m for m in range(1, K + 1) if K % m == 0]; q = n_all = 0
    for gs in itertools.product(range(K), repeat=4):
        g = [[gs[0], gs[1]], [gs[2], gs[3]]]; n_all += 1; U = U_of(K, g)
        if not U: continue
        q += 1
        for k in U:
            for m in divs:
                coset = [(k + j * (K // m)) % K for j in range(m)]; rhs = all(c in U for c in coset)
                lhs = read_step_ok(K, g, k, m); p1 &= lhs == rhs
                if m == K: p4 &= not lhs
                if K <= 4 or q % 7 == 0:                      # event tests on every carrier for K<=4, every 7th otherwise
                    ev = events_consistent(K, g, k, m)
                    if ev == rhs: p2[0] += 1
                    elif ev and not rhs: p2[2] += 1           # coverage miss
                    else: p2[1] += 1
                    if rhs:
                        for n in (1, 2, 3):
                            for S in subsets(walks(n)):
                                base = mu(K, g, k, m, S)
                                p3 &= all(abs(mu(K, g, c, m, S) - base) < 1e-7 for c in coset)
    tot[K] = [n_all, q]
res["carriers_total_qualify_by_K"] = tot; res["P1"] = bool(p1); res["P2_agree_disagree_coveragemiss"] = p2
res["P2"] = p2[1] == 0 and p2[2] == 0; res["P3"] = bool(p3); res["P4"] = bool(p4)
K = 8; g = [[0, 0], [1, 5]]; U = U_of(K, g); S = [(0, 0), (1, 0)]
readable = [m for m in (1, 2, 4, 8) if all(read_step_ok(K, g, k, m) for k in U)]
w4 = [round(mu(K, g, k, 4, S), 9) for k in U]; w1 = [round(mu(K, g, k, 1, S), 9) for k in U]
res["P5_U_readable_w4_w1"] = [U, readable, w4, w1]
res["P5"] = U == [1, 3, 5, 7] and readable == [1, 2, 4] and all(abs(x - 2) < 1e-9 for x in w4) and all(abs(w1[i] - (2 + 2 * math.cos(2 * math.pi * k / 8))) < 1e-9 for i, k in enumerate(U))
res["all_as_expected"] = all(res[p] for p in ("P1", "P2", "P3", "P4", "P5"))
res["command"] = "python3 z5_06_check.py (no arguments)"; res["versions"] = [sys.version.split()[0], np.__version__]
open("z5_06_result.json", "x").write(json.dumps(res, indent=1) + "\n"); print(json.dumps(res)); sys.exit(0 if res["all_as_expected"] else 1)
