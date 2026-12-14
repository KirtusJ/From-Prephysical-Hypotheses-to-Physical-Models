"""Follow-up to challenge_B.py (run 1 passed everything; these are added probes and predicates).
Own code again from STATEMENT.md; conventions as in challenge_B.py (a_0=+1, distinct unordered pairs,
merged iff E in L=ker kappa, width = least number of bits b of a passing kappa: F_2^P -> F_2^b).

PREDICATES / PROBES fixed before first run:
 F1 (wording probe, literal reading): the statement's definition of S_same(x,d), S_cross(x,d) does not
    write the restriction "n_h-n_h' in {d,-d}" inside the sum. Literal reading: S(x) = sum over ALL pairs
    at x. Probe: for t=2..4 and every subspace L of F_2^{P_{t+1}}, count L with [literal S_same(x)=0 and
    literal S_cross(x)=0 for all x] but vertex law failing directly at horizon t+1 (a counterexample to
    (B1) "if" under the literal reading). Reported with the first instance. Not a predicate of the theorem
    under the intended reading.
 F2 (denominator quality): number of passing subspaces that pass NON-trivially (contain at least one
    enclosed set that occurs) for vertex law at horizons 3..5 and position law at horizons 2..5.
 F3 (z3 calibration): for horizons T=3,4,5 and both laws, least b by z3 == least codim by exhaustive
    enumeration (values hard-coded from run1_main.txt: P: 1,2,2  V: 1,2,2).
 F4 (inequality beyond exhaustive range): with z3 widths (when both decided within TLIM seconds per query),
    w_P(t) <= w_V(t+1) <= w_P(t)+1 for t=5..TZ-1 and w_P(t) <= w_V(t) for t=6..TZ.
    Undecided (timeout) queries are reported as UNKNOWN and not counted as passes.
 F5 (wording probe for (B3)): replace "bit holding the rail a_t" by a bit holding the END rail a_{t+1}
    (constant on pairs with a common end vertex): count position-passing L_t (t=2..5) whose zero-extension
    fails the vertex law at t+1; this shows the bit a_t is needed and that the index t in "a_t" is essential.
 F6 (B3 sharpness, reported): for which t in range is w_V(t+1) = w_P(t)+1 and for which = w_P(t).
Usage: python3 followup.py OUTFILE TZ TLIM
"""
import sys, itertools, time
import z3
t0 = time.time(); OUT = open(sys.argv[1], 'x'); TZ = int(sys.argv[2]); TLIM = int(sys.argv[3])
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.write(s+"\n"); OUT.flush()
say("command: python3", " ".join(sys.argv), "| z3", z3.get_version_string())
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
def between(xh, xg, PL, smax=None):
    return frozenset((s, y) for (s, y) in PL if (smax is None or s <= smax) and min(xh[s], xg[s]) < y < max(xh[s], xg[s]))
def keys(T, law):
    PL = plaq(T); g = {}
    for h in itertools.product((1, -1), repeat=T): g.setdefault((path(h)[-1], h[-1]), []).append(h)
    tab = {}
    for v, hs in g.items():
        for h, k in itertools.combinations(hs, 2):
            E = between(path(h), path(k), PL); key = (v if law == 'V' else v[0], dcl(vis(h), vis(k)))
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
def mask(E, PL): return sum(1 << PL.index(p) for p in E)
def passes(tab, L, PL): return all(sum(c for E, c in d.items() if (L >> mask(E, PL)) & 1) == 0 for d in tab.values())
SUB = {n: all_subspaces(n) for n in (0, 1, 3, 6)}
say("subspace counts:", {n: len(v) for n, v in SUB.items()})

# F1 literal reading
for t in (2, 3, 4):
    T = t+1; PL = plaq(T); n = len(PL); vk = keys(T, 'V'); g = {}
    for p in itertools.product((1, -1), repeat=t): g.setdefault(path(p)[-1], []).append(p)
    same, cross = {}, {}
    for x, ps in g.items():
        for p, q in itertools.combinations(ps, 2):
            E = between(path(p), path(q), PL, t-2)
            if p[-1] == q[-1]: d = same.setdefault(x, {})
            else: d = cross.setdefault(x, {}); E = E | {(t-1, x)}
            d[E] = d.get(E, 0)+sgn(p)*sgn(q)
    bad = 0; first = None
    for L in SUB[n]:
        lit = passes(same, L, PL) and passes(cross, L, PL)
        if lit and not passes(vk, L, PL):
            bad += 1
            if first is None: first = [[p for i, p in enumerate(PL) if (v >> i) & 1] for v in range(1, 1 << n) if (L >> v) & 1]
    say(f"F1 t={t}: subspaces {len(SUB[n])}; literal-reading S all zero but vertex law fails: {bad}; first L (nonzero elements as plaquette sets): {first}")

