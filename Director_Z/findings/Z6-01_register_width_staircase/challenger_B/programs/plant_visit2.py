"""Challenger B program for "Theorem B (one more tick)". Written from STATEMENT.md only.
The theorem is NOT assumed anywhere: "direct" quantities are computed at horizon T=t+1 from the
Setting; "prefix" quantities (S_same, S_cross) are computed at horizon t from the statement's
definitions; the two are then compared.

Conventions fixed here (and varied where said): a_0=+1 unless --a0 -1; pairs are unordered pairs of
DISTINCT histories; class {d,-d} is represented by the lexicographically smaller of the two sparse
site-sorted tuples; a subspace L is ker(kappa); "merged" iff E in L; width = codim L.

PREDICATES (fixed before the first run; each one can fail; counts printed with denominators):
 P0  plaquette bookkeeping: for T=1..TID+1, |P_T| from the definition == (T-1)(T-2)/2, and my
     global index (s,y)->s(s-1)/2+(y+s-1)/2 equals the position in the definition's list (so P_t
     is a prefix of P_{t+1}).  [T=0 is probed and reported separately, not counted.]
 P1  (i) for t=1..TID and every pair of t-step histories ending at the same site x on DIFFERENT
     rails: (t-1,x) satisfies 1<=t-1<=(t+1)-2, |x|<=t-2, x=t-2 mod 2 (is in P_{t+1}), and the two
     are at x+1 and x-1 at time t-1.
 P2  (i) for every pair of (t+1)-step histories with a common end vertex: the enclosed set computed
     from the Setting at horizon t+1 (scan of all (s,y) in P_{t+1}) equals
     {plaquettes of times <=t-2 between the prefixes} union ({(t-1,x)} if prefixes on different
     rails else {}), and for same-rail prefixes also equals the horizon-t enclosed set of the prefixes.
     Also: every (s,y) strictly between two such histories at any time 0..t+1 lies in P_{t+1}
     (Setting's "E subset of P"), and E is nonempty for distinct histories.
 P3  (ii) sigma_{t+1}(h)sigma_{t+1}(h') == sigma_t(p)sigma_t(p') * (1 if same rail else a),
     a = common last step; and for cross pairs exactly one prefix has a_t=-1.
 P4  (iii) n_h-n_h' (visits at times 0..t) == n_p-n_p' (visits at times 0..t-1) as vectors, and
     both histories are at x at time t.
 P5  (iv) for every x reached at time t and each a in {+1,-1}, (x+a,a) is the end vertex of some
     (t+1)-step history, and (x,a)->(x+a,a) is a bijection onto the end vertices of horizon t+1.
 P6  formal key identity: for every (x,a,{d,-d}) the coefficient table {enclosed set: integer} of
     the vertex key ((x+a,a),{d,-d}) at horizon t+1, computed directly, equals
     Ssame(x,d) + a*Scross(x,d) as tables (cross sets augmented by (t-1,x)); the key sets agree.
 P6b S_same(x,d) table == direct position key (x,{d,-d}) table at horizon t.
 P7  (v) (B1) both directions, exhaustive: for t+1 in 3..TSUB+1... precisely for every t with
     |P_{t+1}|<=6 (t=1..4) and EVERY subspace L of F_2^{P_{t+1}}:
     [all vertex keys at horizon t+1 vanish on L, direct] == [all S_same and all S_cross vanish].
     2x2 table reported; "=>" and "<=" counted separately.
 P7r same on random subspaces for t=5,6 (horizons 6,7), fixed seed, dimension uniform in 0..|P|.
 P8  (B2) for every L in P7 with all S_same,S_cross zero (count reported): L cap F_2^{P_t} passes
     the position law at horizon t computed directly.  Also reported (not a predicate): how many L
     have position law at t passing but (B1) condition failing (converse of B2, not claimed).
 P9  (B3) for every t with |P_t|<=6 (t=1..5) and EVERY subspace L_t of F_2^{P_t} that passes the
     position law at horizon t (count reported): the map (kappa_t extended by M on row t-1, plus one
     bit = parity of the row-(t-1) part) passes the vertex law at horizon t+1, directly; for
     M=0 and for NM random linear M (arbitrary extension, which the statement does not fix).
 P9c (vi) the tag bit beta(h)=[a_t=-1] on (t+1)-step histories satisfies, for every pair with a
     common end vertex, beta(h)+beta(h') == |E cap row (t-1)| mod 2 (i.e. it is a flux, kappa=1
     on every plaquette of time t-1, 0 elsewhere).
 P10 (vii) exhaustive widths for horizons T<=5: w_P(T), w_V(T) = least codim of a passing subspace;
     w_P(t)<=w_V(t+1)<=w_P(t)+1 for t=2..4 and w_P(t)<=w_V(t) for t=1..5. t=0,1 probed and reported.
 P11 convention probe (reported, not a predicate of the theorem): rerun P3 and P6 with a_0=-1.
Usage: python3 challenge_B.py OUTFILE TID NRAND NM SEED [--a0 -1]
"""
import sys, itertools, random, time, json
t0 = time.time()
OUT = open(sys.argv[1], 'x')
TID, NRAND, NM, SEED = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
A0 = -1 if '--a0' in sys.argv and sys.argv[sys.argv.index('--a0')+1] == '-1' else 1
rng = random.Random(SEED)
def say(*a):
    s = " ".join(str(x) for x in a); print(s); OUT.write(s+"\n"); OUT.flush()
