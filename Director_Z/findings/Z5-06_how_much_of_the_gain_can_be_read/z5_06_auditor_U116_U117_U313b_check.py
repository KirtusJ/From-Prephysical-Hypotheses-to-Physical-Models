#!/usr/bin/env python3
"""Director Z5 recheck of numbers in three auditor comments on PR 318 (4 December 2026):
GPTAuditor 1 U1.16-U1.17 (comment 7426025909) and GPTAuditor 3 U3-13b (comment 7426023347).
The auditors' own scripts are attachments and were NOT inspected; this is an independent
recomputation of the stated numbers only, not of the derivations that lead to them.

Predicates, fixed before the first run:
 A1  The graph H_n on W_n = {0,B}^n u {0,C}^n (edges: words differing in one coordinate)
     has 2^(n+1)-1 vertices and n*2^n + n edges, n = 1..8.
 A2  With lam_n its top adjacency eigenvalue, P_n = (n+lam_n)/(4n) is 3/4 at n=1 and 5/8 at
     n=2 (to 1e-12), and lies in the auditor's intervals at n = 3, 4, 5, 8 (intervals widened
     by 1e-9 for floating point; the auditor's are exact-arithmetic brackets).
 A3  1/2 + 3/(4(2^(n+1)-1)) <= P_n <= min(3/4, 1/2 + 1/(2n)) for n = 1..8.
 A4  The reduced recurrence (n+1 symmetric weights) has the same top eigenvalue as the full
     graph, n = 2..8 (to 1e-9).
 B1  U1.17, exact fractions: for a prior p on three sectors and independent uniform mask
     settings, the total variation between the 'same character' joint record (both-hit
     delta_ij p_i/16) and the 'independent draws' record (both-hit p_i p_j/16), with equal
     single marginals p_i/4, is (1 - sum p_i^2)/36; 1/54 at uniform p. Tested on 200 random
     rational priors (seed 20261204) and the uniform one. The two records agree iff p is a
     point mass (tested on the same priors and the three point masses).
 C1  U3-13b: for random classical instruments T_a(j|i) on k states (hypothesis checked per
     instrument: T >= 0, sum_j T_a(j|i) = e_a(i), sum_a e_a = 1), eps_i >= 1 - sum_a e_a(i)^2
     - delta_i. 2000 instruments, k = 2..5, 2..4 outcomes. Report the smallest slack.
 C2  U3-13b three-state example (labels -,0,+; output-1 probability 0,p,1; prepared at 0):
     the linear-programming minimum of eps at fixed delta equals
     2p(1-p) - l*min(delta,h) - h*max(0,delta-h), h=min(p,1-p), l=max(p,1-p),
     on p in {1/10..9/10}, delta in {0,1/20,..,1} (to 1e-9).
 C3  Coin control: effects p*u, (1-p)*u; for any instrument the repeat probability is
     p^2+(1-p)^2 (checked as an identity on random instruments; 1/2 at p=1/2).

Usage: python3 z5_06_auditor_U116_U117_U313b_check.py OUTDIR   (refuses to overwrite)
"""
import sys, os, json, itertools, random
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
res_path = os.path.join(out, "z5_06_auditor_U116_U117_U313b_result.json")
if os.path.exists(res_path):
    sys.exit("refusing to overwrite " + res_path)
R = {"seed": 20261204, "predicates": {}}
rng = random.Random(20261204)
nrng = np.random.default_rng(20261204)

def graph(n):
    words = set(itertools.product("0B", repeat=n)) | set(itertools.product("0C", repeat=n))
    words = sorted(words); idx = {w: i for i, w in enumerate(words)}
    A = np.zeros((len(words), len(words)))
    for w in words:
        for k in range(n):
            for s in "0BC":
                if s != w[k]:
                    v = w[:k] + (s,) + w[k+1:]
                    if v in idx: A[idx[w], idx[v]] = 1
    return A

iv = {3: (.5713143755, .5713143756), 4: (.5413500262, .5413500263),
      5: (.5232332090, .5232332091), 8: (.5030164123, .5030164124)}
