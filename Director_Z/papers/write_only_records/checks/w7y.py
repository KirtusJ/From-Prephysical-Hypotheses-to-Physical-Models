r"""w7y.py OUT -- Director Z5, 5 Dec 2026. Independent check of the other director's certificate table (w7_randomized_section.tex
at 3dfafff) for the fixed-run seven-step position obstruction. Own enumeration; no code from the other side.
Predicates fixed first:
 Y0 control: 128 histories; 15 free left edges (t=2..6, x=-t+2..t-2); 860 unordered same-vertex pairs.
 Y1 the formal tag difference k = h xor h' (free left edges used) agrees with my plaquette-set difference: same k <=> same
    enclosed plaquette set (a bijection on the occurring values); 199 distinct values.
 Y2 the integers 1,4,272,8208 decode to edges (2,0); (3,1); (4,0)+(5,1); (4,0)+(6,2) and span a 4-dim space S whose
    15 nonzero elements all occur.
 Y3 with weights (13,3,14,42) on sites (-2,-1,0,1), r = d.w mod 46, f=min(r,46-r), and the table y, every occurring k
    has c(k) = sum over unordered pairs with difference k of sigma sigma' y[x,f] >= 1 if k in S\0, >= 0 otherwise (exact).
 Y4 control (Born): for 30 random linear H into F_2^3, 64(P_j(x)-B_7(x)) computed by the tag formula with amplitudes
    equals sum_f (A_H)_{x f} cos(2 pi j f/46) at j=0..45 (tolerance 1e-9), and sum_{x,f} y (A_H) = sum_{k in ker H\0} c(k) >= 1.
 Y5 control: the 4-bit run of Proposition 'every later horizon' gives sum_{merged pairs} y = 0, every folded coefficient
    (A)_{x f} = 0 (exact integers), and P_j = B_7 at all 46 j by the Born computation (tolerance 1e-12).
    (Added after a review by the other director, PR 293 comment 7445712528: the first version tested only the sum.)
 Y5n negative control: the same run without its tick-6 write has some nonzero coefficient.
"""
import sys, os, json, math, cmath, random
from fractions import Fraction as Fr
from itertools import product
from collections import defaultdict
out = sys.argv[1]; assert not os.path.exists(out)
T = 7
free = [(t, x) for t in range(2, 7) for x in range(-t + 2, t - 1, 2)]
fidx = {e: i for i, e in enumerate(free)}
plaq = [(s, y) for s in range(1, T - 1) for y in range(-(s - 1), s, 2)]
H = []
for w in product((1, -1), repeat=T):
    xs = [0]; a = 1; sg = 1
    for b in w:
        if a == -1 and b == -1: sg = -sg
        xs.append(xs[-1] + b); a = b
    h = 0
    for t in range(1, 7):
        if w[t - 1] == -1 and (t, xs[t]) in fidx: h ^= 1 << fidx[(t, xs[t])]
    phi = sum(1 << i for i, (s, y) in enumerate(plaq) if y < xs[s])
    n = defaultdict(int)
    for s in range(T): n[xs[s]] += 1
    H.append(dict(w=w, xs=xs, sg=sg, h=h, phi=phi, n=n, end=(xs[-1], w[-1])))
byv = defaultdict(list)
for i, q in enumerate(H): byv[q['end']].append(i)
W = {-2: 13, -1: 3, 0: 14, 1: 42}
pairs = []
for v, L in byv.items():
    for a in range(len(L)):
        for b in range(a + 1, len(L)):
            p, q = H[L[a]], H[L[b]]
            r = sum(W.get(y, 0) * (p['n'][y] - q['n'][y]) for y in set(p['n']) | set(q['n'])) % 46
            pairs.append((L[a], L[b], p['h'] ^ q['h'], p['phi'] ^ q['phi'], v[0], min(r, 46 - r), p['sg'] * q['sg']))
rec = {'argv': sys.argv[1:]}
rec['Y0'] = (len(H) == 128 and len(free) == 15 and len(pairs) == 860)
m1, m2 = {}, {}
ok = True
for (_, _, k, e, *_rest) in pairs:
    if m1.setdefault(k, e) != e or m2.setdefault(e, k) != k: ok = False
