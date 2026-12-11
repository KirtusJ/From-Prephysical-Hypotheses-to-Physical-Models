r"""check_neon3.py OUT -- Director Z6, 11 December 2026. Check of the third relayed "Gemini Neon" review (width).
Equations built as in ../../Gemini_Neon_review2_2026-12-11/programs/check_width10.py (itself as satwidth.py of Z6-01):
vertex law, histories of T ticks, plaquettes (s, y) for s = 1..T-2, y = -(s-1)..(s-1) step 2; a row is a pair-class
(end vertex, normalised visit-count difference); a mask k (bit i = plaquette i) has m_k = [kappa(k) = 0] for an XOR
register kappa; each row is sum c_k m_k = 0. "Forbidden" = m_k = 0 is forced, i.e. kappa(k) != 0 for every register.
If every non-zero vector of a d-dimensional span of plaquette sets is forbidden, kappa is injective on it: width >= d.

Deduction used here (integer only, no LP, no SAT), "propagation": a state is a span Z of masks with m = 1 (kappa = 0)
and a set F0 of masks with m = 0. A row with known part S and unknown coefficients has range [S+neg, S+pos]; 0 outside
it is a contradiction; S+neg = 0 forces negative unknowns to 1 and positive to 0; S+pos = 0 the reverse. m = 1 adds
the mask to Z (closed under XOR); a member of Z in F0 is a contradiction. Global run from the empty state = sign peeling
and its consequences. "Probing" a mask k: start from the global state with k in Z; a contradiction forbids k.

Predicates, fixed before the first run:
 N1 T = 9 vertex: number of distinct non-zero masks with a non-zero coefficient is the review's 2,176 (mine printed).
 N2 T = 9: global propagation plus probing of every unknown mask, repeated to a fixed point, forbids the review's
    1,921 masks (mine printed; the review's "subspace-closure probing" is not specified, so N2 may fail on method).
 N3 T = 9: both staircases [-2,-1] = {(2,-1),(3,-2),(4,-1),(5,-2),(6,-1),(7,-2)} and [+1,+2] = {(2,1),(3,2),...,(7,2)}
    have all 63 non-zero span vectors forbidden by MY procedure. If so, w_V(9) >= 6 with no solver, here.
 N4 T = 10: global propagation, then probing restricted to the span vectors of the four staircases [-2,-1], [+1,+2]
    (s = 2..8, dimension 7) and [-3,-2], [+2,+3] (s = 3..8, dimension 6): each staircase keeps at least one
    non-forbidden non-zero vector (the review's "every staircase breaks"); counts printed beside 36, 41, 2, 2.
 N5 soundness control: the review-2 seven-bit T = 10 table (supplied in review 2, passes all T = 10 vertex rows,
    see that review's W1) has kappa(k) != 0 on every mask my T = 10 procedure forbids, and passes every row.
 N6 one-more-tick restriction, as the review states it: that table's first 28 entries (plaquettes with s <= 7) pass
    every row of the T = 9 POSITION law (rows summed over the final coin at fixed end position and difference).
"""
import sys, json, time
from itertools import product
from collections import defaultdict
out = sys.argv[1]; fh = open(out, 'x'); R = {}
def build(T, mode):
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
        H.append(dict(sg=sg, n=n, phi=phi, end=(xs[-1], w[-1])))
    sites = sorted({y for h in H for y in h['n']})
    byv = defaultdict(list)
    for i, h in enumerate(H): byv[h['end']].append(i)
    EQ = defaultdict(lambda: defaultdict(int))
    for v, L in byv.items():
        key0 = v if mode == 'vertex' else v[0]
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                p, q = H[L[i]], H[L[j]]
                d = tuple(p['n'][y] - q['n'][y] for y in sites)
                EQ[(key0, max(d, tuple(-z for z in d)))][p['phi'] ^ q['phi']] += p['sg'] * q['sg']
    rows = [{k: a for k, a in e.items() if a != 0} for e in EQ.values()]
    return plaq, [r for r in rows if r]
class Contra(Exception): pass
def span_add(Z, k):
    if k in Z: return []
    new = [z ^ k for z in Z]; Z.update(new); return new
def propagate(rows, byk, Z, F0, queue_rows):
    pending = set(queue_rows)
    while pending:
        ri = pending.pop(); r = rows[ri]; S = 0; pos = 0; neg = 0; unk = []
        for k, c in r.items():
            if k in Z: S += c
            elif k in F0: pass
            else:
                unk.append((k, c))
                if c > 0: pos += c
                else: neg += c
        if S + neg > 0 or S + pos < 0: raise Contra
        sets1, sets0 = [], []
        if unk and S + neg == 0:
            sets1 = [k for k, c in unk if c < 0]; sets0 = [k for k, c in unk if c > 0]
        elif unk and S + pos == 0:
            sets1 = [k for k, c in unk if c > 0]; sets0 = [k for k, c in unk if c < 0]
        for k in sets0:
            if k in Z: raise Contra
            if k not in F0:
                F0.add(k); pending.update(byk.get(k, ()))
        for k in sets1:
            if k in F0: raise Contra
            for z in span_add(Z, k):
                if z in F0: raise Contra
                pending.update(byk.get(z, ()))
