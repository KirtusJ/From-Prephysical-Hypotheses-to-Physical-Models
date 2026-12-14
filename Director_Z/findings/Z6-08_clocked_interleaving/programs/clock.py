"""Z6-08. Two factors advanced one at a time by a clock, inside the class.

Map cell this could change: Composition, "different lengths".

Setting. Factors A1, A2 (square Gaussian-integer matrices, A_i* A_i = d_i I).
Clock: a set C with 0/1 matrices T1, T2 (T_i[c', c] = 1 when the clock has an
arc c -> c' on which factor i advances). Joint step
    A = A1 (x) I (x) T1 + I (x) A2 (x) T2 .
"In the class" means A* A = d I for some d > 0. Put M = A1* (x) A2,
mu = tr M / dim, M0 = M - mu I, X = T1* T2 (T* is the transpose).
Hypothesis (H): M0 != 0 and M0* != -M0.

All arithmetic is in Gaussian integers held as Python complex numbers with
small integer parts (exact); equality tests are exact.

Predicates, fixed before the first run:
 K0  every listed factor satisfies A_i* A_i = d_i I (hypothesis of the
     class; tested, count reported).
 K1  For every ordered pair of listed factors satisfying (H) (count
     reported) and all 256 clocks on two states: in the class  iff
     [X = 0 and d1 T1*T1 + d2 T2*T2 = d I for some d > 0].
 K2  The same on all 262,144 clocks on three states for three pairs
     satisfying (H).
 K3  For a pair with M0* = -M0, M0 != 0 (hypothesis tested), all clocks on
     two and three states: in the class iff
     [X = X^T and d1 T1*T1 + d2 T2*T2 + 2 Re(mu) X = d I, d > 0].
 K4  For a pair with M0 = 0 (hypothesis tested), the same range: in the
     class iff d1 T1*T1 + d2 T2*T2 + mu X + conj(mu) X^T = d I, d > 0.
 K5  Consequences under (H), over every clock found in the class in K1, K2:
     (a) every clock state has at most one incoming arc (both labels
     together); (b) every state has exactly one outgoing arc; (c) if both
     labels occur then d1 = d2.
 K6  Exception, stated before the run: A1 = [[1,1],[1,-1]], A2 = i A1, clock
     Z_4 with T1 the shift +1 and T2 the shift -1. Then M* = -M, and the
     step is in the class with d = 4 although every clock state has two
     incoming arcs.
 K7  Tree clock (a state is the word of labels so far), A1 = [[1,1],[1,-1]]
     (d = 2), A2 = the 4x4 Sylvester matrix (d = 4), sharp start, depth
     n = 1..5: the end law over (x1, x2, word) equals
     2^c1 4^c2 / 6^n  times  p1_{c1}(x1) p2_{c2}(x2)  for every word, where
     p_i is the factor's own law at that length; total 1.
 K8  Counter clock (a state is (c1, c2) only), same factors, depth 2:
     NOT in the class (the two orders collide). Reported with the defect.
"""
import sys, json, itertools
import numpy as np
out = sys.argv[1]; fh = open(out, 'x'); R = {}
c = lambda M: np.array(M, dtype=complex)
H2 = c([[1, 1], [1, -1]]); S4 = np.kron(H2, H2)
F = {'one': c([[1]]), 'i': c([[1j]]), 'H2': H2, 'iH2': 1j * H2, 'Hi': c([[1, 1j], [1j, 1]]),
     'rot': c([[1, -1], [1, 1]]), 'swap': c([[0, 1], [1, 0]]), 'cyc3': c([[0, 0, 1], [1, 0, 0], [0, 1, 0]]),
     'S4': S4, 'phH2': c([[1, 1], [1j, -1j]])}
def deg(A):
    G = A.conj().T @ A; d = G[0, 0].real
    return d if np.array_equal(G, d * np.eye(len(A))) and d > 0 else None
R['K0'] = all(deg(A) is not None for A in F.values()); R['K0_n'] = len(F)
def kind(A1, A2):
    M = np.kron(A1.conj().T, A2); n = len(M); tr = np.trace(M)
    M0n = n * M - tr * np.eye(n)          # n*M0, exact
    if not M0n.any(): return 'scalar', tr / n
    if np.array_equal(M0n.conj().T, -M0n): return 'anti', tr / n
    return 'H', tr / n
def scalar_pos(Y):
    d = Y[0, 0]
    return np.array_equal(Y, d * np.eye(len(Y))) and d.imag == 0 and d.real > 0
def clocks(m):
    for bits in itertools.product((0, 1), repeat=2 * m * m):
        yield c(np.array(bits[:m * m]).reshape(m, m)), c(np.array(bits[m * m:]).reshape(m, m))
def in_class(A1, A2, T1, T2):
    I1 = np.eye(len(A1)); I2 = np.eye(len(A2))
    A = np.kron(np.kron(A1, I2), T1) + np.kron(np.kron(I1, A2), T2)
    return scalar_pos(A.conj().T @ A)
def predicted(k, mu, d1, d2, T1, T2):
    X = T1.T @ T2; base = d1 * T1.T @ T1 + d2 * T2.T @ T2
    if k == 'H': return (not X.any()) and scalar_pos(base)
    if k == 'anti': return np.array_equal(X, X.T) and scalar_pos(base + 2 * mu.real * X)
    return scalar_pos(base + mu * X + np.conj(mu) * X.T)
