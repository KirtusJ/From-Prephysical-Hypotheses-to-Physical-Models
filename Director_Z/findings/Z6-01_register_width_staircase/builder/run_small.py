"""run_small.py T MODE [NSAMPLES]   (seed 20261113; result file opened 'x')

Objects.  EE = set of enclosed sets (nonzero vectors of F_2^P).  For a subspace L of F_2^P:
M = EE & L (merged pattern), U = EE \\ L, V = span(M), Q = F_2^P / V, Ubar = image of U in Q.
  w(M)   = |P| - max{dim L' : L' & EE = M}                       (exact least width for pattern M)
  alpha(M) = max dim of a subspace A of Q with A\\0 inside Ubar     (subspace certificate)
  cl(M)  : is there a set S in Q, |S| = 2^(w-1)+1, all pairwise sums in Ubar (clique certificate
           reaching w); only searched when alpha < w
  SB(M)  = max over shattered X (by definition: every nonempty subset in EE) of |X| - dim(L & F^X)

HYPOTHESIS tested per instance before any predicate: M is closed, i.e. span(M) & EE = M
(equivalently 0 not in Ubar).  The number qualifying is reported.

PREDICATES (fixed before the first run):
 P1 soundness      : alpha(M) <= w(M) for every qualifying M.                (expected TRUE: proved)
 P2 dominates SB   : SB(M) <= alpha(M) for every qualifying M.               (expected TRUE: proved)
 P3 tightness      : alpha(M) == w(M) for every qualifying M.                (unknown; count failures)
 P3c clique-tight  : whenever alpha<w a clique certificate of size 2^(w-1)+1 exists. (unknown)
 P4 exactness      : w(M) by DFS in the quotient == w(M) by enumeration of ALL subspaces (MODE=all only).
 P5 control (T=5)  : M={{(3,0)}} is closed, passes vertex and position law, w=2; M={} has w=3.
 P6 theorem A(i)   : shattered-by-definition sets == pairwise compatible sets (count both).
Also reported, no predicate: per law the least w over passing qualifying patterns seen, and
SB, alpha at those patterns.

MODE all    : every subspace L of F_2^P (feasible for T=5: 2825 subspaces).
MODE sample : NSAMPLES random subspaces (dimension uniform in 0..|P|, spanned by random vectors),
              plus L=0; patterns deduplicated.
"""
import sys, random, json, itertools
import z601b as Z
T = int(sys.argv[1]); MODE = sys.argv[2]; NS = int(sys.argv[3]) if len(sys.argv) > 3 else 0
random.seed(20261113)
out = open(f"small_t{T}_{MODE}{NS or ''}.jsonl", "x")
P, idx, pairs = Z.setting(T); nP = len(P)
EE = {p[0] for p in pairs}
Kv, Kp = Z.keycoefs(pairs, 'vertex'), Z.keycoefs(pairs, 'position')
shat = Z.shattered_sets(nP, EE)
# P6
def compat(p, q):
    (s, y), (s2, y2) = sorted([p, q])
    if s == s2: return False
    return abs(y2-y) == 1 if s2 == s+1 else abs(y2-y) <= s2-s-2
comp = set()
def rec(X, lst, start):
    comp.add(X)
    for i in range(start, nP):
        if all(compat(P[i], P[j]) for j in lst): rec(X | 1 << i, lst+[i], i+1)
rec(0, [], 0)
P6 = (set(shat) == comp)
print(f"T={T} |P|={nP} |EE|={len(EE)} shattered={len(shat)} compatible={len(comp)} P6={P6} max|X|={max(bin(x).count('1') for x in shat)}")

