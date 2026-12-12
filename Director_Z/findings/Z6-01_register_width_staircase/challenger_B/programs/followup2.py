"""Follow-up 2: non-trivial instances for (B1) and (B2) at t=5,6 (horizons 6,7), because followup.py F2 showed
that for t<=4 kappa_t only ever passes the position law trivially (nothing merged).
Sampling: L = span of k occurring enclosed sets of horizon t+1 (k uniform in 1..KMAX), fixed seed; so L always
merges something at horizon t+1. Conventions as before (a_0=+1, distinct unordered pairs, merged iff E in L).
PREDICATES fixed before the first run:
 G1 (B1): for each sampled L, [vertex law at t+1 passes, direct] == [all S_same(x,d) and S_cross(x,d) vanish].
 G2 (B2): for each sampled L with all S vanishing, L cap F_2^{P_t} passes the position law at horizon t, direct.
 Reported with denominators: number of samples, number passing the vertex law, number of those where
 L cap F_2^{P_t} merges at least one occurring horizon-t enclosed set (non-trivial instance of (B2)),
 number of distinct passing L.
Usage: python3 followup2.py OUTFILE NSAMP KMAX SEED
"""
import sys, itertools, random, time
t0 = time.time(); OUT = open(sys.argv[1], 'x'); NS, KMAX, SEED = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(SEED)
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.write(s+"\n"); OUT.flush()
say("command: python3", " ".join(sys.argv))
def plaq(T): return [(s, y) for s in range(1, T-1) for y in range(-(s-1), s) if (y-s+1) % 2 == 0]
def path(h):
    xs = [0]
    for a in h: xs.append(xs[-1]+a)
    return xs
def sgn(h):
    N = sum(1 for i in range(len(h)) if (h[i-1] if i else 1) == -1 and h[i] == -1); return -1 if N % 2 else 1
def vis(h):
    n = {}
    for x in path(h)[:-1]: n[x] = n.get(x, 0)+1
    return n
def dcl(n1, n2):
    d = {k: n1.get(k, 0)-n2.get(k, 0) for k in set(n1) | set(n2)}
    p = tuple(sorted((k, v) for k, v in d.items() if v)); m = tuple((k, -v) for k, v in p); return min(p, m)
def emask(xh, xg, PLi, smax):
    m = 0
    for (s, y), i in PLi.items():
        if s <= smax and min(xh[s], xg[s]) < y < max(xh[s], xg[s]): m |= 1 << i
    return m
def keys(T, law, PLi):
    g = {}
    for h in itertools.product((1, -1), repeat=T): g.setdefault((path(h)[-1], h[-1]), []).append(h)
    tab = {}
    for v, hs in g.items():
        for h, k in itertools.combinations(hs, 2):
            E = emask(path(h), path(k), PLi, T); key = (v if law == 'V' else v[0], dcl(vis(h), vis(k)))
            d = tab.setdefault(key, {}); d[E] = d.get(E, 0)+sgn(h)*sgn(k)
    return tab
def echelon(vs):
    B = []
    for v in vs:
        for b in B: v = min(v, v ^ b)
        if v: B.append(v); B.sort(reverse=True)
    return B
def inL(B, v):
    for b in B: v = min(v, v ^ b)
    return v == 0
def passes(tab, B): return all(sum(c for E, c in d.items() if inL(B, E)) == 0 for d in tab.values())
g1 = [0, 0]; g2 = [0, 0]
for t in (4, 5, 6):
    T = t+1; PL = plaq(T); PLi = {p: i for i, p in enumerate(PL)}   # P_t is the index prefix of P_{t+1}
    assert plaq(t) == PL[:len(plaq(t))]
    vk = keys(T, 'V', PLi); pk = keys(t, 'P', {p: i for i, p in enumerate(plaq(t))})
    same, cross = {}, {}; g = {}
    for p in itertools.product((1, -1), repeat=t): g.setdefault(path(p)[-1], []).append(p)
    for x, ps in g.items():
        for p, q in itertools.combinations(ps, 2):
            E = emask(path(p), path(q), PLi, t-2); key = (x, dcl(vis(p), vis(q)))
            if p[-1] == q[-1]: d = same.setdefault(key, {})
            else: d = cross.setdefault(key, {}); E |= 1 << PLi[(t-1, x)]
            d[E] = d.get(E, 0)+sgn(p)*sgn(q)
    occV = sorted(set(E for d in vk.values() for E in d)); occP = sorted(set(E for d in pk.values() for E in d))
    npass = nnt = 0; distinct = set(); distinct_nt = set()
    for i in range(NS):
        B = echelon(rng.sample(occV, rng.randint(1, KMAX)))
        dv = passes(vk, B); sc = passes(same, B) and passes(cross, B)
        g1[0] += 1; g1[1] += (dv != sc)
        if sc:
            pp = passes(pk, B); g2[0] += 1; g2[1] += (not pp)
        if dv:
            npass += 1; distinct.add(tuple(B))
            if any(inL(B, E) for E in occP): nnt += 1; distinct_nt.add(tuple(B))
    say(f"t={t} horizon {T}: |P|={len(PL)}, occurring enclosed sets: {len(occV)} at t+1, {len(occP)} at t; samples {NS} (k in 1..{KMAX}); "
        f"vertex law passes on {npass} ({len(distinct)} distinct L); of these kappa_t merges an occurring horizon-t set on {nnt} ({len(distinct_nt)} distinct); elapsed {time.time()-t0:.0f}s")
say(f"G1 (B1): checked {g1[0]}, failed {g1[1]}"); say(f"G2 (B2): checked {g2[0]}, failed {g2[1]}")
sys.exit(1 if g1[1] or g2[1] else 0)