say("command: python3", " ".join(sys.argv)); say("a_0 =", A0)

RES = {}  # predicate -> [checked, failed, first failure]
def chk(name, ok, info=None):
    r = RES.setdefault(name, [0, 0, None]); r[0] += 1
    if not ok:
        r[1] += 1
        if r[2] is None: r[2] = info

def plaq_list(T): return [(s, y) for s in range(1, T-1) for y in range(-(s-1), s) if (y-(s-1)) % 2 == 0]
def in_P(T, s, y): return 1 <= s <= T-2 and abs(y) <= s-1 and (y-(s-1)) % 2 == 0
def pidx(s, y): return s*(s-1)//2 + (y+s-1)//2
def hists(T): return list(itertools.product((1, -1), repeat=T))
def path(h):
    xs = [0]
    for a in h: xs.append(xs[-1]+a)
    return xs
def sign(h, a0=None):
    prev = A0 if a0 is None else a0; N = 0
    for a in h:
        if prev == -1 and a == -1: N += 1
        prev = a
    return -1 if N % 2 else 1
def visits(h):  # times 0..T-1
    n = {}
    for x in path(h)[:-1]: n[x] = n.get(x, 0)+1
    return n
def diff(n1, n2):
    d = {}
    for k in set(n1) | set(n2):
        v = n1.get(k, 0)-n2.get(k, 0)
        if v: d[k] = v
    return d
def dclass(d):
    p = tuple(sorted(d.items())); m = tuple(sorted((k, -v) for k, v in d.items()))
    return min(p, m)
def E_direct(T, xh, xg, PL):  # scan all plaquettes of horizon T
    m = 0
    for (s, y) in PL:
        if min(xh[s], xg[s]) < y < max(xh[s], xg[s]): m |= 1 << pidx(s, y)
    return m
def E_upto(xh, xg, smax):  # plaquettes of times 1..smax between, constructed row by row
    m = 0
    for s in range(1, smax+1):
        lo, hi = min(xh[s], xg[s]), max(xh[s], xg[s])
        for y in range(lo+1, hi):
            if (y-(s-1)) % 2 == 0: m |= 1 << pidx(s, y)
    return m
def addc(tab, key, E, c):
    d = tab.setdefault(key, {}); d[E] = d.get(E, 0)+c
def norm(tab):
    o = {}
    for k, d in tab.items():
        dd = {E: c for E, c in d.items() if c}
        if dd: o[k] = dd
    return o

def direct_keys(T, law):  # law 'V' or 'P'; from the Setting only
    PL = plaq_list(T); groups = {}
    for h in hists(T):
        xs = path(h); groups.setdefault((xs[-1], h[-1]) if T > 0 else (0, A0), []).append(h)
    tab = {}; npairs = 0
    for v, hs in groups.items():
        for h, g in itertools.combinations(hs, 2):
            E = E_direct(T, path(h), path(g), PL)
            key = (v if law == 'V' else v[0], dclass(diff(visits(h), visits(g))))
            addc(tab, key, E, sign(h)*sign(g)); npairs += 1
    return tab, npairs, set(groups)