patterns = {}   # frozenset(M) -> max dim L seen (MODE all: exact)
if MODE == 'all':
    seen = {frozenset([0])}; frontier = [frozenset([0])]
    while frontier:
        nxt = []
        for L in frontier:
            for v in range(1, 1 << nP):
                if v not in L:
                    L2 = frozenset(L | {x ^ v for x in L})
                    if L2 not in seen: seen.add(L2); nxt.append(L2)
        frontier = nxt
    print("subspaces:", len(seen))
    for L in seen:
        M = frozenset(EE & L); d = len(L).bit_length()-1
        patterns[M] = max(patterns.get(M, -1), d)
else:
    Ls = [{0}]
    for _ in range(NS):
        d = random.randint(0, nP)
        Ls.append(Z.span([random.randrange(1, 1 << nP) for _ in range(d)]))
    for L in Ls:
        M = frozenset(EE & L); d = len(L).bit_length()-1
        patterns[M] = max(patterns.get(M, -1), d)
print("distinct patterns:", len(patterns))

stats = dict(n=0, qualify=0, P1_fail=0, P2_fail=0, P3_fail=0, P3c_fail=0, P4_fail=0, SB_lt_alpha=0,
             pass_vertex=0, pass_position=0, nonexh=0)
best = {'vertex': None, 'position': None}
rows = []
for M in sorted(patterns, key=lambda m: (len(m), sorted(m))):
    stats['n'] += 1
    U = EE - M
    B, Ubar = Z.quotient(M, U)
    if 0 in Ubar: continue
    stats['qualify'] += 1
    Uc, dq, free = Z.compress(Ubar, set(B), nP)
    alpha, basisA, ex1, _ = Z.maxsub(Uc)
    comp_set = set(range(1, 1 << dq)) - Uc
    dimL, _, ex2, _ = Z.maxsub(comp_set)
    w = dq - dimL
    if not (ex1 and ex2): stats['nonexh'] += 1
    sb = Z.SB(shat, M)
    pv, pp = Z.passing(Kv, M), Z.passing(Kp, M)
    cl = None
    if alpha < w:
        found, exc = Z.maxclique0(Uc, 1 << (w-1), node_limit=2000000)
        cl = (found is not None) if exc or found else 'unfinished'
    row = dict(M=sorted(M), nM=len(M), rankM=len(B), w=w, alpha=alpha, SB=sb, clique_reaches_w=cl,
               pass_vertex=pv, pass_position=pp)
    if MODE == 'all':
        row['w_enum'] = nP - patterns[M]
        if row['w_enum'] != w: stats['P4_fail'] += 1
    rows.append(row); out.write(json.dumps(row) + "\n")
    if alpha > w: stats['P1_fail'] += 1
    if sb > alpha: stats['P2_fail'] += 1
    if sb < alpha: stats['SB_lt_alpha'] += 1
    if alpha != w:
        stats['P3_fail'] += 1
        if cl is not True: stats['P3c_fail'] += 1
    stats['pass_vertex'] += pv; stats['pass_position'] += pp
    for law, f in (('vertex', pv), ('position', pp)):
        if f and (best[law] is None or w < best[law]['w']): best[law] = row
if T == 5:
    m30 = frozenset([1 << idx[(3, 0)]])
    r30 = [r for r in rows if r['M'] == sorted(m30)]
    r0 = [r for r in rows if r['M'] == []]
    P5 = bool(r30) and r30[0]['w'] == 2 and r30[0]['pass_vertex'] and r30[0]['pass_position'] and r0[0]['w'] == 3
    stats['P5_control'] = P5
    print("control rows:", r30, r0)
stats['P6'] = P6
stats['least_w_passing'] = {k: (v and {x: v[x] for x in ('w', 'alpha', 'SB', 'nM')}) for k, v in best.items()}
# distribution of (SB, alpha, w)
dist = {}
for r in rows:
    k = f"SB{r['SB']}_a{r['alpha']}_w{r['w']}"; dist[k] = dist.get(k, 0) + 1
stats['dist'] = dict(sorted(dist.items()))
out.write(json.dumps({'summary': stats, 'argv': sys.argv}) + "\n"); out.close()
print(json.dumps(stats, indent=1))
