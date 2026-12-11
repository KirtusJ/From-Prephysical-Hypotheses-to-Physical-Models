"""progB: Theorem "Registers are fluxes" as used in the proof of prop:five (line 214).  Usage: progB_flux.py OUT SEED

Conventions: plaquette (s,y), 1<=s<=t-2, |y|<=s-1, y = s-1 mod 2;
kappa(s,y)=g_s(y+1,+)+g_{s+1}(y,-)+g_s(y-1,-)+g_{s+1}(y,+) mod 2;
plaquette (s,y) is enclosed by a pair (h,h') iff y lies strictly between x_s(h) and x_s(h').
A one-bit register is a function g on the vertices (s,x,a), s=0..t (s=0: only (0,+1)), reachable from (0,+1).

PREDICATES (fixed before the first run):
B0  number of plaquettes == (t-1)(t-2)/2 for t=1..7.
B1  (Thm flux (a), exhaustive by linearity) for t=1..7, for every unit one-bit register (g = indicator of one vertex)
    and every unordered pair of distinct histories with the same end vertex:
    tau(h)+tau(h') == sum of kappa over the enclosed plaquettes.
B2  (revised 214, sentence 2) random b-bit runs, b=1..4, t=3..6, NR each: for every pair with the same end vertex,
    [same tag] <=> [for each bit j the sum of kappa_j over the enclosed plaquettes is 0].
B3  (revised 214, sentence 1) for random runs R (b bits) and R' (b' bits, b' possibly != b) whose bit fluxes span the
    same subgroup (R' = A.R + flux-free runs, A random with equal span, flux-free = random elements of the null space
    of g -> kappa computed by linear algebra), the partitions of the histories at each end vertex are equal.
    Hypothesis tested per instance: span(kappa') == span(kappa); number qualifying reported.
B4  for t=3..6 every element of a basis of the null space of g -> kappa has tag constant on the histories to each
    end vertex (so flux-free runs only add end-vertex functions).
B5  (original 214, literal: "a run is determined, up to functions of the end vertex, by a subgroup of fluxes")
    for the same instances as B3 restricted to b'==b: tau'(h)+tau(h) is a function of the end vertex.
    [predicted FAIL]
B5t (correct form of B5) for runs with the same flux TUPLE (R' = R + flux-free), tau'+tau is a function of the end vertex.
B6  (prop:five, t<=4) t=1..4: enumerate all subgroups of F_2^{#plaquettes}; none that merges a pair of distinct
    histories with the same end vertex satisfies C_x(d)=0 for all x,d (position form of the Criterion).
B7  (prop:five numbers, t=5; statement not changed by the revision, checked because the revised sentence is what
    the count rests on) subgroups of F_2^6: 2825; merging at least one pair: 2481; of those satisfying the position
    criterion: 52; non-merging: 344; distinct partitions induced: 679; passing partitions: exactly 2 (full separation,
    and the thm:w5 partition); all 52 passing merging subgroups induce the thm:w5 partition.
"""
import random
import sys
from itertools import combinations

from common import canon, end_vertex, histories, open_new, sigma, visit, vsub, xs

out = open_new(sys.argv[1])
seed = int(sys.argv[2])
rng = random.Random(seed)
results = []


def say(*a):
    line = " ".join(str(x) for x in a)
    print(line)
    out.write(line + "\n")
    out.flush()


def verdict(name, ok, detail=""):
    results.append((name, ok))
    say("%s: %s %s" % (name, "PASS" if ok else "FAIL", detail))


say("command:", " ".join(sys.argv), "seed", seed)


def plaquettes(t):
    return [(s, y) for s in range(1, t - 1) for y in range(-(s - 1), s, 2)]


def vertices(t):
    vs = [(0, 0, 1)]
    for s in range(1, t + 1):
        for xp in range(-(s - 1), s, 2):
            for a in (1, -1):
                vs.append((s, xp + a, a))
    return vs


def hist_vertices(h):
    x = xs(h)
    aa = (1,) + tuple(h)
    return [(s, x[s], aa[s]) for s in range(len(h) + 1)]


def kappa_of(g, t):
    """g: set of vertices where the one-bit register writes 1. returns bitmask over plaquettes."""
    m = 0
    for i, (s, y) in enumerate(plaquettes(t)):
        k = ((s, y + 1, 1) in g) ^ ((s + 1, y, -1) in g) ^ ((s, y - 1, -1) in g) ^ ((s + 1, y, 1) in g)
        if k:
            m |= 1 << i
    return m


def enclosed(h, g, t):
    xh, xg = xs(h), xs(g)
    m = 0
    for i, (s, y) in enumerate(plaquettes(t)):
        lo, hi = min(xh[s], xg[s]), max(xh[s], xg[s])
        if lo < y < hi:
            m |= 1 << i
    return m


