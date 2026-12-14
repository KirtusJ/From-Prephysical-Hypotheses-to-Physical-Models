"""Shared definitions for the Z6-01 programs (histories, enclosed sets, keys). Conventions as in paper B5:
h=(a_1..a_t), a_0=+1, x_0=0, x_s=x_{s-1}+a_s; sigma(h)=(-1)^#{s>=1: a_{s-1}=a_s=-1}; visit vector over x_0..x_{t-1};
plaquette (s,y), 1<=s<=t-2, enclosed between two histories with a common end vertex iff y lies strictly between
x_s(h) and x_s(h'). A key is (end site, +-d) for the position law and (end vertex, +-d) for the vertex law, with
d = n_h - n_h'. keys[k][e] = sum of sigma(h)sigma(h') over the unordered pairs with that key and enclosed set e.
Enclosed sets are bit masks over the list `plaq`."""
from itertools import product, combinations
def build(t, mode):
    assert mode in ("vertex", "position")
    H = list(product((1, -1), repeat=t))
    X = {}
    for h in H:
        x = [0]
        for a in h: x.append(x[-1] + a)
        X[h] = x
    def sigma(h):
        a = (1,) + h
        return (-1) ** sum(1 for s in range(1, t + 1) if a[s - 1] == -1 and a[s] == -1)
    SG = {h: sigma(h) for h in H}
    plaq = [(s, y) for s in range(1, t - 1) for y in range(-(s - 1), s, 2)]
    pidx = {p: i for i, p in enumerate(plaq)}
    def region(h, g):
        e = 0; xh = X[h]; xg = X[g]
        for s in range(1, t - 1):
            a, b = xh[s], xg[s]
            if a != b:
                lo, hi = (a, b) if a < b else (b, a)
                for y in range(lo + 1, hi, 2): e |= 1 << pidx[(s, y)]
        return e
    VI = {}
    for h in H:
        n = [0] * (2 * t + 1)
        for s in range(t): n[X[h][s] + t] += 1
        VI[h] = tuple(n)
    byv = {}
    for h in H: byv.setdefault((X[h][t], h[-1]), []).append(h)
    keys = {}; allreg = set(); npairs = 0
    for (x, a), m in byv.items():
        for h, g in combinations(m, 2):
            npairs += 1
            e = region(h, g); allreg.add(e)
            d = tuple(u - v for u, v in zip(VI[h], VI[g])); dn = tuple(-u for u in d)
            k = ((x, a) if mode == "vertex" else x, min(d, dn))
            kd = keys.setdefault(k, {}); kd[e] = kd.get(e, 0) + SG[h] * SG[g]
    names = sorted(keys, key=repr)
    keylist = [{e: c for e, c in keys[k].items() if c != 0} for k in names]
    return {"t": t, "mode": mode, "plaq": plaq, "pidx": pidx, "keys": keylist, "keynames": names, "regions": allreg, "pairs": npairs}
def zplus(t, pidx): return [pidx[(s, 1 + (s % 2))] for s in range(2, t - 1)]
def subsets(idx): return [sum(1 << idx[i] for i in range(len(idx)) if m >> i & 1) for m in range(1, 1 << len(idx))]
