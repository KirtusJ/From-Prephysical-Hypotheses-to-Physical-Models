"""Final challenge checks. Predicates P0-P5 are in NOTES.md (written before the first run).
Usage: python3 check.py OUT.json   (refuses to overwrite OUT.json)"""
import sys, os, json, itertools, math, cmath, random
from fractions import Fraction
from collections import defaultdict

out = sys.argv[1]
if os.path.exists(out):
    sys.exit("refusing to overwrite " + out)
R = {}
TOL = 1e-12

# ---------- P0
def B(t, x):
    if (x + t) % 2 or abs(x) > t: return Fraction(0)
    return Fraction(math.comb(t, (x + t) // 2), 2 ** t)
R["P0_B5(1)"] = str(B(5, 1)); R["P0_pass"] = B(5, 1) == Fraction(5, 16)

# ---------- history machinery
def hists(t):
    return list(itertools.product((1, -1), repeat=t))
def path(h):
    xs, as_ = [0], [1]
    for a in h: xs.append(xs[-1] + a); as_.append(a)
    return xs, as_
def sigma(h):
    a = (1,) + tuple(h)
    return (-1) ** sum(1 for s in range(1, len(a)) if a[s - 1] == -1 and a[s] == -1)
def visits(h):
    xs, _ = path(h); d = defaultdict(int)
    for s in range(len(h)): d[xs[s]] += 1
    return d

# ---------- state-vector simulation with register (independent of tag formula)
def simulate(t, V, writes, split=None):
    """writes: dict s -> list of (bit, f) applied after tick s (s=0..t). f(x,a,hist_state)->0/1 only of vertex.
    split: None or p (first tick replaced by split)."""
    st = {(0, 1, 0): 1 + 0j}
    def apply_writes(st, s):
        for (j, f) in writes.get(s, []):
            st2 = defaultdict(complex)
            for (x, a, c), amp in st.items():
                st2[(x, a, c ^ (f(x, a) << j))] += amp
            st = dict(st2)
        return st
    st = apply_writes(st, 0)
    r = 1 / math.sqrt(2)
    for s in range(1, t + 1):
        st2 = defaultdict(complex)
        for (x, a, c), amp in st.items():
            if s == 1 and split is not None:
                st2[(1, 1, c)] += amp * math.sqrt(split)
                st2[(-1, -1, c)] += amp * math.sqrt(1 - split)
                continue
            amp = amp * cmath.exp(-1j * V(x))
            if a == 1: comps = [(1, r), (-1, r)]
            else: comps = [(1, r), (-1, -r)]
            for a2, m in comps:
                st2[(x + a2, a2, c)] += amp * m
        st = apply_writes(dict(st2), s)
    return {k: abs(v) ** 2 for k, v in st.items()}

def classical(t, writes, p):
    P = defaultdict(float)
    for h in hists(t):
        w = (p if h[0] == 1 else 1 - p) / 2 ** (t - 1)
        xs, as_ = path(h); c = 0
        for s in range(t + 1):
            for (j, f) in writes.get(s, []):
                c ^= f(xs[s], as_[s]) << j
        P[(xs[t], h[-1], c)] += w
    return P

def tagof(t, writes, h):
    xs, as_ = path(h); c = 0
    for s in range(t + 1):
        for (j, f) in writes.get(s, []):
            c ^= f(xs[s], as_[s]) << j
    return c

L = lambda x, a: int(a == -1)
W5 = {1: [(0, L)], 2: [(1, L)], 3: [(2, lambda x, a: int(a == -1 and x != -1))]}
TWO = {2: [(0, lambda x, a: int(x == 0)), (1, lambda x, a: int(x == 0 and a == 1))],
       3: [(1, lambda x, a: int(a == -1 and x != -1))]}
def tminus3(t):
    w = {k: list(v) for k, v in TWO.items()}
    for s in range(5, t):
        w.setdefault(s, []).append((2 + s - 5, L))
    return w

def classes(t, writes):
    return {(path(h)[0][t], h[-1], tagof(t, writes, h)) for h in hists(t)}
def partition(t, writes):
    d = defaultdict(set)
    for h in hists(t): d[(path(h)[0][t], h[-1], tagof(t, writes, h))].add(h)
    return frozenset(frozenset(v) for v in d.values())

R["P1_classes_W5"] = len(classes(5, W5)); R["P1_classes_TWO"] = len(classes(5, TWO))
R["P1_same_partition"] = partition(5, W5) == partition(5, TWO)
R["P1_pass"] = R["P1_classes_W5"] == 28 and R["P1_classes_TWO"] == 28 and R["P1_same_partition"]

def vertex_law(P):
    q = defaultdict(float)
    for (x, a, c), v in P.items(): q[(x, a)] += v
    return q
def binom_vertex(t):
    q = defaultdict(float)
    for h in hists(t): q[(path(h)[0][t], h[-1])] += 2 ** -t
    return q
def maxdiff(q1, q2):
    return max(abs(q1.get(k, 0) - q2.get(k, 0)) for k in set(q1) | set(q2))

rng = random.Random(1)
def randV():
    vals = {y: rng.uniform(0, 2 * math.pi) for y in range(-10, 11)}
    return lambda y: vals[y]
for name, t, w in [("TWO_t5", 5, TWO), ("tm3_t6", 6, tminus3(6)), ("tm3_t7", 7, tminus3(7)), ("W5_t5", 5, W5)]:
    worst = max(maxdiff(vertex_law(simulate(t, randV(), w)), binom_vertex(t)) for _ in range(200))
    nb = 1 + max(j for v in w.values() for (j, f) in v)
    R[f"P2P3_{name}_bits"] = nb
    R[f"P2P3_{name}_maxdev_vertex"] = worst
    R[f"P2P3_{name}_merges"] = len(classes(t, w)) < 2 ** t
    R[f"P2P3_{name}_pass"] = worst < TOL and R[f"P2P3_{name}_merges"]
# control: no register at t=5 should NOT be binomial at random V
R["P2_control_noreg_dev"] = max(maxdiff(vertex_law(simulate(5, randV(), {})), binom_vertex(5)) for _ in range(5))

# ---------- P4
rng2 = random.Random(2)
for name, t, w in [("W5", 5, W5), ("TWO", 5, TWO), ("tm3_t6", 6, tminus3(6)), ("tm3_t7", 7, tminus3(7))]:
    worst = 0; worst_pos = 0
    for _ in range(100):
        vals = {y: rng2.uniform(0, 2 * math.pi) for y in range(-10, 11)}
        V = lambda y: vals[y]; p = rng2.uniform(0, 1)
        C = math.cos(vals[1] - vals[-1])
        Pq = simulate(t, V, w, split=p); Pc = classical(t, w, p)
        tv = 0.5 * sum(abs(Pq.get(k, 0) - Pc.get(k, 0)) for k in set(Pq) | set(Pc))
        worst = max(worst, abs(tv - abs(C) / 8))
        # position law difference at site 1 for t=5: (1-2p)C/8
        if t == 5:
            d1 = sum(v for k, v in Pq.items() if k[0] == 1) - sum(v for k, v in Pc.items() if k[0] == 1)
            worst_pos = max(worst_pos, abs(d1 - (1 - 2 * p) * C / 8))
            if name == "W5":
                ex = lambda x, a, m: Pq.get((x, a, m), 0) - Pc.get((x, a, m), 0)
                e = [ex(1, 1, 1) - (1 - p) * C / 8, ex(1, 1, 2) + p * C / 8,
                     ex(-1, -1, 1) + (1 - p) * C / 8, ex(-1, -1, 2) - p * C / 8]
                R.setdefault("P4_W5_excess_maxerr", 0)
                R["P4_W5_excess_maxerr"] = max(R["P4_W5_excess_maxerr"], max(map(abs, e)))
    R[f"P4_{name}_TV_maxerr"] = worst
    if t == 5: R[f"P4_{name}_pos_maxerr"] = worst_pos
    R[f"P4_{name}_pass"] = worst < TOL

# ---------- P5 exhaustive subspace enumeration (no use of kappa)
def gf2_reduce_basis(vecs):
    basis = {}  # pivot -> vec
    for v in vecs:
        for pb in sorted(basis, reverse=True):
            if v >> pb & 1: v ^= basis[pb]
        if v:
            pb = v.bit_length() - 1
            for q in list(basis):
                if basis[q] >> pb & 1: basis[q] ^= v
            basis[pb] = v
    return basis
def reduce(v, basis):
    for pb in sorted(basis, reverse=True):
        if v >> pb & 1: v ^= basis[pb]
    return v

def analyse(t):
    H = hists(t); idx = {h: i for i, h in enumerate(H)}
    P = [path(h) for h in H]
    gens = defaultdict(int); endg = defaultdict(int)
    for i, (xs, as_) in enumerate(P):
        for s in range(t + 1):
            gens[(s, xs[s], as_[s])] |= 1 << i
        endg[(xs[t], as_[t])] |= 1 << i
    full = gf2_reduce_basis(list(gens.values()))
    endb = gf2_reduce_basis(list(endg.values()))
    # quotient: reduce generators modulo end-vertex span, then basis
    qb = gf2_reduce_basis([reduce(v, endb) for v in gens.values()])
    qvecs = list(qb.values()); k = len(qvecs)
    res = {"rank_tags": len(full), "expected_rank": (t * t + t + 2) // 2, "rank_quot": k,
           "expected_quot": (t - 1) * (t - 2) // 2}
    end = [(xs[t], as_[t]) for xs, as_ in P]
    sig = [sigma(h) for h in H]; vis = [visits(h) for h in H]
    pairs = [(i, j) for i in range(len(H)) for j in range(i + 1, len(H)) if end[i] == end[j]]
    def dkey(i, j):
        ys = sorted(set(vis[i]) | set(vis[j]))
        d = tuple((y, vis[i].get(y, 0) - vis[j].get(y, 0)) for y in ys if vis[i].get(y, 0) != vis[j].get(y, 0))
        nd = tuple((y, -v) for y, v in d)
        return min(d, nd)
    pd = {pr: dkey(*pr) for pr in pairs}
    # all elements of quotient space as combos
    elems = []
    for m in range(1 << k):
        v = 0
        for b in range(k):
            if m >> b & 1: v ^= qvecs[b]
        elems.append(v)
    # enumerate subspaces as frozensets of masks m (closure under xor)
    subs = set(); frontier = [frozenset([0])]; subs.add(frontier[0])
    while frontier:
        nf = []
        for S in frontier:
            for m in range(1, 1 << k):
                if m in S: continue
                T = frozenset(S | {s ^ m for s in S})
                if T not in subs: subs.add(T); nf.append(T)
        frontier = nf
    res["n_subspaces"] = len(subs)
    def crit(merged, vertex):
        acc = defaultdict(int)
        for (i, j) in merged:
            key = (end[i] if vertex else P[i][0][t], pd[(i, j)])
            acc[key] += sig[i] * sig[j]
        return all(v == 0 for v in acc.values())
    def atV0(merged):
        acc = defaultdict(int)
        for (i, j) in merged: acc[P[i][0][t]] += sig[i] * sig[j]
        return all(v == 0 for v in acc.values())
    stats = defaultdict(int); parts = {}; part_pass = {}; part_mindim = {}
    for S in subs:
        dim = len(S).bit_length() - 1
        vs = [elems[m] for m in S]
        merged = [(i, j) for (i, j) in pairs if all(((v >> i) ^ (v >> j)) & 1 == 0 for v in vs)]
        pk = frozenset(merged)
        cs, cv = crit(merged, False), crit(merged, True)
        stats["merging"] += bool(merged)
        if merged and cs: stats["merge_pass_site"] += 1
        if merged and cv: stats["merge_pass_vertex"] += 1
        if merged and not cs and atV0(merged): stats["V0_pass_crit_fail"] += 1; parts.setdefault("V0", set()).add(pk)
        if merged and cs and dim <= 1: stats["dim_le1_merge_pass"] += 1
        if not merged and dim <= 1: stats["dim_le1_full_sep"] += 1
        part_pass[pk] = (cs, cv)
        part_mindim[pk] = min(dim, part_mindim.get(pk, 99))
    res.update(stats)
    res["n_partitions"] = len(part_pass)
    res["V0_partitions"] = len(parts.get("V0", ()))
    res["passing_partitions_site"] = [(len(pk), part_mindim[pk], part_pass[pk][1]) for pk in part_pass if part_pass[pk][0]]
    if t == 5:
        w5 = set()
        for (i, j) in pairs:
            if tagof(5, W5, H[i]) == tagof(5, W5, H[j]): w5.add((i, j))
        res["W5_partition_mindim"] = part_mindim.get(frozenset(w5))
    return res

for t in (3, 4, 5):
    R[f"P5_t{t}"] = analyse(t)
r5 = R["P5_t5"]
R["P5_pass"] = (all(R[f"P5_t{t}"].get("merge_pass_site", 0) == 0 for t in (3, 4)) and r5["n_subspaces"] == 2825
                and r5["merging"] == 2481 and r5["merge_pass_site"] == 52 and r5["n_partitions"] == 679
                and len(r5["passing_partitions_site"]) == 2 and r5.get("dim_le1_merge_pass", 0) == 0)
json.dump(R, open(out, "x"), indent=1, default=str)
print(json.dumps(R, indent=1, default=str))
