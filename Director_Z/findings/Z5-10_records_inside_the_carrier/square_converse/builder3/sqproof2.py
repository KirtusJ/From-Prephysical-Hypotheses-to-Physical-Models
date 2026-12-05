#!/usr/bin/env python3
"""sqproof2.py RESULT.json -- second program after run 1 of sqproof.py (P1 and K1 failed as worded; kept). No randomness
(seed 20261113 set, unused). Exact integer arithmetic. Same setting and notation as sqproof.py.

PREDICATES (fixed before the first run):
P1b (isolation, the form the proof uses) t = 3..11, J = 1..t-2, I = t-J, x = t-2J: among the histories ending at
    (x,+) exactly one visits site I-1 at a time in 0..t-1; it visits it once; it is R^{I-1} L^J R.
K2 (can "every V" be weakened to V = 0?) t = 3..6, every nonzero one-bit flux kappa on the plaquettes (classes at
    each end vertex: h ~ h' iff the kappa-sum over the enclosed plaquettes is 0; Theorem 10(a),(b)): count the kappa
    for which the register position weights equal the square at V = 0 (D_x(1,...,1) = 0 for all x).  Hypothesis
    reported: number of nonzero kappa (all give a non-constant tag by Theorem 10(a), checked here: some pair at
    some end vertex encloses odd flux).  No prediction; a count > 0 is an example that V = 0 does not suffice.
K3 (can "every V" be weakened to one-site potentials V = theta*delta_u?) same kappa, t = 3..6: count the kappa for
    which, for every site u and every x, D_x with z_v = 1 for v != u is the zero polynomial in z_u.  No prediction;
    count 0 would mean one-site potentials suffice on that range (COMPUTED only).
"""
import sys, json, itertools, random
random.seed(20261113)
out = open(sys.argv[1], 'x'); R = {"argv": sys.argv}
def hist(t): return list(itertools.product((1, -1), repeat=t))
def walk(h):
    xs = [0]
    for a in h: xs.append(xs[-1] + a)
    return xs
def sig(h):
    p = 1; sg = 1
    for a in h:
        if a == -1 and p == -1: sg = -sg
        p = a
    return sg
def visits(h, t):
    xs = walk(h); v = [0] * (2 * t + 1)
    for s in range(t): v[xs[s] + t] += 1
    return tuple(v)
def word(*parts):
    w = []
    for c, k in parts: w += [1 if c == 'R' else -1] * k
    return tuple(w)
def enclosed(h, k, t):
    xs, ys = walk(h), walk(k); S = []
    for s in range(1, t - 1):
        lo, hi = sorted((xs[s], ys[s]))
        for y in range(lo + 1, hi):
            if (y - s + 1) % 2 == 0: S.append((s, y))
    return S
def plaqs(t): return [(s, y) for s in range(1, t - 1) for y in range(-(s - 1), s, 2)]

p1 = {}
for t in range(3, 12):
    H = hist(t)
    for J in range(1, t - 1):
        I = t - J; x = I - J
        Hp = [h for h in H if walk(h)[-1] == x and h[-1] == 1]
        vis = [h for h in Hp if visits(h, t)[I - 1 + t] > 0]
        p1[f"{t},{J}"] = len(vis) == 1 and visits(vis[0], t)[I - 1 + t] == 1 and vis[0] == word(('R', I - 1), ('L', J), ('R', 1))
R["P1b"] = {"all": all(p1.values()), "cases": len(p1), "failed": [k for k, v in p1.items() if not v]}
print("P1b", R["P1b"], flush=True)

k2 = {}; k3 = {}
for t in range(3, 7):
    H = hist(t); P = plaqs(t); ends = {}
    for h in H: ends.setdefault((walk(h)[-1], h[-1]), []).append(h)
    pairs = []  # (site, plaquette-mask, sign, visit difference)
    idx = {p: i for i, p in enumerate(P)}
    for (x, a), L in ends.items():
        for h, k in itertools.product(L, L):
            if h == k: continue
            m = 0
            for p in enclosed(h, k, t): m ^= 1 << idx[p]
            d = tuple(u - v for u, v in zip(visits(h, t), visits(k, t)))
            pairs.append((x, m, sig(h) * sig(k), d))
    nz = 0; sqV0 = []; onesite = []; hyp = 0
    for kap in range(1, 1 << len(P)):
        nz += 1
        split = [(x, s, d) for x, m, s, d in pairs if bin(m & kap).count('1') & 1]
        if split: hyp += 1
        tot = {}
        for x, s, d in split: tot[x] = tot.get(x, 0) + s
        if all(v == 0 for v in tot.values()): sqV0.append(kap)
        ok_all_one_site = True
        for u in range(2 * t + 1):
            poly = {}
            for x, s, d in split: poly[(x, d[u])] = poly.get((x, d[u]), 0) + s
            if any(poly.values()): ok_all_one_site = False; break
        if ok_all_one_site: onesite.append(kap)
    def show(kap): return [P[i] for i in range(len(P)) if kap >> i & 1]
    k2[t] = {"nonzero_kappa": nz, "nonconstant_tag": hyp, "square_at_V0": len(sqV0), "examples": [show(k) for k in sqV0[:4]]}
    k3[t] = {"nonzero_kappa": nz, "square_for_all_one_site_V": len(onesite), "examples": [show(k) for k in onesite[:4]]}
    print("K2", t, k2[t], "\nK3", t, k3[t], flush=True)
R["K2"] = k2; R["K3"] = k3
json.dump(R, out, indent=1, default=str); out.close()