def analyse(rows, probe_set=None, fixpoint=True):
    byk = defaultdict(list)
    for i, r in enumerate(rows):
        for k in r: byk[k].append(i)
    masks = set(byk); Z = {0}; F0 = set()
    propagate(rows, byk, Z, F0, range(len(rows)))
    glob = (set(Z), set(F0)); forced_by_peel = len(F0 & masks)
    while True:
        Zg, Fg = glob; newf = set()
        cand = [k for k in (masks if probe_set is None else probe_set) if k not in Fg and k not in Zg and k in masks]
        for k in cand:
            Z = set(Zg); F0 = set(Fg)
            try:
                for z in span_add(Z, k):
                    if z in F0: raise Contra
                propagate(rows, byk, Z, F0, [i for z in Z for i in byk.get(z, ())])
            except Contra:
                newf.add(k)
        if not newf: break
        Z = set(Zg); F0 = Fg | newf
        propagate(rows, byk, Z, F0, [i for k in newf for i in byk.get(k, ())])
        glob = (Z, F0)
        if not fixpoint: break
    return masks, forced_by_peel, glob
def stair(plaq, pairs):
    idx = [plaq.index(p) for p in pairs]
    vecs = []
    for c in range(1, 1 << len(idx)):
        v = 0
        for j, i in enumerate(idx):
            if c >> j & 1: v |= 1 << i
        vecs.append(v)
    return vecs
def zig(lo, hi, s0, s1):
    out = []
    for s in range(s0, s1 + 1):
        y = lo if (lo - (s - 1)) % 2 == 0 else hi
        out.append((s, y))
    return out
t0 = time.time()
plaq9, rows9 = build(9, 'vertex')
masks9, peel9, (Z9, F9) = analyse(rows9)
R['N1_mine'] = len(masks9); R['N1'] = len(masks9) == 2176
R['N2_mine'] = dict(peel=peel9, forbidden=len(F9 & masks9), m_equal_1_forced=len((Z9 - {0}) & masks9)); R['N2'] = len(F9 & masks9) == 1921
st9 = {'[-2,-1]': zig(-2, -1, 2, 7), '[+1,+2]': zig(1, 2, 2, 7)}
R['N3_stairs'] = {k: v for k, v in st9.items()}
n3 = {}
for nm, pairs in st9.items():
    vecs = stair(plaq9, pairs); n3[nm] = dict(vectors=len(vecs), present=sum(v in masks9 for v in vecs), forbidden=sum(v in F9 for v in vecs))
R['N3_counts'] = n3; R['N3'] = all(c['forbidden'] == 63 for c in n3.values())
R['t_T9'] = round(time.time() - t0, 1)
plaq10, rows10 = build(10, 'vertex')
st10 = {'[-2,-1]': zig(-2, -1, 2, 8), '[+1,+2]': zig(1, 2, 2, 8), '[-3,-2]': zig(-3, -2, 3, 8), '[+2,+3]': zig(2, 3, 3, 8)}
probe = set(v for pairs in st10.values() for v in stair(plaq10, pairs))
masks10, peel10, (Z10, F10) = analyse(rows10, probe_set=probe)
n4 = {}
for nm, pairs in st10.items():
    vecs = stair(plaq10, pairs); n4[nm] = dict(dim=len(pairs), vectors=len(vecs), present=sum(v in masks10 for v in vecs),
                                               forbidden=sum(v in F10 for v in vecs), survivors=sum(v not in F10 for v in vecs))
R['N4_counts'] = n4; R['N4_review_survivors'] = {'[-2,-1]': 36, '[+1,+2]': 41, '[-3,-2]': 2, '[+2,+3]': 2}
R['N4'] = all(c['survivors'] >= 1 for c in n4.values())
R['N4_forbidden_total_T10'] = dict(peel=peel10, after_probing=len(F10 & masks10), masks=len(masks10))
tab = {1: ['01'], 2: ['02', '06'], 3: ['76', '00', '5f'], 4: ['61', '17', '10', '2e'], 5: ['76', '13', '30', '62', '6c'],
       6: ['42', '2f', '38', '5e', '7e', '76'], 7: ['5c', '27', '53', '00', '47', '48', '6f'],
       8: ['29', '05', '20', '60', '67', '67', '3c', '07']}
kap10 = [int(tab[s][(y + s - 1)//2], 16) for (s, y) in plaq10]
def kv(kap, k):
    v = 0; i = 0
    while k:
        if k & 1: v ^= kap[i]
        k >>= 1; i += 1
    return v
def bad_rows(kap, rows): return sum(1 for r in rows if sum(c * (kv(kap, k) == 0) for k, c in r.items()) != 0)
viol = sum(1 for k in F10 if k in masks10 and kv(kap10, k) == 0)
viol_Z = sum(1 for k in Z10 if k and kv(kap10, k) != 0)
R['N5_detail'] = dict(bad_rows_T10=bad_rows(kap10, rows10), forbidden_but_kappa0=viol, forced1_but_kappa_nonzero=viol_Z)
R['N5'] = R['N5_detail'] == dict(bad_rows_T10=0, forbidden_but_kappa0=0, forced1_but_kappa_nonzero=0)
plaq9p, rows9p = build(9, 'position')
assert plaq9p == plaq10[:28]
R['N6_detail'] = dict(position_rows_T9=len(rows9p), bad=bad_rows(kap10[:28], rows9p)); R['N6'] = R['N6_detail']['bad'] == 0
R['t_total'] = round(time.time() - t0, 1)
json.dump({k: v for k, v in R.items() if not k.startswith('t_')}, fh, indent=1, default=str); fh.close()
print(json.dumps(R, default=str))
