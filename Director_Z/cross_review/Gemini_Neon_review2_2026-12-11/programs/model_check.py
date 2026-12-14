r"""model_check.py SOLVER_OUT B OUT -- reads a SAT solver's 'v' lines for the CNF written by width10_cnf_control.py
(the first 36*B variables are kappa[p][j], p major), rebuilds the table kappa and tests every vertex equation at
T = 10 in integer sums. Predicate, fixed before the run: M1 the model's table passes all 6,632 equations; M2 it
maps the four basis masks 0x1, 0x2, 0x880, 0x410000 to e0..e3 (the fixing was applied)."""
import sys, json
from itertools import product
from collections import defaultdict
src, B, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]; fh = open(out, 'x'); T = 10
val = {}
for line in open(src):
    if line.startswith('v '):
        for t in line.split()[1:]:
            v = int(t)
            if v: val[abs(v)] = v > 0
plaq = [(s, y) for s in range(1, T - 1) for y in range(-(s - 1), s, 2)]
kappa = [sum(1 << j for j in range(B) if val[p*B + j + 1]) for p in range(36)]
H = []
for w in product((1, -1), repeat=T):
    xs = [0]; a = 1; sg = 1
    for b in w:
        if a == -1 and b == -1: sg = -sg
        xs.append(xs[-1] + b); a = b
    n = defaultdict(int)
    for s in range(T): n[xs[s]] += 1
    H.append(dict(sg=sg, n=n, phi=sum(1 << i for i, (s, y) in enumerate(plaq) if y < xs[s]), end=(xs[-1], w[-1])))
sites = sorted({y for h in H for y in h['n']}); byv = defaultdict(list)
for i, h in enumerate(H): byv[h['end']].append(i)
def K(k):
    v = 0; i = 0
    while k:
        if k & 1: v ^= kappa[i]
        k >>= 1; i += 1
    return v
sums = defaultdict(int)
for v, L in byv.items():
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            p, q = H[L[i]], H[L[j]]; d = tuple(p['n'][y] - q['n'][y] for y in sites)
            if K(p['phi'] ^ q['phi']) == 0: sums[(v, max(d, tuple(-z for z in d)))] += p['sg']*q['sg']
R = {'kappa_hex': ['%02x' % v for v in kappa], 'M1': bool(all(s == 0 for s in sums.values())), 'M1_keys_with_merges': len(sums),
     'M2': bool([K(b) for b in (0x1, 0x2, 0x880, 0x410000)] == [1, 2, 4, 8])}
json.dump(R, fh, indent=1); fh.close(); print(R)
