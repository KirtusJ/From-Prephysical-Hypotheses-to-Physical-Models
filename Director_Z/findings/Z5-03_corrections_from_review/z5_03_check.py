"""Z5-03: Director Z5 recheck of four review corrections (PR 318, 4 December 2026).

Predicates, fixed before the first run. Expected values are the reviewers' claims.
 P1  shift P_k|a u> = |u k> on words of length t over d letters: P_k^T P_k = J_d (x) I  and
     P_k P_k^T = d E_k, for (d,t) in {(2,1),(2,2),(2,3),(3,2)}.          expect True
 P2  rolling record, carrier x -> x xor k, gain -1 on the loop 1->1, root 0. For t=1..8 the
     event S = {0^(t+1), 11 0^(t-1)} has mu(S)=2 and mu(Ext S)=8 (consistency needs 4). expect True
 P3  exhaustive subsets of words of length n from root 0: number of S with mu(Ext S) != 2 mu(S).
     expect 0 failures for every n <= t, and >0 at n = t+1, for t = 1,2,3 (n <= 4).
     Reported: the counts. Reviewer's count t=1,n=2: 6 of 16.
 P4  modular ring Poisson: image of the second difference on (Z_K)^N equals
     {r: sum r = 0 mod K and sum i r_i = 0 mod gcd(N,K)}, every fibre K*gcd(N,K),
     N=3..6, K=2..5.                                                     expect True
 P4b the earlier ledger criterion (sum r = 0 mod K alone) is wrong: N=K=3, r=(2,1,0) unsolvable. expect True
 P5  QG-S1: reviewer's 4x4 sign matrices A,B (complete exchange of both heads of sources 0 and 2):
     both Grams 2I, B obtained from A by exchanging rows 0 and 2, no parallel arcs.  expect True
 P5b d=2 two-block Hadamard carrier, exchange of k heads between source columns with exclusive
     heads, all sign choices on moved arcs: k=1 gives 0 norm-preserving, k=2 gives >0. expect True
 P5c d=4 (4+4 two-block, Sylvester Hadamard), same test for one source pair: k=1,2,3 give 0; k=4 >0. expect True
 P6  QG-S2 branchwise update, 3 sites, Z24, g = 4 - 12 p: ensembles {e0,e1} and {u,v} have the
     same density; after the branchwise phase step their densities differ with trace distance
     sqrt(3)/4 (tolerance 1e-12, double precision on 3x3 matrices); position laws equal. expect True
 P7  nonnegative square R with a branching column cannot have R^T R scalar: exhaustive over
     0/1 matrices of size 2 and 3.                                        expect True
Exit 0 iff every predicate has its expected value. Refuses to overwrite its result file.
"""
import itertools, json, math, sys
from math import gcd
from collections import Counter
import numpy as np
res = {}

def shift_ok(d, t):
    words = list(itertools.product(range(d), repeat=t)); ix = {w: i for i, w in enumerate(words)}
    ok = True
    for k in range(d):
        P = np.zeros((len(words),) * 2, int)
        for w in words: P[ix[w[1:] + (k,)], ix[w]] = 1
        J = np.kron(np.ones((d, d), int), np.eye(d ** (t - 1), dtype=int))
        E = np.diag([1 if w[-1] == k else 0 for w in words])
        ok &= (P.T @ P == J).all() and (P @ P.T == d * E).all()
    return bool(ok)
res["P1"] = all(shift_ok(d, t) for d, t in [(2, 1), (2, 2), (2, 3), (3, 2)])

def amp(w):
    x, s = 0, 1
    for k in w:
        if x == 1 and k == 0: s = -s          # label 0 at vertex 1 is the loop 1->1
        x ^= k
    return x, s
def mu(S, t):
    c = Counter()
    for w in S:
        x, s = amp(w); c[(x, w[-t:])] += s
    return sum(v * v for v in c.values())
def ext(S): return [w + (k,) for w in S for k in (0, 1)]
p2 = []
for t in range(1, 9):
    S = [(0,) * (t + 1), (1, 1) + (0,) * (t - 1)]
    p2.append((t, mu(S, t), mu(ext(S), t)))
res["P2_rows"] = p2; res["P2"] = all(a == 2 and b == 8 for _, a, b in p2)
p3 = {}; ok3 = True
for t in (1, 2, 3):
    for n in range(1, 5):
        W = list(itertools.product((0, 1), repeat=n)); bad = 0
        for m in range(1, 1 << len(W)):
            S = [W[i] for i in range(len(W)) if m >> i & 1]
            bad += mu(ext(S), t) != 2 * mu(S, t)
        p3[f"t={t},n={n}"] = [bad, (1 << len(W))]
        ok3 &= (bad == 0) if n <= t else (bad > 0 if n == t + 1 else True)
res["P3_failures_of_subsets"] = p3; res["P3"] = bool(ok3)