# F2 nontrivial passes
for law, Ts in (('V', (3, 4, 5)), ('P', (2, 3, 4, 5))):
    for T in Ts:
        PL = plaq(T); n = len(PL); tab = keys(T, law); occ = set(mask(E, PL) for d in tab.values() for E in d)
        np_ = nt_ = 0
        for L in SUB[n]:
            if passes(tab, L, PL):
                np_ += 1; nt_ += any((L >> m) & 1 for m in occ)
        say(f"F2 law {law} horizon {T}: passing {np_}/{len(SUB[n])}, of which non-trivially (some occurring enclosed set merged) {nt_}; distinct enclosed sets occurring {len(occ)}")

# F5 end-rail bit instead of a_t
for t in (2, 3, 4, 5):
    PLt = plaq(t); nt = len(PLt); PL = plaq(t+1); pk = keys(t, 'P'); vk = keys(t+1, 'V'); npos = nfail = 0
    for Lt in SUB[nt]:
        if not passes(pk, Lt, PLt): continue
        npos += 1
        # zero extension of kappa_t (bit a_{t+1} is constant on pairs): merged iff E restricted to P_t in L_t
        ok = all(sum(c for E, c in d.items() if (Lt >> mask(frozenset(p for p in E if p in PLt), PLt)) & 1) == 0 for d in vk.values())
        nfail += (not ok)
    say(f"F5 t={t}: position-passing L_t: {npos}; zero-extension WITHOUT the a_t bit (end-rail bit instead) fails vertex law at t+1 on {nfail}")

# F3/F4 z3 widths
def z3_width(T, law, bmax):
    PL = plaq(T); tab = keys(T, law); res = []
    for b in range(0, bmax+1):
        s = z3.Solver(); s.set("timeout", TLIM*1000)
        K = [[z3.Bool(f"k_{i}_{j}") for j in range(len(PL))] for i in range(b)]
        mcache = {}
        def merged(E):
            if E not in mcache:
                bits = []
                for i in range(b):
                    x = z3.BoolVal(False)
                    for p in E: x = z3.Xor(x, K[i][PL.index(p)])
                    bits.append(z3.Not(x))
                mcache[E] = z3.And(bits) if bits else z3.BoolVal(True)
            return mcache[E]
        for d in tab.values():
            s.add(z3.Sum([z3.If(merged(E), c, 0) for E, c in d.items() if c]) == 0)
        t1 = time.time(); r = str(s.check()); res.append((b, r, round(time.time()-t1, 1)))
        if r == 'sat': return b, res
        if r != 'unsat': return None, res
    return None, res
EXH = {('P', 3): 1, ('P', 4): 2, ('P', 5): 2, ('V', 3): 1, ('V', 4): 2, ('V', 5): 2}
W = {}; f3 = [0, 0]; f4 = [0, 0, 0]
for T in range(2, TZ+1):
    for law in 'PV':
        w, res = z3_width(T, law, T)
        W[(law, T)] = w; say(f"z3 width horizon {T} law {law}: least b = {w}; queries (b, result, seconds) = {res}; elapsed {time.time()-t0:.0f}s")
        if (law, T) in EXH:
            f3[0] += 1; f3[1] += (w != EXH[(law, T)])
say(f"F3 z3 vs exhaustive: checked {f3[0]}, failed {f3[1]}")
for t in range(2, TZ):
    a, b = W[('P', t)], W[('V', t+1)]
    if a is None or b is None: f4[2] += 1; say(f"F4 t={t}: UNKNOWN (w_P={a}, w_V(t+1)={b})"); continue
    ok = a <= b <= a+1; f4[0] += 1; f4[1] += (not ok)
    say(f"F4/F6 t={t}: w_P(t)={a}, w_V(t+1)={b}, inequality {'holds' if ok else 'FAILS'}; w_V(t+1)-w_P(t) = {b-a}; w_V(t)={W[('V',t)]}, w_P(t)<=w_V(t): {None if W[('V',t)] is None else a <= W[('V',t)]}")
say(f"F4: decided {f4[0]}, failed {f4[1]}, unknown {f4[2]}")
say("widths:", {f"{k[0]}{k[1]}": v for k, v in sorted(W.items())})
say("total elapsed %.0fs" % (time.time()-t0))
sys.exit(1 if (f3[1] or f4[1]) else 0)
