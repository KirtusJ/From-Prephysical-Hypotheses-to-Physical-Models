"""Z5-06, second check: is U(D) a single coset of a subgroup of the character group?

Predicates fixed before the first run. Carriers sampled with seed 20261204; hypothesis (U(D) non-empty) tested per carrier.
 Q1 d = 2, n = 4 vertices, gains in Z_8, loops allowed, no parallel arcs, 200000 sampled carriers:
    every non-empty U(D) is a coset k0 + L of a subgroup L of Z_8.                               expect True (proved in README)
 Q2 d = 3, n = 4 vertices (support J - I and random supports), gains in Z_6 and Z_12, 200000 sampled each:
    report how many non-empty U(D) are NOT a single coset.                                       measured only, no expectation
To raise the share of qualifying samples, columns are drawn so that paired columns share a support (d = 2).
Exit 0 iff Q1 holds. Refuses to overwrite its result file.
"""
import itertools, json, sys, cmath, math, random
import numpy as np
random.seed(20261204)
def U_of(K, cols, n, d):
    out = []
    for k in range(K):
        A = np.zeros((n, n), complex)
        for x, col in enumerate(cols):
            for y, g in col: A[y, x] = cmath.exp(2j * math.pi * k * g / K)
        if np.allclose(A.conj().T @ A, d * np.eye(n), atol=1e-9): out.append(k)
    return out
def is_coset(U, K):
    k0 = U[0]; L = sorted((u - k0) % K for u in U)
    return all((a + b) % K in L for a in L for b in L)
res = {}
K = 8; n = 4; q = bad = 0
for _ in range(200000):
    pairs = random.choice([((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))])
    sup = {}
    for pr in pairs:
        s = tuple(random.sample(range(n), 2))
        for x in pr: sup[x] = s
    if random.random() < 0.2: sup = {x: tuple(random.sample(range(n), 2)) for x in range(n)}
    cols = [[(y, random.randrange(K)) for y in sup[x]] for x in range(n)]
    U = U_of(K, cols, n, 2)
    if U: q += 1; bad += not is_coset(U, K)
res["Q1_sampled_qualify_notcoset"] = [200000, q, bad]; res["Q1"] = q > 0 and bad == 0
q2 = {}
for K in (6, 12):
    qq = nb = 0; ex = None
    for _ in range(200000):
        if random.random() < 0.7: sup = {x: tuple(y for y in range(4) if y != x) for x in range(4)}
        else: sup = {x: tuple(random.sample(range(4), 3)) for x in range(4)}
        cols = [[(y, random.randrange(K)) for y in sup[x]] for x in range(4)]
        U = U_of(K, cols, 4, 3)
        if U:
            qq += 1
            if not is_coset(U, K): nb += 1; ex = ex or [cols, U]
    q2[K] = [200000, qq, nb, ex]
res["Q2_by_K_sampled_qualify_notcoset_example"] = q2
res["command"] = "python3 z5_06_coset.py (no arguments)"; res["versions"] = [sys.version.split()[0], np.__version__]
open("z5_06_coset_result.json", "x").write(json.dumps(res, indent=1) + "\n"); print(json.dumps(res)); sys.exit(0 if res["Q1"] else 1)