ok4 = True
for N in (3, 4, 5, 6):
    for K in (2, 3, 4, 5):
        h = gcd(N, K)
        C = Counter(tuple((g[(j + 1) % N] - 2 * g[j] + g[j - 1]) % K for j in range(N))
                    for g in itertools.product(range(K), repeat=N))
        Sset = {r for r in itertools.product(range(K), repeat=N)
                if sum(r) % K == 0 and sum(i * r[i] for i in range(N)) % h == 0}
        ok4 &= set(C) == Sset and set(C.values()) == {K * h}
res["P4"] = bool(ok4)
res["P4b"] = not any(tuple((g[(j + 1) % 3] - 2 * g[j] + g[j - 1]) % 3 for j in range(3)) == (2, 1, 0)
                     for g in itertools.product(range(3), repeat=3))

A = np.array([[0, 0, 1, 1], [0, 0, 1, -1], [1, 1, 0, 0], [1, -1, 0, 0]])
B = np.array([[1, 1, 0, 0], [0, 0, 1, -1], [0, 0, 1, 1], [1, -1, 0, 0]])
res["P5"] = bool((A @ A.T == 2 * np.eye(4)).all() and (B @ B.T == 2 * np.eye(4)).all()
                 and (A.T @ A == 2 * np.eye(4)).all() and (B.T @ B == 2 * np.eye(4)).all()
                 and (B[[2, 1, 0, 3]] == A).all())

def partial(H):
    """rows = sources. Two-block carrier [[0,H],[H,0]]; sources 0 (heads in block 2) and d (heads in block 1)."""
    d = len(H); Z = np.zeros((d, d), int); U = np.block([[Z, H], [H, Z]]); out = {}
    hu = [j for j in range(2 * d) if U[0, j]]; hv = [j for j in range(2 * d) if U[d, j]]
    for k in range(1, d + 1):
        tot = val = 0
        for cu in itertools.combinations(hu, k):
            for cv in itertools.combinations(hv, k):
                for sg in itertools.product((1, -1), repeat=2 * k):
                    V = U.copy()
                    for j in cu: V[0, j] = 0
                    for j in cv: V[d, j] = 0
                    for i, j in enumerate(cv): V[0, j] = sg[i]
                    for i, j in enumerate(cu): V[d, j] = sg[k + i]
                    tot += 1; val += bool((V @ V.T == d * np.eye(2 * d)).all())
        out[k] = [tot, val]
    return out
H2 = np.array([[1, 1], [1, -1]]); H4 = np.kron(H2, H2)
r2 = partial(H2); r4 = partial(H4)
res["P5b_trials_valid"] = r2; res["P5c_trials_valid"] = r4
res["P5b"] = r2[1][1] == 0 and r2[2][1] > 0
res["P5c"] = all(r4[k][1] == 0 for k in (1, 2, 3)) and r4[4][1] > 0

z = math.sqrt(3) / 2
def step(q):
    q = np.array(q, complex); p = abs(q) ** 2; g = 4 - 12 * p
    assert np.allclose(g, np.round(g)) and np.allclose((np.ones((3, 3)) - 3 * np.eye(3)) @ g, 36 * p - 12)
    q2 = np.exp(2j * np.pi * g / 24) * q; return np.outer(q2, q2.conj())
dA = (step([1, 0, 0]) + step([0, 1, 0])) / 2; dB = (step([z, .5, 0]) + step([.5, -z, 0])) / 2
rho0 = (np.outer([z, .5, 0], [z, .5, 0]) + np.outer([.5, -z, 0], [.5, -z, 0])) / 2
td = 0.5 * np.abs(np.linalg.eigvalsh(dA - dB)).sum()
res["P6_trace_distance"] = td
res["P6"] = bool(np.allclose(rho0, np.diag([.5, .5, 0])) and abs(td - math.sqrt(3) / 4) < 1e-12
                 and np.allclose(np.diag(dA), np.diag(dB)))

ok7 = True; n7 = 0
for n in (2, 3):
    for bits in itertools.product((0, 1), repeat=n * n):
        R = np.array(bits).reshape(n, n); G = R.T @ R
        if (R.sum(0) >= 2).any():
            n7 += 1; ok7 &= not (G == G[0, 0] * np.eye(n)).all() or G[0, 0] == 0
res["P7_branching_matrices_tested"] = n7; res["P7"] = bool(ok7)

res["all_as_expected"] = all(res[k] for k in ("P1", "P2", "P3", "P4", "P4b", "P5", "P5b", "P5c", "P6", "P7"))
res["command"] = "python3 z5_03_check.py (no arguments)"; res["python"] = sys.version.split()[0]; res["numpy"] = np.__version__
open("z5_03_result.json", "x").write(json.dumps(res, indent=1) + "\n")
print(json.dumps(res, indent=1)); sys.exit(0 if res["all_as_expected"] else 1)
