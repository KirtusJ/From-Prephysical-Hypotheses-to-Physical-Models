r"""check_givens.py OUT -- Director Z6, 11 December 2026.
Finding Z6-01 takes two theorems of paper B5 as given ("Registers are fluxes", "Criterion"). This program tests
them directly from the walk at small horizons, without using either: tags are computed from explicit write
programs, weights from amplitudes. Seed 20261211.

Model (the paper's givens as this side reads them): history h = (a_1..a_t), a_0 = +1, x_s = sum of steps;
amplitude 2^{-t/2} sigma(h) exp(-i sum_{s=0}^{t-1} V(x_s)); a one-bit write-only register XORs g_s(x_s, a_s) into
its bit after each tick s = 1..t; a b-bit register is b such bits; the weight of an end vertex v is the sum over
tags of |sum of amplitudes of histories ending at v with that tag|^2.

Predicates, fixed before the first run:
 F1 (fluxes, part a, convention-free): for random write programs (t = 5, 6, 7; 200 one-bit programs each) there is
    a function kappa on plaquettes such that tag(h) + tag(h') = sum of kappa over the enclosed set for EVERY pair
    with a common end vertex. kappa is solved from the pairs that enclose exactly one plaquette and then tested
    on all pairs. Also reported: whether every plaquette is enclosed alone by some pair.
 F2 (fluxes, part b): the linear map (write program g) -> kappa has rank |P| at t = 5, 6, 7 (so every flux arises).
 F3 (criterion, vertex law): at t = 5, for every one of the 2,825 subspaces L of F_2^6 used as kernel: the
    integer key test (all keys zero) agrees with the numerical test "max over 8 random potentials of the largest
    deviation of a vertex weight from the count law is below 1e-9". Reported: the largest deviation among
    key-passing kernels and the smallest among key-failing ones (the separation is the evidence, not 1e-9).
 F4 the same for the position law.
 F5 control: the trivial kernel L = everything (no record) gives the walker's own law, which differs from the
    count at t = 5 (deviation > 1e-3 at zero potential), and L = 0 (full separation) gives the count.
"""
import sys, os, json, random, cmath, math
from itertools import product
from collections import defaultdict
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
rng = random.Random(20261211)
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
        H.append(dict(w=w, xs=xs, sg=sg, n=n, end=(xs[-1], w[-1])))
    byv = defaultdict(list)
    for i, h in enumerate(H): byv[h['end']].append(i)
    pidx = {p: i for i, p in enumerate(plaq)}
    pairs = []
    for v, L in byv.items():
        for a in range(len(L)):
            for b in range(a + 1, len(L)):
                p, q = H[L[a]], H[L[b]]; e = 0
                for s in range(1, T - 1):
                    lo, hi = sorted((p['xs'][s], q['xs'][s]))
                    for y in range(lo + 1, hi):
                        if (y - (s - 1)) % 2: continue      # not a plaquette centre (run 1 stopped here)
                        if (s, y) in pidx: e |= 1 << pidx[(s, y)]
                        else: raise SystemExit("enclosed point not a plaquette: %r" % ((s, y),))
                pairs.append((L[a], L[b], e, v))
    return plaq, H, byv, pairs
R = {}
f1 = {}; f2 = {}
for T in (5, 6, 7):
    plaq, H, byv, pairs = setup(T)
    slots = sorted({(s, h['xs'][s], h['w'][s - 1]) for h in H for s in range(1, T + 1)})
    sidx = {k: i for i, k in enumerate(slots)}
    hs = [sum(1 << sidx[(s, h['xs'][s], h['w'][s - 1])] for s in range(1, T + 1)) for h in H]
    singles = {}
    for (i, j, e, v) in pairs:
        if bin(e).count('1') == 1 and e not in singles: singles[e] = (i, j)
    allsingle = len(singles) == len(plaq)
    def kappa_of(g):   # g: bitmask over slots
        tag = [bin(m & g).count('1') & 1 for m in hs]
        k = 0
        for e, (i, j) in singles.items():
            if tag[i] ^ tag[j]: k |= e
        return tag, k
    bad = 0; tested = 0
    for _ in range(200):
        g = rng.getrandbits(len(slots)); tag, k = kappa_of(g)
        for (i, j, e, v) in pairs:
            tested += 1
            if (tag[i] ^ tag[j]) != (bin(e & k).count('1') & 1): bad += 1
    f1[T] = {"programs": 200, "pair tests": tested, "failures": bad, "every plaquette enclosed alone": allsingle, "write slots": len(slots)}
    rows = [kappa_of(1 << q)[1] for q in range(len(slots))]
    rank = 0; basis = []
    for r in rows:
        for b in basis: r = min(r, r ^ b)
        if r: basis.append(r); rank += 1
    f2[T] = {"rank": rank, "plaquettes": len(plaq)}
