"""z601b.py -- shared definitions (written from STATEMENT.md only).

Conventions (all from the Setting):
  history h=(a_1..a_t), a_s=+-1, a_0=+1, x_0=0, x_s=x_{s-1}+a_s.
  sigma(h)=(-1)^N, N=#{s in 1..t : a_{s-1}=a_s=-1}.
  n_h = visit counts of sites at times 0..t-1.  end vertex (x_t,a_t).
  plaquettes (s,y), 1<=s<=t-2, |y|<=s-1, y = s-1 mod 2.
  E(h,h') (common end VERTEX) = {(s,y): y strictly between x_s and x'_s}.
Vectors of F_2^P are Python ints (bit i = plaquette index i, ordered by (s,y)).
CONVENTION CHOSEN WHERE THE TEXT IS SILENT: for the position law the pairs are
still pairs with a common end VERTEX (only those have an enclosed set); the key
is (x_t, {d,-d}) instead of ((x_t,a_t), {d,-d}).
"""
import itertools
from collections import defaultdict

def plaquettes(t):
    return [(s, y) for s in range(1, t-1) for y in range(-(s-1), s, 2)]

def histories(t):
    out = []
    for a in itertools.product((1, -1), repeat=t):
        xs = [0]; N = 0; prev = 1
        for s in range(t):
            if prev == -1 and a[s] == -1: N += 1
            prev = a[s]; xs.append(xs[-1] + a[s])
        n = defaultdict(int)
        for s in range(t): n[xs[s]] += 1
        out.append((a, tuple(xs), (-1)**N, n))
    return out

def enclosed(t, idx, xs, xs2):
    m = 0
    for s in range(1, t-1):
        lo, hi = min(xs[s], xs2[s]), max(xs[s], xs2[s])
        for y in range(lo+1, hi, 2):
            m |= 1 << idx[(s, y)]
    return m

def setting(t):
    """returns P, idx, pairs: list of (E, vertex, dkey, sigma*sigma')"""
    P = plaquettes(t); idx = {p: i for i, p in enumerate(P)}
    H = histories(t)
    byv = defaultdict(list)
    for h in H: byv[(h[1][t], h[0][t-1])].append(h)
    pairs = []
    for v, hs in byv.items():
        for h, h2 in itertools.combinations(hs, 2):
            E = enclosed(t, idx, h[1], h2[1])
            sites = sorted(set(h[3]) | set(h2[3]))
            d = tuple((x, h[3].get(x, 0) - h2[3].get(x, 0)) for x in sites)
            d = tuple((x, c) for x, c in d if c != 0)
            dm = tuple((x, -c) for x, c in d)
            pairs.append((E, v, min(d, dm), h[2]*h2[2]))
    return P, idx, pairs

def keycoefs(pairs, law):
    """key -> {E: integer coefficient}; law in ('vertex','position')"""
    K = defaultdict(lambda: defaultdict(int))
    for E, v, d, ss in pairs:
        k = (v if law == 'vertex' else v[0], d)
        K[k][E] += ss
    return K

def passing(K, Mset):
    for k, co in K.items():
        if sum(c for E, c in co.items() if E in Mset) != 0: return False
    return True

def rref(vecs):
    """reduced echelon basis: dict pivotbit -> vector"""
    B = {}
    for v in vecs:
        for p, b in B.items():
            if v >> p & 1: v ^= b
        if v:
            p = v.bit_length() - 1
            for q in list(B):
                if B[q] >> p & 1: B[q] ^= v
            B[p] = v
    return B

def reduce_(B, v):
    for p, b in B.items():
        if v >> p & 1: v ^= b
    return v

def span(vecs):
    S = {0}
    for b in rref(vecs).values():
        S |= {s ^ b for s in S}
    return S

def maxsub(S, target=None, node_limit=None):
    """Largest dim of a subspace A with A\\{0} contained in the set S (0 not in S).
    Exhaustive DFS over canonical increasing bases (b_i = min of A \\ span(b_<i)).
    target: stop as soon as dim >= target is found.
    returns (dim, basis, exhaustive_flag, nodes)."""
    best = [0, []]; nodes = [0]; done = [True]
    class Stop(Exception): pass
    def rec(C, basis):
        k = len(basis)
        if k > best[0]:
            best[0], best[1] = k, list(basis)
            if target is not None and k >= target: raise Stop
        for v in sorted(C):
            # A\span are all >= v and lie in C
            cnt_needed = (1 << (best[0]+1)) - (1 << k)
            Cv = [w for w in C if w >= v]
            if len(Cv) < cnt_needed: break
            nodes[0] += 1
            if node_limit and nodes[0] > node_limit:
                done[0] = False; raise Stop
            Cs = set(Cv)
            Cn = {w for w in Cv if w > v and (w ^ v) > v and (w ^ v) in Cs}
            if len(Cn) + (1 << (k+1)) >= (1 << (best[0]+1)):
                basis.append(v); rec(Cn, basis); basis.pop()
    try: rec(set(S), [])
    except Stop: pass
    return best[0], best[1], done[0], nodes[0]

def maxclique0(S, target, node_limit=None):
    """Is there T subset of S, |T|>=target, with u^u' in S for all distinct u,u' in T?
    (then T+{0} is a clique of size target+1 in Cay(Q,S)). returns (found list or None, exhaustive)."""
    S = set(S); nodes = [0]
    class Stop(Exception): pass
    res = [None]; done = [True]
    def rec(C, T):
        if len(T) >= target: res[0] = list(T); raise Stop
        C = sorted(C)
        for i, v in enumerate(C):
            if len(T) + len(C) - i < target: return
            nodes[0] += 1
            if node_limit and nodes[0] > node_limit: done[0] = False; raise Stop
            T.append(v); rec([w for w in C[i+1:] if (w ^ v) in S], T); T.pop()
    try: rec(S, [])
    except Stop: pass
    return res[0], done[0]

def shattered_sets(nP, Eset):
    """all X (as bitmask) every nonempty subset of which is in Eset; by definition, DFS."""
    out = []
    def rec(X, subs, start):
        out.append(X)
        for i in range(start, nP):
            b = 1 << i
            new = [s | b for s in subs]
            if all(s in Eset for s in new):
                rec(X | b, subs + new, i + 1)
    rec(0, [0], 0)
    return out

def SB(shat, Mset):
    best = 0
    Ml = list(Mset)
    for X in shat:
        c = 1 + sum(1 for m in Ml if m & ~X == 0)
        dim = c.bit_length() - 1
        assert 1 << dim == c
        best = max(best, bin(X).count('1') - dim)
    return best

def quotient(Mset, Uset):
    """returns (B, Ubar set of canonical reps, free bit positions); closed iff 0 not in Ubar"""
    B = rref(Mset)
    return B, {reduce_(B, u) for u in Uset}

def compress(vecs, pivots, nP):
    free = [i for i in range(nP) if i not in pivots]
    def c(v): return sum(((v >> f) & 1) << j for j, f in enumerate(free))
    return {c(v) for v in vecs}, len(free), free
