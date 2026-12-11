"""Follow-up 3: reading probes (reported; none is a predicate of the theorem as intended).
 H1 per-rail reading of S_same: if "S_same(x,d)" were read per rail (S_same^+(x,d), S_same^-(x,d) separately),
    count subspaces L of F_2^{P_{t+1}} (t=2..4, exhaustive) with the vertex law passing at t+1 but some per-rail
    S_same nonzero (would break "only if" under that reading).
 H2 for horizons T=3,4,5: is the set of subspaces passing the position law equal to the set passing the vertex law?
 H3 inclusive reading (pairs h=h' allowed): number of subspaces passing the vertex law at horizons 2..5
    (expected 0: the end vertex (T,+1) has one history and its d=0 key would be 1).
Usage: python3 followup3.py OUTFILE
"""
import sys, itertools
OUT = open(sys.argv[1], 'x')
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
def emask(xh, xg, PL):
    return sum(1 << i for i, (s, y) in enumerate(PL) if s < len(xh) and min(xh[s], xg[s]) < y < max(xh[s], xg[s]))
def keys(T, law, PL, inclusive=False):
    g = {}
    for h in itertools.product((1, -1), repeat=T): g.setdefault((path(h)[-1], h[-1]), []).append(h)
    tab = {}
    for v, hs in g.items():
        prs = itertools.combinations_with_replacement(hs, 2) if inclusive else itertools.combinations(hs, 2)
        for h, k in prs:
            E = emask(path(h), path(k), PL); key = (v if law == 'V' else v[0], dcl(vis(h), vis(k)))
            d = tab.setdefault(key, {}); d[E] = d.get(E, 0)+sgn(h)*sgn(k)
    return tab
def all_subspaces(n):
    seen = {1}; fr = [1]
    while fr:
        nx = []
        for L in fr:
            for v in range(1, 1 << n):
                if (L >> v) & 1: continue
                M = L
                for u in range(1 << n):
                    if (L >> u) & 1: M |= 1 << (u ^ v)
                if M not in seen: seen.add(M); nx.append(M)
        fr = nx
    return sorted(seen)
def passes(tab, L): return all(sum(c for E, c in d.items() if (L >> E) & 1) == 0 for d in tab.values())
SUB = {n: all_subspaces(n) for n in (0, 1, 3, 6)}
for t in (2, 3, 4):
    T = t+1; PL = plaq(T); n = len(PL); vk = keys(T, 'V', PL)
    # per-rail S_same at horizon t == vertex keys at horizon t (pairs with a common end vertex (x,a_t))
    vkt = keys(t, 'V', PL)   # masks in the index of P_{t+1}; rows >= t-1 never occur for horizon-t pairs
    npass = sum(1 for L in SUB[n] if passes(vk, L)); bad = sum(1 for L in SUB[n] if passes(vk, L) and not passes(vkt, L))
    say(f"H1 t={t}: subspaces {len(SUB[n])}, vertex law at t+1 passes on {npass}; of these some per-rail S_same nonzero on {bad}")
for T in (3, 4, 5):
    PL = plaq(T); n = len(PL); vk = keys(T, 'V', PL); pk = keys(T, 'P', PL)
    sv = set(L for L in SUB[n] if passes(vk, L)); sp = set(L for L in SUB[n] if passes(pk, L))
    say(f"H2 horizon {T}: vertex-passing {len(sv)}, position-passing {len(sp)}, sets equal: {sv == sp}, vertex subset of position: {sv <= sp}")
for T in (2, 3, 4, 5):
    PL = plaq(T); n = len(PL); vk = keys(T, 'V', PL, inclusive=True)
    say(f"H3 horizon {T}: inclusive reading (h=h' counted): vertex-passing subspaces {sum(1 for L in SUB[n] if passes(vk, L))} of {len(SUB[n])}")
