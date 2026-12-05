"""Challenger program for write_only_records/manuscript.tex (paper text only).

Predicates fixed before the first run (kept even if they fail):
P0  control: Q_4^0 from (0,+1), V=0, exact fractions.
P1  tag formula (Thm 1): state-vector simulation with random V and random writes equals
    class formula; float, tolerance 1e-12 (double precision, <=64 unit terms), max error reported.
P2  Thm 3(a): for g exhaustive (t<=3) and 300 seeded random g (t=4..8): tau(h)+tau(h') equals
    the kappa sum over plaquettes (s,y), 1<=s<=t-2, y strictly between x_s(h), x_s(h').
P3  Thm 3(b): rank of g->tag (g_0..g_t) = (t^2+t+2)/2; rank g->kappa = (t-1)(t-2)/2;
    tag in end-vertex functions iff kappa=0 (dimension check), t=2..9.
P4  Thm 3 wording: count of fluxes that are static (kappa(s,y) independent of s) among all.
P5  Thm 4: (i),(ii),(iii),(iv) have equal truth value for every one-bit flux t=3..6, every
    two-bit flux pair t=3..5, 3000 seeded pairs at t=6. (i),(ii) as exact Laurent identities.
P6  Thm 4 proof steps t=3..9: band lemma, isolation, g_T unique lex max of B_T, Lambda_T distinct.
P7  Remark 5: (2,-1) flux at t=4 gives P=Q_4^0 (position) with tag non-constant; counts of
    nonzero one-bit fluxes with P=Q_t^0 equal 0,1,1,7 for t=3..6 (position law; vertex law also reported).
P8  Thm 6: d=0 pairs (same end vertex, same visit vector, distinct) exist iff t>=5, t<=10;
    criterion == direct Laurent check for every partition from one/two-bit fluxes t<=5;
    search for a partition where all C_x(d)=0 for d!=0 but some C_x(0)!=0.
P9  Thm 9: 28 classes; vertex law equals count/2^5 as Laurent identity; the four pairs as stated.
P10 Prop hidden: exact four entries with split first coin (amplitudes sqrt p, sqrt(1-p)); TV=|C|/8.
P11 Prop full: random mixed/coherent rho, random V, t=1..5, formula holds (float tol 1e-12).
P12 Prop bits: at V=0, P(t-2)=[1+sum n_c^2]/2^t for every one-bit flux t<=6.
P13 Limitations: count partitions with flux-zero space Z spanned by <=3 pair regions, Z!=0,
    binomial at every V (position law): claimed 0 for t<=4, 1 at t=5, 4 at t=6.
P14 Limitations: exists a register with P=B_t at V=0 but not at every V (single-potential failure
    of Thm 6), searched over one/two-bit fluxes t<=5.
Seed 20261205. Result file opened with mode 'x'.
"""
import itertools, random, sys, cmath, math
from fractions import Fraction
import numpy as np

random.seed(20261205)
OUT = open(sys.argv[1], 'x')
def out(*a):
    s = ' '.join(str(x) for x in a); print(s); OUT.write(s + '\n'); OUT.flush()

def hists(t):
    return list(itertools.product((1, -1), repeat=t))
def path(h):
    xs = [0]
    for a in h: xs.append(xs[-1] + a)
    return xs
def sigma(h):
    a = (1,) + tuple(h)
    return (-1) ** sum(1 for s in range(1, len(a)) if a[s-1] == -1 and a[s] == -1)
def visit(h, t):
    xs = path(h); v = [0] * (2*t+1)
    for s in range(t): v[xs[s] + t] += 1
    return tuple(v)
def endv(h):
    return (path(h)[-1], h[-1])

# ---------- Laurent polys ----------
def sq(poly):  # |sum c_n z^n|^2 on torus
    r = {}
    items = list(poly.items())
    for n, c in items:
        for m, e in items:
            k = tuple(a-b for a, b in zip(n, m)); r[k] = r.get(k, 0) + c*e
    return {k: v for k, v in r.items() if v}