def k5(T1, T2, d1, d2):
    indeg = (T1 + T2).sum(axis=1).real; outdeg = (T1 + T2).sum(axis=0).real
    a = bool((indeg <= 1).all()); b = bool((outdeg == 1).all())
    cc = (d1 == d2) if (T1.any() and T2.any()) else True
    return a, b, cc
def sweep(n1, n2, m, want):
    A1, A2 = F[n1], F[n2]; k, mu = kind(A1, A2); assert k == want, (n1, n2, k)
    d1, d2 = deg(A1), deg(A2); agree = True; ins = 0; tot = 0; cons = [True, True, True]
    for T1, T2 in clocks(m):
        tot += 1; a = in_class(A1, A2, T1, T2); agree &= (a == predicted(k, mu, d1, d2, T1, T2))
        if a:
            ins += 1
            if k == 'H':
                for j, v in enumerate(k5(T1, T2, d1, d2)): cons[j] &= v
    return agree, ins, tot, cons
names = list(F); kinds = {(a, b): kind(F[a], F[b])[0] for a in names for b in names}
R['pair_kinds'] = {k: sum(1 for v in kinds.values() if v == k) for k in ('H', 'anti', 'scalar')}
k1 = True; k5ok = [True, True, True]; rows = []
for (a, b), k in kinds.items():
    if k != 'H': continue
    ag, ins, tot, cons = sweep(a, b, 2, 'H'); k1 &= ag; rows.append([a, b, ins, tot])
    k5ok = [x and y for x, y in zip(k5ok, cons)]
R['K1'] = bool(k1); R['K1_pairs'] = len(rows); R['K1_rows'] = rows
k2 = True; rows2 = []
for a, b in (('H2', 'one'), ('H2', 'H2'), ('swap', 'H2')):
    ag, ins, tot, cons = sweep(a, b, 3, 'H'); k2 &= ag; rows2.append([a, b, ins, tot])
    k5ok = [x and y for x, y in zip(k5ok, cons)]
R['K2'] = bool(k2); R['K2_rows'] = rows2; R['K5'] = k5ok
r3 = [sweep('H2', 'iH2', m, 'anti')[:3] for m in (2, 3)]; R['K3'] = bool(all(x[0] for x in r3)); R['K3_rows'] = [[bool(x[0]), x[1], x[2]] for x in r3]
r4 = [sweep('one', 'i', m, 'scalar')[:3] for m in (2, 3)] + [sweep('one', 'one', m, 'scalar')[:3] for m in (2, 3)]
R['K4'] = bool(all(x[0] for x in r4)); R['K4_rows'] = [[bool(x[0]), x[1], x[2]] for x in r4]
S = c(np.roll(np.eye(4), 1, axis=0)); T1, T2 = S, S.T
R['K6'] = bool(kind(H2, 1j * H2)[0] == 'anti' and in_class(H2, 1j * H2, T1, T2) and ((T1 + T2).sum(axis=1).real == 2).all())
# K7 tree clock, by direct propagation of amplitudes keyed by (x1, x2, word)
def law_single(A, t):
    v = np.zeros(len(A), dtype=complex); v[0] = 1
    for _ in range(t): v = A @ v
    return (abs(v) ** 2).real / deg(A) ** t, v
k7 = True
for n in range(1, 6):
    st = {('',): None}; amp = {(0, 0, ''): 1 + 0j}
    for _ in range(n):
        new = {}
        for (x1, x2, w), a in amp.items():
            for y in range(2): new[(y, x2, w + '1')] = new.get((y, x2, w + '1'), 0) + H2[y, x1] * a
            for y in range(4): new[(x1, y, w + '2')] = new.get((x1, y, w + '2'), 0) + S4[y, x2] * a
        amp = new
    tot = 0
    for (x1, x2, w), a in amp.items():
        c1 = w.count('1'); c2 = n - c1
        _, v1 = law_single(H2, c1); _, v2 = law_single(S4, c2)
        k7 &= (a == v1[x1] * v2[x2]); tot += abs(a) ** 2
    k7 &= (tot == 6 ** n)
R['K7'] = bool(k7)
# K8 counter clock depth 2: states (c1,c2) with c1+c2<=2 plus sink beyond; test column orthogonality on the depth-1 layer
idx = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (2, 0): 3, (1, 1): 4, (0, 2): 5}
T1 = np.zeros((6, 6), dtype=complex); T2 = np.zeros((6, 6), dtype=complex)
for (a, b), j in idx.items():
    if (a + 1, b) in idx: T1[idx[(a + 1, b)], j] = 1
    if (a, b + 1) in idx: T2[idx[(a, b + 1)], j] = 1
A = np.kron(np.kron(H2, np.eye(4)), T1) + np.kron(np.kron(np.eye(2), S4), T2)
G = A.conj().T @ A
sub = [i for i in range(len(G)) if i % 6 in (1, 2)]      # columns starting at clock (1,0), (0,1)
Gs = G[np.ix_(sub, sub)]
R['K8'] = bool(not np.array_equal(Gs, np.diag(np.diag(Gs)))); R['K8_offdiag_max'] = float(abs(Gs - np.diag(np.diag(Gs))).max())
json.dump(R, fh, indent=1); fh.close()
for k in ('K0', 'K1', 'K2', 'K3', 'K4', 'K5', 'K6', 'K7', 'K8'): print(k, R[k])
print(R['pair_kinds'], R['K1_pairs']); print(R['K2_rows'], R['K3_rows'], R['K4_rows']); print(R['K1_rows'][:12])
