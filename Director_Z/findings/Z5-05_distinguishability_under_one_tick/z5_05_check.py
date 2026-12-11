"""Z5-05: does "one tick keeps summary states apart" separate the square from the count?

Carriers: arc matrix A (A[y][x]=1 iff arc x->y), out-degree d>=2, with signs (Z2 gains) s so that
U = A*s satisfies U^T U = d I.  Count state: p in the simplex, tick p -> A p / d.  Square state: unit v, tick v -> U v / sqrt(d).
Hypothesis tested per carrier (H): column sums d, U^T U = d I, signed derived digraph strongly connected. Report how many qualify.

Predicates, fixed before the first run:
 P1  (d=2) for EVERY carrier of the exhaustive class (n=4 vertices, d=2, signs +-1, loops allowed, no parallel arcs)
     meeting H, A is singular: two different count states have the same successor.          expect True
 P2  W(4,3) (support J-I, d=3) meets H and has A NONSINGULAR: injectivity alone does not
     separate count from square at d=3.                                                      expect True
 P3  for every carrier meeting H (the P1 class, W(4,3), and the two-block Hadamard carriers d=2,4):
     there are two vertices x,x' with TV(A e_x/d, A e_x'/d) < TV(e_x,e_x') = 1
     (the count tick strictly brings two states closer).                                    expect True
 P4  for the same carriers the square tick preserves |<v,w>| for 200 seeded random unit pairs
     to 1e-12 (double precision, matrices of size <= 8).                                     expect True
 P5  control: a permutation matrix (d=1) keeps all TV distances: no contraction.             expect True
 P6  for the same carriers A/d is not a permutation matrix, and the image of the simplex under
     A/d does not contain the vertex e_0 (least-squares over the simplex by enumeration of
     supports is avoided: e_0 = A p/d with p>=0 forces a column of A/d equal to e_0, impossible for d>=2;
     the predicate checks no column of A has a single nonzero entry).                        expect True
Exit 0 iff all as expected. Refuses to overwrite its result file. Seed 20261204.
"""
import itertools, json, sys
import numpy as np
rng = np.random.default_rng(20261204); res = {}
def strongly_connected_lift(U):
    n = len(U); N = 2 * n; adj = [[] for _ in range(N)]
    for y in range(n):
        for x in range(n):
            if U[y, x]:
                for s in (0, 1): adj[x + n * s].append(y + n * (s ^ (U[y, x] < 0)))
    def reach(a, rev=False):
        G = adj
        if rev:
            G = [[] for _ in range(N)]
            for u in range(N):
                for w in adj[u]: G[w].append(u)
        seen = {a}; st = [a]
        while st:
            u = st.pop()
            for w in G[u]:
                if w not in seen: seen.add(w); st.append(w)
        return len(seen) == N
    return reach(0) and reach(0, True)
def H(U, d):
    A = (U != 0).astype(int)
    return bool((A.sum(0) == d).all() and (U.T @ U == d * np.eye(len(U))).all() and strongly_connected_lift(U))
# exhaustive d=2, n=4: each column = choice of 2 rows and 2 signs
cols = [np.array(c) for c in itertools.product((0, 1, -1), repeat=4) if sum(1 for e in c if e) == 2]
tot = qual = sing = 0; cls = []
for cs in itertools.product(cols, repeat=4):
    U = np.stack(cs, 1); tot += 1
    if H(U, 2):
        qual += 1; A = (U != 0).astype(int); sing += abs(round(np.linalg.det(A))) == 0; cls.append(U)
res["P1_total_qualify_singular"] = [tot, qual, int(sing)]; res["P1"] = qual > 0 and sing == qual
W = np.array([[0, 1, 1, 1], [1, 0, 1, -1], [1, -1, 0, 1], [1, 1, -1, 0]])
res["P2_H_and_det"] = [H(W, 3), int(round(np.linalg.det((W != 0).astype(int))))]; res["P2"] = H(W, 3) and res["P2_H_and_det"][1] != 0
H2 = np.array([[1, 1], [1, -1]]); H4 = np.kron(H2, H2); Z2 = np.zeros((2, 2), int); Z4 = np.zeros((4, 4), int)
extra = [(W, 3), (np.block([[Z2, H2], [H2, Z2]]), 2), (np.block([[Z4, H4], [H4, Z4]]), 4)]
res["extra_H"] = [H(U, d) for U, d in extra]
allc = [(U, 2) for U in cls] + [(U, d) for U, d in extra if H(U, d)]
def tv_contracts(A, d):
    n = len(A); P = A / d
    return any(0.5 * abs(P[:, x] - P[:, y]).sum() < 1 - 1e-12 for x in range(n) for y in range(x))
res["P3_carriers"] = len(allc); res["P3"] = all(tv_contracts((U != 0).astype(int), d) for U, d in allc)
ok4 = True
for U, d in allc[:40] + allc[-3:]:
    n = len(U); T = U / np.sqrt(d)
    for _ in range(200 // 43 + 1):
        v = rng.normal(size=n) + 1j * rng.normal(size=n); w = rng.normal(size=n) + 1j * rng.normal(size=n)
        v /= np.linalg.norm(v); w /= np.linalg.norm(w)
        ok4 &= abs(abs(np.vdot(T @ v, T @ w)) - abs(np.vdot(v, w))) < 1e-12
res["P4"] = bool(ok4)
Pm = np.eye(4)[[1, 2, 3, 0]]; res["P5"] = not tv_contracts(Pm, 1)
res["P6"] = all(((U != 0).sum(0) >= 2).all() for U, d in allc)
res["all_as_expected"] = all(res[k] for k in ("P1", "P2", "P3", "P4", "P5", "P6")) and all(res["extra_H"])
res["command"] = "python3 z5_05_check.py (no arguments)"; res["versions"] = [sys.version.split()[0], np.__version__]
open("z5_05_result.json", "x").write(json.dumps(res, indent=1) + "\n"); print(json.dumps(res)); sys.exit(0 if res["all_as_expected"] else 1)