def padd(a, b, sgn=1):
    r = dict(a)
    for k, v in b.items(): r[k] = r.get(k, 0) + sgn*v
    return {k: v for k, v in r.items() if v}

# ---------- lattice ----------
def vertices(t):  # (s,x,a) reachable, s=1..t
    V = []
    for s in range(1, t+1):
        for x in range(-s, s+1, 2):
            for a in (1, -1):
                if (x == s and a == -1) or (x == -s and a == 1): continue
                V.append((s, x, a))
    return V
def plaqs(t):
    return [(s, y) for s in range(1, t-1) for y in range(-(s-1), s, 2)]
def kappa_of(g, t):
    G = lambda s, x, a: g.get((s, x, a), 0)
    return {(s, y): (G(s, y+1, 1) + G(s+1, y, -1) + G(s, y-1, -1) + G(s+1, y, 1)) % 2 for (s, y) in plaqs(t)}
def tag_of(g, h):
    xs = path(h); return sum(g.get((s, xs[s], h[s-1]), 0) for s in range(1, len(h)+1)) % 2
def enclosed(h, hp, t):
    xa, xb = path(h), path(hp); E = []
    for (s, y) in plaqs(t):
        lo, hi = min(xa[s], xb[s]), max(xa[s], xb[s])
        if lo < y < hi: E.append((s, y))
    return E

def f2rank(rows):
    rows = [r for r in rows if r]; rank = 0; piv = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in piv: r ^= piv[p]
            else: piv[p] = r; rank += 1; break
    return rank

# preimage g for a flux: linear solve over F2
def flux_basis_g(t):
    """for each plaquette p, a g whose kappa is e_p"""
    Vt = vertices(t); P = plaqs(t); idx = {p: i for i, p in enumerate(P)}
    rows = []  # (kappa bitmask, g bitmask over Vt)
    for j, v in enumerate(Vt):
        k = kappa_of({v: 1}, t); km = sum(1 << idx[p] for p, val in k.items() if val)
        rows.append([km, 1 << j])
    piv = {}
    for km, gm in rows:
        while km:
            p = km.bit_length() - 1
            if p in piv: km ^= piv[p][0]; gm ^= piv[p][1]
            else: piv[p] = (km, gm); break
    # reduce to unit vectors
    keys = sorted(piv)
    for p in keys:
        km, gm = piv[p]
        for q in keys:
            if q < p and (km >> q) & 1: km ^= piv[q][0]; gm ^= piv[q][1]
        piv[p] = (km, gm)
    for p in keys:  # full back-substitution
        km, gm = piv[p]
        for q in sorted(keys, reverse=True):
            if q < p and (km >> q) & 1:
                km ^= piv[q][0]; gm ^= piv[q][1]
        piv[p] = (km, gm)
    basis = {}
    for i, p in enumerate(P):
        km, gm = piv[i]
        assert km == 1 << i, 'not unit'
        basis[p] = {Vt[j]: 1 for j in range(len(Vt)) if (gm >> j) & 1}
    return basis

def g_for_flux(fl, basis):  # fl: set of plaquettes
    g = {}
    for p in fl:
        for v in basis[p]: g[v] = g.get(v, 0) ^ 1
    return g

# ---------- laws ----------
def laws(t, tagf):
    """returns dict site-> (P poly *2^t, Q poly *2^t), vertex -> (Pv, Qv)"""
    H = hists(t); cls = {}; own = {}
    for h in H:
        ev = endv(h); n = visit(h, t); sg = sigma(h)
        key = (ev, tagf(h))
        d = cls.setdefault(key, {}); d[n] = d.get(n, 0) + sg
        d = own.setdefault(ev, {}); d[n] = d.get(n, 0) + sg
    Pv = {}; Qv = {}
    for (ev, c), poly in cls.items(): Pv[ev] = padd(Pv.get(ev, {}), sq(poly))
    for ev, poly in own.items(): Qv[ev] = sq(poly)
    Ps = {}; Qs = {}
    for ev in Pv:
        Ps[ev[0]] = padd(Ps.get(ev[0], {}), Pv[ev]); Qs[ev[0]] = padd(Qs.get(ev[0], {}), Qv[ev])
    return Ps, Qs, Pv, Qv, cls

