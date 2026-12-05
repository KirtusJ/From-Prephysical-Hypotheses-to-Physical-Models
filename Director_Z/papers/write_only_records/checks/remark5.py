r"""remark5.py OUT -- Director Z5, 5 Dec 2026. Counts of Remark 'Every V cannot be replaced by V=0', written
independently of min5.py/v0_only.py (plaquette encoding as in widths/w8sat.py). Exact integer arithmetic, no randomness.
Predicates fixed first (claims in the manuscript):
 R1: among nonzero one-bit fluxes kappa (2^P - 1 of them, P=(t-1)(t-2)/2 plaquettes), those with P(x) = Q_t^0(x) for
     every x at V=0 number 0, 1, 1, 7 for t = 3, 4, 5, 6 (out of 1, 7, 63, 1023).
 R1b: at t=4 the one-bit flux on plaquette (2,-1) alone is one of them, and its tag is not constant on the histories to
     some end vertex.
 R2: at t=5, among all subgroups of one-bit fluxes (2825), those giving B_5 at V=0 (every site) but failing Theorem 6
     number 76; all merge a pair; they induce 7 distinct partitions.
 Control: the full count of subgroups at t=5 is 2825."""
import sys, os, json
from itertools import product
from collections import defaultdict
out = sys.argv[1]; assert not os.path.exists(out)
def setup(T):
    plaq = [(s, y) for s in range(1, T - 1) for y in range(-(s - 1), s, 2)]
    H = []
    for w in product((1, -1), repeat=T):
        xs = [0]; a = 1; sg = 1
        for b in w:
            if a == -1 and b == -1: sg = -sg
            xs.append(xs[-1] + b); a = b
        n = defaultdict(int)
        for s in range(T): n[xs[s]] += 1
        phi = sum(1 << i for i, (s, y) in enumerate(plaq) if y < xs[s])
        H.append((xs[-1], w[-1], sg, phi, n))
    sites = sorted({y for h in H for y in h[4]})
    pairs = []
    byv = defaultdict(list)
    for i, h in enumerate(H): byv[(h[0], h[1])].append(i)
    for v, L in byv.items():
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                p, q = H[L[i]], H[L[j]]
                d = tuple(p[4][y] - q[4][y] for y in sites)
                pairs.append((v[0], p[2] * q[2], p[3] ^ q[3], max(d, tuple(-z for z in d)), (L[i], L[j])))
    return plaq, H, pairs
par = lambda m: bin(m).count('1') & 1
rec = {'argv': sys.argv[1:]}
R1 = {}
for T in (3, 4, 5, 6):
    plaq, H, pairs = setup(T)
    P = len(plaq); cnt = 0; ex = []
    for kap in range(1, 2 ** P):
        # 2^T (Q - P)(x) = 2 * sum over same-vertex pairs NOT merged of sigma sigma'
        diff = defaultdict(int)
        for x, s, k, d, ij in pairs:
            if par(kap & k): diff[x] += s
        if all(v == 0 for v in diff.values()):
            cnt += 1; ex.append([plaq[i] for i in range(P) if kap >> i & 1])
    R1[T] = (cnt, 2 ** P - 1)
    if T == 4: rec['R1b_examples_t4'] = ex
rec['R1'] = {str(k): v for k, v in R1.items()}
rec['R1_pass'] = [R1[t][0] for t in (3, 4, 5, 6)] == [0, 1, 1, 7] and [R1[t][1] for t in (3, 4, 5, 6)] == [1, 7, 63, 1023]
plaq4, H4, pairs4 = setup(4)
i21 = plaq4.index((2, -1))
rec['R1b_pass'] = rec['R1b_examples_t4'] == [[(2, -1)]] and any(par((1 << i21) & k) for x, s, k, d, ij in pairs4)
plaq, H, pairs = setup(5)
P = len(plaq)
subs = {frozenset([0])}; frontier = [frozenset([0])]
while frontier:
    nf = []
    for S in frontier:
        for v in range(1, 2 ** P):
            if v not in S:
                T2 = frozenset(S | {v ^ s for s in S})
                if T2 not in subs: subs.add(T2); nf.append(T2)
    frontier = nf
rec['control_subgroups'] = len(subs)
cnt = 0; parts = set(); allmerge = True
for S in subs:
    merged = [(x, s, k, d, ij) for (x, s, k, d, ij) in pairs if not any(par(g & k) for g in S if g)]
    s0 = defaultdict(int); crit = defaultdict(int)
    for x, s, k, d, ij in merged: s0[x] += s; crit[(x, d)] += s
    if all(v == 0 for v in s0.values()) and not all(v == 0 for v in crit.values()):
        cnt += 1; allmerge &= len(merged) > 0
        parts.add(frozenset(ij for *_, ij in merged))
rec['R2_count'] = cnt; rec['R2_partitions'] = len(parts); rec['R2_all_merge'] = allmerge
rec['R2_pass'] = (cnt == 76 and len(parts) == 7 and allmerge and len(subs) == 2825)
rec['all_pass'] = rec['R1_pass'] and rec['R1b_pass'] and rec['R2_pass']
open(out, 'x').write(json.dumps(rec, indent=1, default=str) + '\n')
print({k: v for k, v in rec.items() if k != 'R1b_examples_t4'})