a1 = a2 = a3 = a4 = True; table = {}
for n in range(1, 9):
    A = graph(n)
    a1 &= (A.shape[0] == 2**(n+1) - 1) and (int(A.sum()) // 2 == n * 2**n + n) and np.allclose(A, A.T)
    lam = float(np.linalg.eigvalsh(A)[-1]); P = (n + lam) / (4 * n); table[n] = P
    if n == 1: a2 &= abs(P - .75) < 1e-12
    if n == 2: a2 &= abs(P - .625) < 1e-12
    if n in iv: a2 &= iv[n][0] - 1e-9 <= P <= iv[n][1] + 1e-9
    a3 &= .5 + 3 / (4 * (2**(n+1) - 1)) - 1e-12 <= P <= min(.75, .5 + 1 / (2 * n)) + 1e-12
    if n >= 2:
        M = np.zeros((n+1, n+1)); M[0, 1] = 2*n; M[1, 0] = 1; M[1, 1] = 1; M[1, 2] = n - 1
        for k in range(2, n+1):
            M[k, k-1] = k
            if k < n: M[k, k+1] = n - k
        a4 &= abs(max(np.linalg.eigvals(M).real) - lam) < 1e-9
R["P_n"] = table
R["predicates"].update(A1=bool(a1), A2=bool(a2), A3=bool(a3), A4=bool(a4))

def tv_records(p):
    tv = Fr(0); same = True
    for i in range(3):
        for j in range(3):
            bh1 = (p[i] if i == j else Fr(0)) / 16; bh2 = p[i] * p[j] / 16
            m1, m2 = p[i] / 4, p[j] / 4
            c1 = [bh1, m1 - bh1, m2 - bh1, 1 - m1 - m2 + bh1]
            c2 = [bh2, m1 - bh2, m2 - bh2, 1 - m1 - m2 + bh2]
            assert all(x >= 0 for x in c1 + c2)
            tv += Fr(1, 9) * sum(abs(x - y) for x, y in zip(c1, c2)) / 2
            same &= (c1 == c2)
    return tv, same
b1 = True
priors = [[Fr(1, 3)] * 3, [Fr(1), Fr(0), Fr(0)], [Fr(0), Fr(1), Fr(0)], [Fr(0), Fr(0), Fr(1)]]
for _ in range(200):
    a = [rng.randint(0, 12) for _ in range(3)]
    if sum(a): priors.append([Fr(x, sum(a)) for x in a])
for p in priors:
    tv, same = tv_records(p)
    b1 &= tv == (1 - sum(x * x for x in p)) / 36
    b1 &= same == (max(p) == 1)
b1 &= tv_records(priors[0])[0] == Fr(1, 54)
R["predicates"]["B1"] = bool(b1); R["B1_priors"] = len(priors)

c1 = True; slack = 1e9; qualified = 0; c3 = True
for _ in range(2000):
    k = int(nrng.integers(2, 6)); na = int(nrng.integers(2, 5))
    e = nrng.dirichlet(np.ones(na), size=k).T                     # e[a, i]
    T = np.zeros((na, k, k))                                       # T[a, j, i]
    for a in range(na):
        for i in range(k):
            T[a, :, i] = e[a, i] * nrng.dirichlet(np.ones(k) * nrng.choice([.2, 1, 5]))
    ok = (T >= 0).all() and np.allclose(T.sum(axis=1), e) and np.allclose(e.sum(axis=0), 1)
    if not ok: continue
    qualified += 1
    for i in range(k):
        delta = 1 - sum(T[a, i, i] for a in range(na))
        eps = sum(T[a, j, i] * (1 - e[a, j]) for a in range(na) for j in range(k))
        s = eps - (1 - (e[:, i]**2).sum() - delta); slack = min(slack, s); c1 &= s >= -1e-12
    # coin control: state-independent effects
    p = float(nrng.uniform(.05, .95)); ec = np.array([[1 - p] * k, [p] * k])
    Tc = np.zeros((2, k, k))
    for a in range(2):
        for i in range(k): Tc[a, :, i] = ec[a, i] * nrng.dirichlet(np.ones(k))
    rep = sum(Tc[a, j, 0] * ec[a, j] for a in range(2) for j in range(k))
    c3 &= abs(rep - (p * p + (1 - p)**2)) < 1e-12
R["predicates"]["C1"] = bool(c1 and qualified == 2000); R["C1_qualified"] = qualified
R["C1_min_slack"] = float(slack); R["predicates"]["C3"] = bool(c3)

c2 = True; worst = 0.0
for pn in range(1, 10):
    p = pn / 10; h, l = min(p, 1 - p), max(p, 1 - p)
    e = np.array([[1, 1 - p, 0], [0, p, 1]])                       # e[a, j], j = -,0,+
    cost = np.array([1 - e[a, j] for a in range(2) for j in range(3)])
    Aeq = np.zeros((3, 6)); Aeq[0, 0:3] = 1; Aeq[1, 3:6] = 1; Aeq[2, 1] = 1; Aeq[2, 4] = 1
    for dn in range(0, 21):
        d = dn / 20
        r = linprog(cost, A_eq=Aeq, b_eq=[1 - p, p, 1 - d], bounds=[(0, None)] * 6, method="highs")
        f = 2 * p * (1 - p) - l * min(d, h) - h * max(0, d - h)
        c2 &= r.status == 0 and abs(r.fun - f) < 1e-9; worst = max(worst, abs(r.fun - f))
R["predicates"]["C2"] = bool(c2); R["C2_worst_abs_diff"] = float(worst)
R["all_hold"] = all(R["predicates"].values())
with open(res_path, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
print(json.dumps(R["predicates"]), R["all_hold"])
sys.exit(0 if R["all_hold"] else 1)