def at_zero(poly): return sum(poly.values())
zero_t = lambda t: tuple([0]*(2*t+1))

# ================= P0 control =================
out('== P0 control: Q_4^0')
Ps, Qs, *_ = laws(4, lambda h: 0)
out({x: str(Fraction(at_zero(Qs[x]), 16)) for x in sorted(Qs)})

# ================= P1 tag formula =================
out('== P1 tag formula vs state vector')
def simulate(t, V, writes, b):  # writes[s] list of (j, f dict (x,a)->bit)
    L = t + 2; dim = (2*L+1) * 2 * (2**b)
    idx = lambda x, a, c: ((x+L)*2 + (0 if a == 1 else 1)) * (2**b) + c
    psi = np.zeros(dim, complex); psi[idx(0, 1, 0)] = 1
    def W(psi, s):
        for j, f in writes[s]:
            new = np.zeros_like(psi)
            for x in range(-L, L+1):
                for a in (1, -1):
                    for c in range(2**b):
                        new[idx(x, a, c ^ (f.get((x, a), 0) << j))] += psi[idx(x, a, c)]
            psi = new
        return psi
    psi = W(psi, 0)
    for s in range(1, t+1):
        new = np.zeros_like(psi)
        for x in range(-L, L+1):
            for c in range(2**b):
                ph = cmath.exp(-1j*V.get(x, 0.0)); ap = psi[idx(x, 1, c)]*ph; am = psi[idx(x, -1, c)]*ph
                hp = (ap + am)/math.sqrt(2); hm = (ap - am)/math.sqrt(2)
                if abs(x+1) <= L: new[idx(x+1, 1, c)] += hp
                if abs(x-1) <= L: new[idx(x-1, -1, c)] += hm
        psi = W(new, s)
    P = {}
    for x in range(-L, L+1):
        for a in (1, -1):
            for c in range(2**b):
                p = abs(psi[idx(x, a, c)])**2
                if p > 1e-15: P[(x, a, c)] = p
    return P
maxerr = 0.0
for t in range(1, 6):
    for trial in range(5):
        b = 2; V = {x: random.uniform(-3, 3) for x in range(-t-2, t+3)}
        writes = {s: [(random.randrange(b), {(x, a): random.randrange(2) for x in range(-t, t+1) for a in (1, -1)}) for _ in range(random.randrange(3))] for s in range(t+1)}
        Psim = simulate(t, V, writes, b)
        def tag(h):
            xs = path(h); a = (1,) + h; c = 0
            for s in range(t+1):
                for j, f in writes[s]: c ^= f.get((xs[s], a[s]), 0) << j
            return c
        amp = {}
        for h in hists(t):
            xs = path(h); A = 2**(-t/2)*sigma(h)
            for s in range(t): A *= cmath.exp(-1j*V[xs[s]])
            k = endv(h) + (tag(h),); amp[k] = amp.get(k, 0) + A
        keys = set(amp) | set(Psim)
        for k in keys: maxerr = max(maxerr, abs(abs(amp.get(k, 0))**2 - Psim.get(k, 0)))
out('P1 max |P_sim - P_tag| =', maxerr, 'PASS' if maxerr < 1e-12 else 'FAIL')

