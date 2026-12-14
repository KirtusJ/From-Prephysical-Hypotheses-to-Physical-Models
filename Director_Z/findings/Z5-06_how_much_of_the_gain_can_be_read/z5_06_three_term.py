"""Z5-06, third check: carriers with a three-term orthogonality condition (d = 3, full support, n = 3).

Written after reading z5_06_coset_result.json: its Q2 sample qualified almost only on supports where two
columns share two rows, so it never met a three-term condition. Predicates fixed before the first run.
 T1 Fourier carrier g[y][x] = x*y in Z_3: U(D) = {1, 2}, not a coset.                          expect True
 T2 all n = 3, d = 3 carriers with gains in Z_K, first row and column 0 (K^4 carriers), K = 3, 6, 9, 12:
    every non-empty U(D) is NOT a single coset (argument in README: U = -U and 3*k0 not in U).  expect True
 T3 same carriers: U(D) = -U(D).                                                                expect True
Hypothesis (U non-empty) is tested per carrier and counted. Exit 0 iff T1, T2, T3. Refuses to overwrite.
"""
import itertools, json, sys, cmath, math
import numpy as np
def U_of(K, g):
    g = np.array(g); out = []
    for k in range(K):
        A = np.exp(2j * math.pi * k * g / K)
        if np.allclose(A.conj().T @ A, 3 * np.eye(3), atol=1e-9): out.append(k)
    return out
def is_coset(U, K):
    k0 = U[0]; L = sorted((u - k0) % K for u in U)
    return all((a + b) % K in L for a in L for b in L)
res = {}
U = U_of(3, [[0, 0, 0], [0, 1, 2], [0, 2, 1]]); res["T1_U"] = U; res["T1"] = U == [1, 2] and not is_coset(U, 3)
t2 = {}; ok2 = ok3 = True; anyq = False
for K in (3, 6, 9, 12):
    tot = q = cos = sym = 0
    for a, b, c, d in itertools.product(range(K), repeat=4):
        tot += 1; U = U_of(K, [[0, 0, 0], [0, a, b], [0, c, d]])
        if U:
            q += 1; cos += is_coset(U, K); sym += sorted((-u) % K for u in U) == U
    t2[K] = {"carriers": tot, "qualify": q, "coset": cos, "symmetric": sym}
    anyq |= q > 0; ok2 &= cos == 0; ok3 &= sym == q
res["T2_by_K"] = t2; res["T2"] = ok2 and anyq; res["T3"] = ok3 and anyq
res["command"] = "python3 z5_06_three_term.py (no arguments)"; res["versions"] = [sys.version.split()[0], np.__version__]
open("z5_06_three_term_result.json", "x").write(json.dumps(res, indent=1) + "\n"); print(json.dumps(res))
sys.exit(0 if res["T1"] and res["T2"] and res["T3"] else 1)