R['F1'] = {"pass": all(v["failures"] == 0 and v["every plaquette enclosed alone"] for v in f1.values()), "value": f1}
R['F2'] = {"pass": all(v["rank"] == v["plaquettes"] for v in f2.values()), "value": f2}

T = 5; plaq, H, byv, pairs = setup(T); nP = len(plaq); sites = sorted({y for h in H for y in h['n']})
def subspaces(n):
    """All subspaces of F_2^n as sets of elements, via reduced echelon bases."""
    res = []
    def rec(col, basis):
        if col == n: res.append(list(basis)); return
        rec(col + 1, basis)                      # no pivot in this column
        # pivot in this column: vector has bit col set, lower... free bits only in later non-pivot columns
        piv = [b.bit_length() - 1 for b in basis]
        rec2(col, basis)
    def rec2(col, basis): pass
    # simpler: enumerate by closure (n = 6: 2825 subspaces), breadth-first from the zero space
    seen = {frozenset([0])}; frontier = [frozenset([0])]
    while frontier:
        nxt = []
        for S in frontier:
            for v in range(1, 1 << n):
                if v in S: continue
                S2 = frozenset(S | {x ^ v for x in S})
                if S2 not in seen: seen.add(S2); nxt.append(S2)
        frontier = nxt
    return list(seen)
SUB = subspaces(nP)
dk = {}
for (i, j, e, v) in pairs:
    d = tuple(H[i]['n'][y] - H[j]['n'][y] for y in sites); dk[(i, j)] = max(d, tuple(-z for z in d))
Vs = [{y: rng.uniform(0, 2 * math.pi) for y in sites} for _ in range(8)]
phase = [[cmath.exp(-1j * sum(V[y] * c for y, c in h['n'].items())) * h['sg'] for h in H] for V in Vs]
cntV = defaultdict(float); cntP = defaultdict(float)
for h in H: cntV[h['end']] += 1 / 2**T; cntP[h['end'][0]] += 1 / 2**T
def study(L):
    # classes: union-find over merged pairs
    par = list(range(len(H)))
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    kv = defaultdict(int); kp = defaultdict(int)
    for (i, j, e, v) in pairs:
        if e in L:
            par[f(i)] = f(j); s = H[i]['sg'] * H[j]['sg']; kv[(v, dk[(i, j)])] += s; kp[(v[0], dk[(i, j)])] += s
    cls = defaultdict(list)
    for i in range(len(H)): cls[f(i)].append(i)
    devV = devP = 0.0
    for ph in phase:
        wv = defaultdict(float)
        for c in cls.values(): wv[H[c[0]]['end']] += abs(sum(ph[i] for i in c))**2 / 2**T
        wp = defaultdict(float)
        for v, x in wv.items(): wp[v[0]] += x
        devV = max(devV, max(abs(wv[v] - cntV[v]) for v in cntV)); devP = max(devP, max(abs(wp[x] - cntP[x]) for x in cntP))
    return all(x == 0 for x in kv.values()), all(x == 0 for x in kp.values()), devV, devP
st = {"V": {"pass_max": 0.0, "fail_min": 9.0, "npass": 0, "nfail": 0}, "P": {"pass_max": 0.0, "fail_min": 9.0, "npass": 0, "nfail": 0}}
for L in SUB:
    okV, okP, dV, dP = study(L)
    for nm, ok, d in (("V", okV, dV), ("P", okP, dP)):
        if ok: st[nm]["npass"] += 1; st[nm]["pass_max"] = max(st[nm]["pass_max"], d)
        else: st[nm]["nfail"] += 1; st[nm]["fail_min"] = min(st[nm]["fail_min"], d)
R['F3'] = {"pass": len(SUB) == 2825 and st["V"]["pass_max"] < 1e-9 < st["V"]["fail_min"], "value": dict(st["V"], subspaces=len(SUB))}
R['F4'] = {"pass": len(SUB) == 2825 and st["P"]["pass_max"] < 1e-9 < st["P"]["fail_min"], "value": dict(st["P"], subspaces=len(SUB))}
full = frozenset(range(1 << nP)); zeroL = frozenset([0])
# zero potential deviation for the walker's own law
par0 = study(full); par1 = study(zeroL)
own = defaultdict(complex)
for h in H: own[h['end']] += h['sg']
dev0 = max(abs(abs(a)**2 / 2**T - cntV[v]) for v, a in own.items())
R['F5'] = {"pass": dev0 > 1e-3 and par1[0] and par1[2] < 1e-12 and not par0[0], "value": {"walker's own law, deviation at V=0": dev0, "full separation deviation": par1[2]}}
R['summary'] = {"predicates": 5, "passed": sum(1 for k in ('F1', 'F2', 'F3', 'F4', 'F5') if R[k]["pass"]), "failed": [k for k in ('F1', 'F2', 'F3', 'F4', 'F5') if not R[k]["pass"]]}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R['summary'])); print(json.dumps({k: R[k]["value"] for k in ('F1', 'F2', 'F3', 'F4', 'F5')})[:1800])
