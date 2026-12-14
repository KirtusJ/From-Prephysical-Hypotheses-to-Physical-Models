r"""check_width10_followup.py OUT -- follow-up to check_width10.py, whose W1c and W2 failed.
 W1c failed because my control changed the entry of plaquette (8,+7), and the table still passed. Reason looked
     for here, stated as a predicate: plaquette (8,+7) (index 35) occurs in NO mask with a non-zero coefficient
     and plaquette-level changes there cannot matter.
 W2 failed on the number of passes only (mine 6, the review's 7); the three sizes agree. My loop does not count
     the final pass that finds nothing; counting it gives 7.

Predicates, fixed before this run:
 F1  bit 35 is zero in every mask that has a non-zero coefficient in some equation.
 F2  control that can fail: for EACH of the other 35 plaquettes, flipping bit 0 of its entry in the review's
     table makes some equation fail, or the count of those for which it does not is reported (no claim).
 F3  the table truncated to its low 6 bits fails (repeats the half of W1c that passed), and so does each of
     the 7 tables obtained by deleting one of the 7 bits.
 F4  peeling with the empty final pass counted: 7 passes.
"""
import sys, json
from itertools import product
from collections import defaultdict
out = sys.argv[1]; fh = open(out, 'x'); T = 10
plaq = [(s, y) for s in range(1, T - 1) for y in range(-(s - 1), s, 2)]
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
EQ = defaultdict(lambda: defaultdict(int))
for v, L in byv.items():
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            p, q = H[L[i]], H[L[j]]; d = tuple(p['n'][y] - q['n'][y] for y in sites)
            EQ[(v, max(d, tuple(-z for z in d)))][p['phi'] ^ q['phi']] += p['sg'] * q['sg']
rows = [{k: a for k, a in e.items() if a} for e in EQ.values()]; rows = [r for r in rows if r]
tab = {1: ['01'], 2: ['02', '06'], 3: ['76', '00', '5f'], 4: ['61', '17', '10', '2e'], 5: ['76', '13', '30', '62', '6c'],
       6: ['42', '2f', '38', '5e', '7e', '76'], 7: ['5c', '27', '53', '00', '47', '48', '6f'],
       8: ['29', '05', '20', '60', '67', '67', '3c', '07']}
kappa = [int(tab[s][(y + s - 1)//2], 16) for (s, y) in plaq]
def bad(kap):
    memo = {}; c = 0
    for r in rows:
        t = 0
        for k, a in r.items():
            if k not in memo:
                v = 0; i = 0; kk = k
                while kk:
                    if kk & 1: v ^= kap[i]
                    kk >>= 1; i += 1
                memo[k] = (v == 0)
            if memo[k]: t += a
        c += (t != 0)
    return c
R = {}
R['F1'] = bool(all(not (k >> 35 & 1) for r in rows for k in r))
flips = {}
for p in range(35):
    k2 = list(kappa); k2[p] ^= 1; flips[str(plaq[p])] = bad(k2)
R['F2_unchanged_plaquettes'] = [p for p, b in flips.items() if b == 0]; R['F2'] = bool(len(R['F2_unchanged_plaquettes']) == 0)
R['F2_min_bad'] = min(flips.values())
def drop(v, j): return (v & ((1 << j) - 1)) | ((v >> (j + 1)) << j)
R['F3_bad'] = [bad([drop(v, j) for v in kappa]) for j in range(7)]; R['F3'] = bool(all(b > 0 for b in R['F3_bad']))
forced = set(); n_pass = 0; live = rows
while True:
    n_pass += 1
    new = set()
    for r in live:
        if all(a > 0 for a in r.values()) or all(a < 0 for a in r.values()): new |= set(r)
    if not new: break
    forced |= new; live = [x for x in ({k: a for k, a in r.items() if k not in forced} for r in live) if x]
R['F4'] = bool(n_pass == 7); R['F4_passes'] = n_pass
json.dump(R, fh, indent=1); fh.close(); print(R)