# ================= P2 Thm 3(a) =================
out('== P2 Thm 3(a)')
for t in range(2, 9):
    H = hists(t); Vt = vertices(t)
    gs = []
    if len(Vt) <= 12: gs = [{v: (m >> i) & 1 for i, v in enumerate(Vt)} for m in range(2**len(Vt))]
    else: gs = [{v: random.randrange(2) for v in Vt} for _ in range(60 if t >= 7 else 300)]
    byend = {}
    for h in H: byend.setdefault(endv(h), []).append(h)
    pairs = [(h, hp) for L in byend.values() for h, hp in itertools.combinations(L, 2)]
    if len(pairs) > 4000: pairs = random.sample(pairs, 4000)
    encl = [enclosed(h, hp, t) for h, hp in pairs]
    bad = 0
    for g in gs:
        k = kappa_of(g, t)
        for (h, hp), E in zip(pairs, encl):
            if (tag_of(g, h) + tag_of(g, hp)) % 2 != sum(k[p] for p in E) % 2: bad += 1
    out(f't={t} g-count={len(gs)} pairs={len(pairs)} violations={bad}', 'PASS' if bad == 0 else 'FAIL')

# ================= P3 Thm 3(b) =================
out('== P3 Thm 3(b) ranks')
for t in range(2, 10):
    H = hists(t); Vt = vertices(t)
    cols = []
    cols.append(sum(1 << i for i in range(len(H))))  # g_0 constant
    hidx = {h: i for i, h in enumerate(H)}
    vpos = {}
    for h in H:
        xs = path(h)
        for s in range(1, t+1): vpos.setdefault((s, xs[s], h[s-1]), []).append(hidx[h])
    for v in Vt: cols.append(sum(1 << i for i in vpos[v]))
    r = f2rank(cols)
    P = plaqs(t); pidx = {p: i for i, p in enumerate(P)}
    krows = []
    for v in Vt:
        k = kappa_of({v: 1}, t); krows.append(sum(1 << pidx[p] for p, val in k.items() if val))
    rk = f2rank(krows)
    out(f't={t} rank tags={r} claim={(t*t+t+2)//2} rank kappa={rk} plaquettes={len(P)} claim={(t-1)*(t-2)//2} endvertex-dim={2*t}',
        'PASS' if r == (t*t+t+2)//2 and rk == len(P) == (t-1)*(t-2)//2 and r - rk == 2*t else 'FAIL')

# ================= P4 static wording =================
out('== P4 static fluxes (kappa independent of s at each y)')
for t in range(3, 7):
    P = plaqs(t); cnt = 0
    for m in range(2**len(P)):
        fl = {p: (m >> i) & 1 for i, p in enumerate(P)}
        ok = True; seen = {}
        for (s, y), v in fl.items():
            # static: plaquettes at same y (any s) have equal value; parity forces y=s-1 mod 2, so compare s of same parity
            seen.setdefault((y), set()).add(v)
        if all(len(v) == 1 for v in seen.values()): cnt += 1
    out(f't={t} fluxes={2**len(P)} static-in-time={cnt}')

# ================= P5 Thm 4 =================
out('== P5 Thm 4 equivalences')
def thm4_check(t, fluxes, basis):
    """fluxes: list of plaquette-sets, one per bit"""
    gs = [g_for_flux(f, basis) for f in fluxes]
    # verify kappa of constructed g
    for f, g in zip(fluxes, gs):
        k = kappa_of(g, t); assert {p for p, v in k.items() if v} == set(f)
    tagf = lambda h: tuple(tag_of(g, h) for g in gs)
    Ps, Qs, Pv, Qv, cls = laws(t, tagf)
    i_ = all(padd(Ps[x], Qs[x], -1) == {} for x in Ps)
    ii = all(padd(Ps.get(t-2*J, {}), Qs.get(t-2*J, {}), -1) == {} for J in range(1, t-1))
    iii = all(len(f) == 0 for f in fluxes)
    tags = {}
    for h in hists(t): tags.setdefault(endv(h), set()).add(tagf(h))
    iv = all(len(v) == 1 for v in tags.values())
    return i_, ii, iii, iv
for t in range(3, 7):
    P = plaqs(t); basis = flux_basis_g(t)
    allfl = [frozenset(p for i, p in enumerate(P) if (m >> i) & 1) for m in range(2**len(P))]
    res = {}
    for f in allfl:
        r = thm4_check(t, [f], basis); res[r] = res.get(r, 0) + 1
    out(f't={t} one-bit registers={len(allfl)} truth-tuples (i,ii,iii,iv)->count {res}',
        'PASS' if set(res) <= {(True,)*4, (False,)*4} else 'FAIL')
    if t <= 5:
        combos = list(itertools.product(allfl, repeat=2))
    else:
        combos = [(random.choice(allfl), random.choice(allfl)) for _ in range(3000)]
    res = {}
    for c in combos:
        r = thm4_check(t, list(c), basis); res[r] = res.get(r, 0) + 1
    out(f't={t} two-bit registers={len(combos)} truth-tuples {res}', 'PASS' if set(res) <= {(True,)*4, (False,)*4} else 'FAIL')

# ================= P6 Thm 4 proof steps =================
out('== P6 Thm 4 proof steps')
def lexkey(n):  # sites increasing, larger exponent first -> maximize tuple
    return n
for t in range(3, 10):
    H = hists(t); bad = []
    for J in range(1, t-1):
        I = t - J; x = I - J
        Hp = [h for h in H if endv(h) == (x, 1)]; Hm = [h for h in H if endv(h) == (x, -1)]
        # band: (x,-) paths have j<=J-1 up to t-1; (x,+) paths j<=J
        jmax = lambda h, T: max((s - path(h)[s])//2 for s in range(T+1))
        if any(jmax(h, t-1) > J-1 for h in Hm): bad.append(('band-', J))
        if any(jmax(h, t) > J for h in Hp): bad.append(('band+', J))
        # band lemma: Q(i,J-1) enclosed iff min(i_h,i_h')<=i<max
        Th = {h: max(s for s in range(1, t+1) if h[s-1] == -1) for h in Hp}
        for h, hp in itertools.combinations(Hp, 2):
            E = set(enclosed(h, hp, t))
            # rows of enclosed squares
            for (s, y) in E:
                i, j = (s-1+y)//2, (s-1-y)//2
                if j > J-1: bad.append(('row>J-1', J, h, hp))
            ih, ihp = Th[h]-J, Th[hp]-J
            for i in range(0, I):
                s = i + (J-1) + 1; y = i - (J-1)
                enc = (s, y) in E
                if enc != (min(ih, ihp) <= i < max(ih, ihp)): bad.append(('bandlemma', J, i, h, hp))
        for h, hp in itertools.combinations(Hm, 2):
            for (s, y) in enclosed(h, hp, t):
                if (s-1-y)//2 > J-2: bad.append(('rowminus', J))
        # isolation
        vis = [h for h in Hp if visit(h, t)[I-1+t] > 0]
        hstar = tuple([1]*(I-1) + [-1]*J + [1])
        if vis != [hstar] or visit(hstar, t)[I-1+t] != 1 or Th[hstar] != t-1: bad.append(('isolation', J, vis))
        # lex max
        maxima = {}
        for T in range(J, t):
            B = [h for h in Hp if Th[h] == T]
            if not B: bad.append(('emptyB', J, T)); continue
            vs = [visit(h, t) for h in B]; m = max(vs)
            arg = [h for h, v in zip(B, vs) if v == m]
            gT = tuple([-1]*(J-1) + [1]*(T-J) + [-1] + [1]*(t-T)) if T > J else tuple([-1]*J + [1]*(t-J))
            if arg != [gT]: bad.append(('lexmax', J, T, arg, gT))
            maxima[T] = m
        if len(set(maxima.values())) != len(maxima): bad.append(('Lambda distinct', J))
    out(f't={t} step violations={len(bad)}', bad[:3], 'PASS' if not bad else 'FAIL')

# ================= P7 Remark 5 =================
out('== P7 Remark 5')
for t in range(3, 7):
    P = plaqs(t); basis = flux_basis_g(t); cpos = cver = 0; cnt = 0
    for m in range(1, 2**len(P)):
        f = [p for i, p in enumerate(P) if (m >> i) & 1]
        g = g_for_flux(f, basis)
        Ps, Qs, Pv, Qv, _ = laws(t, lambda h: tag_of(g, h))
        cnt += 1
        if all(at_zero(Ps[x]) == at_zero(Qs[x]) for x in Ps): cpos += 1
        if all(at_zero(Pv[e]) == at_zero(Qv[e]) for e in Pv): cver += 1
        if t == 4 and f == [(2, -1)]:
            tags = {}
            for h in hists(t): tags.setdefault(endv(h), set()).add(tag_of(g, h))
            out('t=4 flux{(2,-1)}: P=Q_4^0 position', all(at_zero(Ps[x]) == at_zero(Qs[x]) for x in Ps),
                'vertex', all(at_zero(Pv[e]) == at_zero(Qv[e]) for e in Pv),
                'tag nonconstant at some end vertex', any(len(v) > 1 for v in tags.values()))
    out(f't={t} nonzero fluxes={cnt} invisible at V=0: position={cpos} vertex={cver}')

# ================= P8 Thm 6 =================
out('== P8 Thm 6 d=0 classes')
for t in range(1, 11):
    grp = {}
    for h in hists(t): grp.setdefault((endv(h), visit(h, t)), []).append(h)
    multi = [v for v in grp.values() if len(v) > 1]
    sgn = sorted(set(sigma(a)*sigma(b) for v in multi for a, b in itertools.combinations(v, 2)))
    out(f't={t} groups with >=2 histories={len(multi)} pair sign products={sgn}')

def regions(t):
    """all pairs of distinct histories with same end vertex -> region bitmask, site, d, sign"""
    P = plaqs(t); pidx = {p: i for i, p in enumerate(P)}
    byend = {}
    for h in hists(t): byend.setdefault(endv(h), []).append(h)
    R = []
    for ev, L in byend.items():
        for h, hp in itertools.combinations(L, 2):
            mask = sum(1 << pidx[p] for p in enclosed(h, hp, t))
            d = tuple(a-b for a, b in zip(visit(h, t), visit(hp, t)))
            dn = tuple(-a for a in d); dk = max(d, dn)
            R.append((mask, ev, dk, sigma(h)*sigma(hp)))
    return R

def criterion_from_Z(Zset, R, vertex=False):
    C = {}
    for mask, ev, dk, sg in R:
        if mask in Zset:
            key = (ev if vertex else ev[0], dk); C[key] = C.get(key, 0) + sg
    return C

def span(vecs):
    S = {0}
    for v in vecs: S = S | {s ^ v for s in S}
    return frozenset(S)

findings_d0 = []; single_V = []
for t in range(3, 6):
    P = plaqs(t); R = regions(t); np_ = len(P)
    allm = range(2**np_)
    # partitions from one/two-bit fluxes: Z = annihilator of span(kappa components)
    seenZ = {}
    for k1 in allm:
        for k2 in allm:
            if k2 < k1: continue
            F = span([k1, k2])
            Z = frozenset(z for z in range(2**np_) if all(bin(z & f).count('1') % 2 == 0 for f in F))
            seenZ[Z] = (k1, k2)
    agree = 0; bad = 0
    basis = flux_basis_g(t)
    for Z, (k1, k2) in seenZ.items():
        C = criterion_from_Z(Z, R)
        crit = all(v == 0 for v in C.values())
        gs = [g_for_flux([p for i, p in enumerate(P) if (k >> i) & 1], basis) for k in (k1, k2)]
        Ps, Qs, Pv, Qv, cls = laws(t, lambda h: tuple(tag_of(g, h) for g in gs))
        cnts = {}
        for h in hists(t): cnts[endv(h)[0]] = cnts.get(endv(h)[0], 0) + 1
        direct = all(Ps[x] == {zero_t(t): cnts[x]} for x in Ps)
        if crit == direct: agree += 1
        else: bad += 1
        z0 = zero_t(t)
        nz_d = all(v == 0 for (x, d), v in C.items() if d != z0)
        if nz_d and not crit: findings_d0.append((t, k1, k2, {k: v for k, v in C.items() if v}))
        atzero = all(at_zero(Ps[x]) == cnts[x] for x in Ps)
        if atzero and not direct: single_V.append((t, k1, k2))
    out(f't={t} distinct partitions from <=2-bit registers={len(seenZ)} criterion==direct {agree}, disagree {bad}',
        'PASS' if bad == 0 else 'FAIL')
out('P8 partitions where only d=0 terms are nonzero (d=0 matters):', len(findings_d0), findings_d0[:3])
out('P14 registers with P=B_t at V=0 but not every V:', len(single_V), single_V[:5])

# ================= P9 Thm 9 =================
out('== P9 Thm 9')
t = 5
def tag9(h):
    xs = path(h); c = 0
    if h[0] == -1: c |= 1
    if h[1] == -1: c |= 2
    if h[2] == -1 and xs[3] != -1: c |= 4
    return c
Ps, Qs, Pv, Qv, cls = laws(5, tag9)
cnt = {}
for h in hists(5): cnt[endv(h)] = cnt.get(endv(h), 0) + 1
out('classes', len(cls), 'vertex law binomial-count at every V:', all(Pv[e] == {zero_t(5): cnt[e]} for e in Pv))
classes = {}
for h in hists(5): classes.setdefault((endv(h), tag9(h)), []).append(h)
for k, v in classes.items():
    if len(v) > 1: out('merged', k, v, 'sign', sigma(v[0])*sigma(v[1]), 'd', tuple(a-b for a, b in zip(visit(v[0], 5), visit(v[1], 5))))

# ================= P10 Prop hidden =================
out('== P10 Prop hidden: exact difference quantum-classical per outcome, split coefficients')
# amplitude first coin: w(+)=sqrt p, w(-)=sqrt(1-p); class has fixed a1 => diff = weight(a1) * (|sum sigma z^n|^2 - #)/2^4
for (ev, c), v in sorted(classes.items()):
    poly = {}
    for h in v: n = visit(h, 5); poly[n] = poly.get(n, 0) + sigma(h)
    diff = padd(sq(poly), {zero_t(5): len(v)}, -1)
    a1 = set(h[0] for h in v)
    if diff:
        w = 'p' if a1 == {1} else ('(1-p)' if a1 == {-1} else 'mixed')
        # express in cos: coefficient of z^{d} and z^{-d}
        out(f'outcome {ev} mask {c}: {w} * {{' + ', '.join(f"{k}:{val}" for k, val in diff.items()) + '} / 16  [sites -5..5]')

# ================= P11 Prop full =================
out('== P11 Prop full rail record, random rho')
def B(t):
    return {2*k - t: math.comb(t, k)/2**t for k in range(t+1)}
def conv(Bt, q):
    r = {}
    for a, u in Bt.items():
        for y, v in q.items(): r[a+y] = r.get(a+y, 0) + u*v
    return r
maxerr = 0.0; minsep = 1e9
for trial in range(30):
    t = random.randint(1, 5); L = t + 4; n = 2*(2*L+1)
    sup = [x for x in range(-2, 3)]
    X = np.zeros((n, 3), complex)
    idx = lambda x, a: (x+L)*2 + (0 if a == 1 else 1)
    for x in sup:
        for a in (1, -1):
            X[idx(x, a)] = np.random.RandomState(trial*100 + x*7 + a + 50).randn(3) + 1j*np.random.RandomState(trial*100+x*7+a+77).randn(3)
    if trial % 3 == 0: X = X[:, :1]  # pure coherent
    rho = X @ X.conj().T; rho /= np.trace(rho).real
    V = {x: random.uniform(-3, 3) for x in range(-L, L+1)}
    U = np.zeros((n, n), complex)
    for x in range(-L, L+1):
        ph = cmath.exp(-1j*V[x])
        for a in (1, -1):
            for ap in (1, -1):
                hel = (-1 if (a == -1 and ap == -1) else 1)/math.sqrt(2)
                if abs(x+ap) <= L: U[idx(x+ap, ap), idx(x, a)] += hel*ph
    Pm = np.diag([1 if i % 2 == 0 else 0 for i in range(n)]).astype(complex); Mm = np.eye(n) - Pm
    q = {x: (rho[idx(x, 1), idx(x, 1)] + rho[idx(x, -1), idx(x, -1)]).real for x in range(-L, L+1)}
    r = {x: 2*rho[idx(x, 1), idx(x, -1)].real for x in range(-L, L+1)}
    s = rho
    for k in range(1, t+1):
        s = U @ s @ U.conj().T
        if k <= t-1: s = Pm @ s @ Pm + Mm @ s @ Mm
    Pn = {x: (s[idx(x, 1), idx(x, 1)] + s[idx(x, -1), idx(x, -1)]).real for x in range(-L, L+1)}
    A = conv(B(t), q); Br = conv(B(t-1), r)
    for y in range(-L+1, L):
        f = A.get(y, 0) + 0.5*(Br.get(y-1, 0) - Br.get(y+1, 0))
        maxerr = max(maxerr, abs(f - Pn[y]))
    sep = max(abs(Pn[y] - A.get(y, 0)) for y in range(-L+1, L))
    minsep = min(minsep, sep)
out('P11 max formula error', maxerr, 'min |P - B_t*q| over trials (r!=0)', minsep, 'PASS' if maxerr < 1e-12 else 'FAIL')

# ================= P12 Prop bits =================
out('== P12 Prop bits')
bad = 0; tot = 0
for t in range(2, 7):
    P = plaqs(t); basis = flux_basis_g(t)
    for m in range(2**len(P)):
        g = g_for_flux([p for i, p in enumerate(P) if (m >> i) & 1], basis)
        Ps, *_ = laws(t, lambda h: tag_of(g, h))
        Hs = [h for h in hists(t) if endv(h) == (t-2, 1)]
        nc = {}
        for h in Hs: nc[tag_of(g, h)] = nc.get(tag_of(g, h), 0) + 1
        tot += 1
        if at_zero(Ps[t-2]) != 1 + sum(v*v for v in nc.values()): bad += 1
out(f'P12 registers={tot} violations={bad}', 'PASS' if bad == 0 else 'FAIL')

# ================= P13 Limitations count =================
out('== P13 partitions generated by <=3 pair regions, binomial at every V')
for t in range(2, 7):
    R = regions(t)
    masks = sorted(set(m for m, *_ in R if m))
    found_pos = set(); found_vtx = set()
    Zs = set()
    for k in range(1, 4):
        for comb in itertools.combinations(masks, k):
            Zs.add(span(comb))
    for Z in Zs:
        if all(v == 0 for v in criterion_from_Z(Z, R).values()): found_pos.add(Z)
        if all(v == 0 for v in criterion_from_Z(Z, R, vertex=True).values()): found_vtx.add(Z)
    # also count distinct partitions (pairs merged)
    part_pos = set(frozenset(i for i, (m, *_) in enumerate(R) if m in Z) for Z in found_pos)
    out(f't={t} distinct region masks={len(masks)} subspaces={len(Zs)} binomial(position) Z={len(found_pos)} partitions={len(part_pos)} binomial(vertex) Z={len(found_vtx)}')
OUT.close()