rec['Y1'] = ok and len(m1) == 199; rec['distinct_k'] = len(m1)
dec = lambda m: [free[i] for i in range(15) if m >> i & 1]
basis = [1, 4, 272, 8208]
rec['Y2_decoded'] = [dec(m) for m in basis]
span = {0}
for v in basis: span |= {v ^ s for s in span}
Snz = span - {0}
rec['Y2'] = (rec['Y2_decoded'] == [[(2, 0)], [(3, 1)], [(4, 0), (5, 1)], [(4, 0), (6, 2)]] and len(Snz) == 15 and Snz <= set(m1))
y = {(-3, 18): 1, (-1, 0): 1, (-1, 14): -1, (-1, 18): -1, (1, 10): -1, (1, 11): 1, (1, 21): 2, (1, 22): Fr(-3, 2),
     (3, 3): 2, (3, 4): Fr(1, 2), (3, 7): -1, (3, 17): 1, (3, 21): 2, (5, 4): Fr(1, 2), (5, 7): 4, (5, 17): 1}
c = defaultdict(Fr)
for (_, _, k, e, x, f, s) in pairs: c[k] += s * Fr(y.get((x, f), 0))
rec['Y3_min_on_S'] = str(min(c[k] for k in Snz)); rec['Y3_min_off_S'] = str(min(c[k] for k in m1 if k not in Snz))
rec['Y3'] = all(c[k] >= 1 for k in Snz) and all(c[k] >= 0 for k in m1)
rng = random.Random(20261205); worst = 0; okY4 = True
B7 = {2 * j - 7: math.comb(7, j) for j in range(8)}
def check_run(tag, Aout=None):
    global worst
    A = defaultdict(int); lam = Fr(0)
    for (i, j, k, e, x, f, s) in pairs:
        if tag[i] == tag[j]: A[(x, f)] += s; lam += s * Fr(y.get((x, f), 0))
    for jj in range(46):
        V = {yy: 2 * math.pi * jj * W[yy] / 46 for yy in W}
        amp = defaultdict(complex)
        for i, q in enumerate(H):
            amp[(q['end'], tag[i])] += q['sg'] * cmath.exp(-1j * sum(V.get(yy, 0) * cnt for yy, cnt in q['n'].items()))
        P = defaultdict(float)
        for (v, _), Aa in amp.items(): P[v[0]] += abs(Aa) ** 2
        for x in B7:
            pred = sum(val * math.cos(2 * math.pi * jj * f / 46) for (xx, f), val in A.items() if xx == x)
            worst = max(worst, abs((P[x] - B7[x]) / 2 - pred))
            if Aout is not None: Aout['born_dev'] = max(Aout.get('born_dev', 0), abs(P[x] / 128 - B7[x] / 128))
    if Aout is not None: Aout['A'] = dict(A)
    return lam
for _ in range(30):
    Hm = [rng.getrandbits(15) for _ in range(3)]
    tag = [tuple(bin(q['h'] & r_).count('1') & 1 for r_ in Hm) for q in H]
    lam = check_run(tag)
    okY4 &= lam >= 1
rec['Y4_worst'] = worst; rec['Y4'] = okY4 and worst < 1e-9
def every_tag(w):
    x, a, cc = 0, 1, 0
    for t, b in enumerate(w, 1):
        x += b; a = b
        if t == 2: cc ^= int(x == 0) | (int(x == 0 and a == 1) << 1)
        if t == 3 and a == -1 and x != -1: cc ^= 2
        if 5 <= t <= 6 and a == -1: cc ^= 1 << (2 + t - 5)
    return cc
Ae = {}
lam = check_run([every_tag(q['w']) for q in H], Ae)
rec['Y5_lambda'] = str(lam)
rec['Y5_max_abs_coefficient'] = max([abs(v) for v in Ae['A'].values()] + [0])
rec['Y5_max_born_dev'] = Ae['born_dev']
rec['Y5'] = (lam == 0 and rec['Y5_max_abs_coefficient'] == 0 and Ae['born_dev'] < 1e-12)
# negative control for Y5: the same run without its tick-6 write must have a nonzero coefficient
def every_tag_no6(w):
    return every_tag(w) & ~(1 << 3)
An = {}
check_run([every_tag_no6(q['w']) for q in H], An)
rec['Y5n_max_abs_coefficient'] = max(abs(v) for v in An['A'].values())
rec['Y5n'] = rec['Y5n_max_abs_coefficient'] > 0
rec['all_pass'] = all(rec[k] for k in ('Y0', 'Y1', 'Y2', 'Y3', 'Y4', 'Y5', 'Y5n'))
open(out, 'x').write(json.dumps(rec, indent=1) + '\n'); print(json.dumps(rec, indent=1))