def prefix_S(t):  # S_same, S_cross tables at horizon t, per statement; masks in global index
    groups = {}
    for p in hists(t): groups.setdefault(path(p)[-1], []).append(p)
    same, cross = {}, {}; ns = nc = 0
    for x, ps in groups.items():
        for p, q in itertools.combinations(ps, 2):
            xp, xq = path(p), path(q); key = (x, dclass(diff(visits(p[:-1]), visits(q[:-1])))); c = sign(p)*sign(q)
            E = E_upto(xp, xq, t-2)
            if p[-1] == q[-1]: addc(same, key, E, c); ns += 1
            else:
                ok = in_P(t+1, t-1, x) and {xp[t-1], xq[t-1]} == {x-1, x+1}
                chk('P1', ok, (t, p, q))
                addc(cross, key, E | (1 << pidx(t-1, x)), c); nc += 1
    return same, cross, ns, nc, set(groups)

# ---------- P0
for T in range(1, TID+2):
    PL = plaq_list(T)
    chk('P0', len(PL) == (T-1)*(T-2)//2 and all(pidx(s, y) == i for i, (s, y) in enumerate(PL)), T)
say("probe T=0: |P_0| from definition =", len(plaq_list(0)), "; formula (T-1)(T-2)/2 =", (0-1)*(0-2)//2)

# ---------- P1..P6b, P9c pairwise for t=1..TID
for t in range(1, TID+1):
    T = t+1; PL = plaq_list(T); groups = {}
    for h in hists(T): groups.setdefault((path(h)[-1], h[-1]), []).append(h)
    n_same = n_cross = 0
    for v, hs in groups.items():
        a = v[1]; x = v[0]-a
        for h, g in itertools.combinations(hs, 2):
            xh, xg = path(h), path(g); p, q = h[:t], g[:t]
            E = E_direct(T, xh, xg, PL)
            crossp = p[-1] != q[-1]
            Epre = E_upto(xh, xg, t-2)
            exp = Epre | ((1 << pidx(t-1, x)) if crossp else 0)
            ok2 = (E == exp) and E != 0
            if not crossp:
                ok2 = ok2 and E == E_direct(t, path(p), path(q), plaq_list(t))
            for s in range(0, T+1):
                for y in range(min(xh[s], xg[s])+1, max(xh[s], xg[s])):
                    if (y-(s-1)) % 2 == 0 and not in_P(T, s, y): ok2 = False
                    if (y-(s-1)) % 2 != 0 and (y - xh[s]) % 2 != 0: pass
            chk('P2', ok2, (t, h, g))
            fac = a if crossp else 1
            ok3 = sign(h)*sign(g) == sign(p)*sign(q)*fac and ((not crossp) or sorted((p[-1], q[-1])) == [-1, 1])
            chk('P3', ok3, (t, h, g))
            chk("P4", diff(visits(h), visits(g)) == diff(visits(p[:-1]), visits(q[:-1])) and xh[t] == x == xg[t], (t, h, g))
            beta = (h[t-1] == -1) ^ (g[t-1] == -1)
            rowpar = sum(1 for (s, y) in PL if s == t-1 and (E >> pidx(s, y)) & 1) % 2
            chk('P9c', int(beta) == rowpar, (t, h, g))
            n_same += (not crossp); n_cross += crossp
    sites = set(path(p)[-1] for p in hists(t))
    img = set((xx+aa, aa) for xx in sites for aa in (1, -1))
    chk('P5', img == set(groups) and len(img) == 2*len(sites), t)
    dk, npairs, _ = direct_keys(T, 'V'); same, cross, ns, nc, _ = prefix_S(t)
    built = {}
    for a in (1, -1):
        for (xx, dc), d in same.items():
            for E, c in d.items(): addc(built, ((xx+a, a), dc), E, c)
        for (xx, dc), d in cross.items():
            for E, c in d.items(): addc(built, ((xx+a, a), dc), E, a*c)
    chk('P6', norm(dk) == norm(built), t)
    pk, npp, _ = direct_keys(t, 'P')
    chk('P6b', norm(pk) == norm(same), t)
    say(f"t={t}: horizon t+1={T}: |P|={len(PL)}, pairs with common end vertex={npairs} "
        f"(same-rail prefixes {n_same}, cross {n_cross}); prefix pairs at site: same {ns}, cross {nc}; "
        f"vertex keys {len(dk)}, S_same keys {len(same)}, S_cross keys {len(cross)}, "
        f"keys with d=0: vertex {sum(1 for k in dk if k[1]==())}, cross {sum(1 for k in cross if k[1]==())}; "
        f"elapsed {time.time()-t0:.1f}s")

# ---------- subspaces
def all_subspaces(n):
    """every subspace of F_2^n as a membership bitmask over the 2^n vectors (bit v set iff v in L)"""
    seen = {1}; frontier = [1]
    while frontier:
        nxt = []
        for L in frontier:
            for v in range(1, 1 << n):
                if (L >> v) & 1: continue
                M = L
                for u in range(1 << n):
                    if (L >> u) & 1: M |= 1 << (u ^ v)
                if M not in seen: seen.add(M); nxt.append(M)
        frontier = nxt
    return sorted(seen)
def gauss_count(n):
    tot = 0
    for k in range(n+1):
        num = den = 1
        for i in range(k): num *= (2**(n-i)-1); den *= (2**(i+1)-1)
        tot += num//den
    return tot
def dimL(L): return bin(L).count("1").bit_length()-1
def vanish(tab, member):  # every key: sum of coefficients of merged sets is zero
    for k, d in tab.items():
        if sum(c for E, c in d.items() if member(E)) != 0: return False
    return True
SUBS = {}
def subs(n):
    if n not in SUBS:
        SUBS[n] = all_subspaces(n); assert len(SUBS[n]) == gauss_count(n), (n, len(SUBS[n]))
    return SUBS[n]

W = {}
# ---------- P7, P8 exhaustive for t=1..4 (|P_{t+1}| <= 6)
for t in range(1, 5):
    T = t+1; n = (T-1)*(T-2)//2; nt = (t-1)*(t-2)//2
    dk, _, _ = direct_keys(T, 'V'); same, cross, _, _, _ = prefix_S(t); pk, _, _ = direct_keys(t, 'P')
    tabl = {(a, b): 0 for a in (0, 1) for b in (0, 1)}; fine = {}; nB2 = 0; conv = 0
    for L in subs(n):
        mem = lambda E, L=L: (L >> E) & 1
        dv = vanish(dk, mem); ss = vanish(same, mem); sc = vanish(cross, mem)
        tabl[(int(dv), int(ss and sc))] += 1; fine[(ss, sc)] = fine.get((ss, sc), 0)+1
        chk('P7', dv == (ss and sc), (t, L))
        if dv: chk('P7_fwd', ss and sc, (t, L))
        if ss and sc: chk('P7_bwd', dv, (t, L))
        Lt = L & ((1 << (1 << nt))-1)
        pp = vanish(pk, lambda E, Lt=Lt: (Lt >> E) & 1)
        if ss and sc:
            nB2 += 1; chk('P8', pp, (t, L))
        elif pp: conv += 1
    say(f"P7/P8 t={t} horizon {T}: subspaces of F_2^{n}: {len(subs(n))}; table (direct vertex pass, S-condition) = {tabl}; "
        f"(S_same all 0, S_cross all 0) = {fine}; B2 hypothesis holds on {nB2}; "
        f"position law at t passes but S-condition fails on {conv}; elapsed {time.time()-t0:.1f}s")

# ---------- P10 widths, exhaustive horizons 0..5
for T in range(0, 6):
    n = max(0, (T-1)*(T-2)//2) if T >= 1 else 0
    for law in 'PV':
        tab, npairs, _ = direct_keys(T, law)
        best = None; npass = 0
        for L in subs(n):
            if vanish(tab, lambda E, L=L: (L >> E) & 1):
                npass += 1; cod = n-dimL(L)
                if best is None or cod < best: best = cod
        W[(law, T)] = best
        say(f"width horizon T={T} law {law}: |P|={n}, pairs={npairs}, passing subspaces {npass}/{len(subs(n))}, least codim = {best}")
for t in range(2, 5):
    chk('P10', W[('P', t)] <= W[('V', t+1)] <= W[('P', t)]+1, (t, W[('P', t)], W[('V', t+1)]))
for t in range(1, 6):
    chk('P10', W[('P', t)] <= W[('V', t)], (t,))
for t in (0, 1):
    say(f"probe (outside t>=2) t={t}: w_P(t)={W[('P',t)]}, w_V(t+1)={W[('V',t+1)]}, "
        f"inequality holds: {W[('P',t)] <= W[('V',t+1)] <= W[('P',t)]+1}")
say("widths:", {f"{k[0]}{k[1]}": v for k, v in sorted(W.items())})

# ---------- P9 exhaustive over L_t, t=1..5
def reduce_basis(vecs):
    basis = []  # list of (pivot, vec), fully reduced not needed
    for v in vecs:
        for pb, b in basis:
            if (v >> pb) & 1: v ^= b
        if v:
            pv = v.bit_length()-1
            basis = [(pb, b ^ v if (b >> pv) & 1 else b) for pb, b in basis]+[(pv, v)]
    return basis
def red(basis, v):
    for pb, b in basis:
        if (v >> pb) & 1: v ^= b
    return v
def basis_of_mask(L, n):
    return reduce_basis([v for v in range(1, 1 << n) if (L >> v) & 1])
for t in range(1, 6):
    T = t+1; nt = (t-1)*(t-2)//2; n = (T-1)*(T-2)//2; row = n-nt
    pk, _, _ = direct_keys(t, 'P'); dk, _, _ = direct_keys(T, 'V')
    npos = 0; ncase = 0
    for Lt in subs(nt):
        if not vanish(pk, lambda E, Lt=Lt: (Lt >> E) & 1): continue
        npos += 1; basis = basis_of_mask(Lt, nt); low = (1 << nt)-1
        Ms = [[0]*row]+[[rng.randrange(1 << nt) for _ in range(row)] for _ in range(NM)]
        for M in Ms:
            Mr = [red(basis, m) for m in M]  # values in a fixed complement of L_t: kappa_t-values of arbitrary vectors
            def mem(E, basis=basis, Mr=Mr, low=low, nt=nt, row=row):
                r = E >> nt
                if bin(r).count("1") % 2: return False
                val = red(basis, E & low)
                for j in range(row):
                    if (r >> j) & 1: val ^= Mr[j]
                return val == 0
            chk('P9', vanish(dk, mem), (t, Lt, M)); ncase += 1
    say(f"P9 t={t}: subspaces of F_2^{nt}: {len(subs(nt))}, passing position law at t: {npos}; "
        f"combined maps tested (M=0 and {NM} random M each): {ncase}; elapsed {time.time()-t0:.1f}s")

# ---------- P7r random subspaces t=5,6
for t in (5, 6):
    T = t+1; n = (T-1)*(T-2)//2
    dk, _, _ = direct_keys(T, 'V'); same, cross, _, _, _ = prefix_S(t)
    tabl = {(a, b): 0 for a in (0, 1) for b in (0, 1)}
    for i in range(NRAND):
        k = rng.randrange(n+1); basis = reduce_basis([rng.randrange(1, 1 << n) for _ in range(k)])
        mem = lambda E, basis=basis: red(basis, E) == 0
        dv = vanish(dk, mem); sc = vanish(same, mem) and vanish(cross, mem)
        tabl[(int(dv), int(sc))] += 1; chk('P7r', dv == sc, (t, [b for _, b in basis]))
    say(f"P7r t={t} horizon {T}: {NRAND} random subspaces of F_2^{n} (seed {SEED}); table (direct pass, S-condition) = {tabl}")

say("SUMMARY (predicate: checked, failed, first failure)")
for k in sorted(RES): say(f"  {k}: checked {RES[k][0]}, failed {RES[k][1]}, first failure {RES[k][2]}")
say("total elapsed %.1fs" % (time.time()-t0))
sys.exit(1 if any(r[1] for r in RES.values()) else 0)