def par(x):
    return bin(x).count("1") & 1


def tag1(h, g):
    return sum(1 for v in hist_vertices(h) if v in g) & 1


# B0
verdict("B0", all(len(plaquettes(t)) == (t - 1) * (t - 2) // 2 for t in range(1, 8)),
        str({t: len(plaquettes(t)) for t in range(1, 8)}))

# B1
tot = 0
bad = 0
info = {}
for t in range(1, 8):
    H = histories(t)
    prs = [(h, g) for h, g in combinations(H, 2) if end_vertex(h) == end_vertex(g)]
    enc = {(h, g): enclosed(h, g, t) for h, g in prs}
    hv = {h: set(hist_vertices(h)) for h in H}
    V = vertices(t)
    info[t] = (len(V), len(prs))
    for v in V:
        g = {v}
        k = kappa_of(g, t)
        for h, gg in prs:
            lhs = (v in hv[h]) ^ (v in hv[gg])
            rhs = par(k & enc[(h, gg)])
            tot += 1
            if lhs != rhs:
                bad += 1
verdict("B1", bad == 0, "violations %d of %d (unit register, pair) instances; (vertices, same-end-vertex pairs) by t: %s" % (bad, tot, info))


def random_run(t, b):
    V = vertices(t)
    return [set(v for v in V if rng.randint(0, 1)) for _ in range(b)]


def partition(t, run):
    H = histories(t)
    cl = {}
    for h in H:
        cl.setdefault((end_vertex(h), tuple(tag1(h, g) for g in run)), []).append(h)
    return frozenset(frozenset(v) for v in cl.values())


def span(vecs):
    S = {0}
    for v in vecs:
        S |= {s ^ v for s in S}
    return frozenset(S)


def nullspace_basis(t):
    """Basis of {g : kappa(g)=0} over F_2, as sets of vertices. Gaussian elimination on the map g -> kappa."""
    V = vertices(t)
    # each vertex -> kappa bitmask; find combinations with zero kappa
    rows = []  # (kappa mask, vertex-combination mask)
    basis = []
    piv = {}
    for i, v in enumerate(V):
        k = kappa_of({v}, t)
        c = 1 << i
        while k:
            hb = k.bit_length() - 1
            if hb in piv:
                pk, pc = piv[hb]
                k ^= pk
                c ^= pc
            else:
                piv[hb] = (k, c)
                break
        if k == 0:
            basis.append(set(V[j] for j in range(len(V)) if (c >> j) & 1))
    return basis


def xor_sets(sets):
    r = set()
    for s in sets:
        r ^= s
    return r


# B4
ok = True
det = {}
for t in range(3, 7):
    NB = nullspace_basis(t)
    H = histories(t)
    nvert = len(vertices(t))
    det[t] = (len(NB), nvert, len(plaquettes(t)))
    ok = ok and len(NB) == nvert - len(plaquettes(t))
    for g in NB:
        ok = ok and kappa_of(g, t) == 0
        byend = {}
        for h in H:
            byend.setdefault(end_vertex(h), set()).add(tag1(h, g))
        ok = ok and all(len(s) == 1 for s in byend.values())
verdict("B4", ok, "(null space dim, #vertices, #plaquettes) by t: %s" % det)

# B2, B3, B5, B5t
NR = 40
b2_tot = b2_bad = 0
b3_tot = b3_qual = b3_bad = 0
b5_tot = b5_bad = 0
b5t_tot = b5t_bad = 0
for t in range(3, 7):
    H = histories(t)
    prs = [(h, g) for h, g in combinations(H, 2) if end_vertex(h) == end_vertex(g)]
    enc = {(h, g): enclosed(h, g, t) for h, g in prs}
    NB = nullspace_basis(t)
    for b in range(1, 5):
        for _ in range(NR):
            R = random_run(t, b)
            ks = [kappa_of(g, t) for g in R]
            tg = {h: tuple(tag1(h, g) for g in R) for h in H}
            for h, g in prs:
                lhs = tg[h] == tg[g]
                rhs = all(par(k & enc[(h, g)]) == 0 for k in ks)
                b2_tot += 1
                b2_bad += lhs != rhs
            # R' with b' bits
            bp = rng.randint(1, 5)
            A = [[rng.randint(0, 1) for _ in range(b)] for _ in range(bp)]
            Rp = []
            for row in A:
                g = xor_sets([R[j] for j in range(b) if row[j]])
                g = g ^ xor_sets([n for n in NB if rng.randint(0, 1)])
                Rp.append(g)
            ksp = [kappa_of(g, t) for g in Rp]
            b3_tot += 1
            if span(ksp) == span(ks):
                b3_qual += 1
                same = partition(t, R) == partition(t, Rp)
                b3_bad += not same
                if bp == b:
                    b5_tot += 1
                    tgp = {h: tuple(tag1(h, g) for g in Rp) for h in H}
                    byend = {}
                    for h in H:
                        byend.setdefault(end_vertex(h), set()).add(tuple(p ^ q for p, q in zip(tg[h], tgp[h])))
                    b5_bad += not all(len(s) == 1 for s in byend.values())
            # same flux tuple
            Rt = [g ^ xor_sets([n for n in NB if rng.randint(0, 1)]) for g in R]
            assert [kappa_of(g, t) for g in Rt] == ks
            tgt = {h: tuple(tag1(h, g) for g in Rt) for h in H}
            byend = {}
            for h in H:
                byend.setdefault(end_vertex(h), set()).add(tuple(p ^ q for p, q in zip(tg[h], tgt[h])))
            b5t_tot += 1
            b5t_bad += not all(len(s) == 1 for s in byend.values())
verdict("B2", b2_bad == 0, "violations %d of %d (run, pair) instances" % (b2_bad, b2_tot))
verdict("B3", b3_bad == 0 and b3_qual > 0, "partition mismatches %d of %d qualifying instances (%d generated)" % (b3_bad, b3_qual, b3_tot))
verdict("B5", b5_bad == 0 and b5_tot > 0, "runs with equal flux subgroup and equal width whose tags differ by more than an end-vertex function: %d of %d" % (b5_bad, b5_tot))
verdict("B5t", b5t_bad == 0, "violations %d of %d" % (b5t_bad, b5t_tot))


# B6, B7
def all_subgroups(n):
    start = frozenset([0])
    seen = {start}
    frontier = [start]
    while frontier:
        nxt = []
        for G in frontier:
            for v in range(1, 1 << n):
                if v not in G:
                    G2 = frozenset(G | {g ^ v for g in G})
                    if G2 not in seen:
                        seen.add(G2)
                        nxt.append(G2)
        frontier = nxt
    return seen


def analyse(t):
    H = histories(t)
    P = plaquettes(t)
    prs = [(h, g) for h, g in combinations(H, 2) if end_vertex(h) == end_vertex(g)]
    enc = {(h, g): enclosed(h, g, t) for h, g in prs}
    dd = {(h, g): canon(vsub(visit(h, t), visit(g, t))) for h, g in prs}
    ss = {(h, g): sigma(h) * sigma(g) for h, g in prs}
    subs = all_subgroups(len(P))
    stats = dict(subgroups=len(subs), merging=0, merging_pass=0, nonmerging=0)
    parts = {}
    for G in subs:
        merged = frozenset(p for p in prs if all(par(k & enc[p]) == 0 for k in G))
        C = {}
        for p in merged:
            key = (sum(p[0]), dd[p])
            C[key] = C.get(key, 0) + ss[p]
        passes = all(v == 0 for v in C.values())
        if merged:
            stats["merging"] += 1
            stats["merging_pass"] += passes
        else:
            stats["nonmerging"] += 1
        parts.setdefault(merged, passes)
    stats["partitions"] = len(parts)
    stats["passing_partitions"] = sum(1 for v in parts.values() if v)
    stats["passing_partition_sizes(merged pairs)"] = sorted(len(k) for k, v in parts.items() if v)
    return stats, parts


ok = True
det = {}
for t in range(1, 5):
    st, _ = analyse(t)
    det[t] = st
    ok = ok and st["merging_pass"] == 0
verdict("B6", ok, str(det))

st, parts = analyse(5)
# thm:w5 partition as a set of merged pairs
H = histories(5)
w5pairs = frozenset((h, g) for h, g in combinations(H, 2)
                    if end_vertex(h) == end_vertex(g) and h[:2] == g[:2] and h[0] + h[1] == 0
                    and {(h[2], h[3]), (g[2], g[3])} == {(1, -1), (-1, 1)})
passing = [k for k, v in parts.items() if v]
ok = (st["subgroups"] == 2825 and st["merging"] == 2481 and st["merging_pass"] == 52 and st["nonmerging"] == 344
      and st["partitions"] == 679 and st["passing_partitions"] == 2
      and set(passing) == {frozenset(), w5pairs})
verdict("B7", ok, str(st) + " ; passing partitions are {full separation, thm:w5 pairs}: %s" % (set(passing) == {frozenset(), w5pairs}))

say("SUMMARY:", ", ".join("%s=%s" % (n, "PASS" if o else "FAIL") for n, o in results))
out.close()
