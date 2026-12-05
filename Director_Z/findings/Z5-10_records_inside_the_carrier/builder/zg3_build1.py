#!/usr/bin/env python3
"""zg3_build1.py -- builder's program for ZG3 "Line with Register" (records part).

Command line:  python3 zg3_build1.py <result_file>     (no other arguments; seed fixed = 20261113)
The result file is opened with mode 'x' (refuses to overwrite).

Conventions. Vertex (x,a), a=+1 moves right. TICK = S H M_V (phase e^{-iV(x)}, then H=[[1,1],[1,-1]]/sqrt2
on (a=+1,a=-1), then shift). Exact part: amplitudes in Z[zeta_8] scaled by 2^{t/2}, line (no ring), V=0 or
V=pi x/4. Float part: ring of N=16 sites, at most 7 ticks (no wrap-around issue: both sides use the same ring),
tolerance 1e-12 = basis: double rounding 2.2e-16 times < 1e3 operations on unit vectors; the separation of
failing cases from this tolerance is reported, not assumed.
"count" from a start vertex = B_t (binomial on x0 + t - 2k). "square" = ideal word TICK^t.
TV = half the l1 distance of position weights.

PREDICATES (fixed before the first run). EXPECT says what I predicted; a predicate marked EXPECT FAIL is a
strengthening I expect to be false and is kept whatever happens.
 C0  control: from (0,+1), V=pi x/4, origin weight after TICK^8 is exactly 226/256.
 W4x exact: origin weight after TICK^4 REC TICK^4 from (0,+1), V=pi x/4, is exactly 118/256.
 P1a float, 200 random cases: word = random walker/memory ops (TICK_V, COPY, FLIP) with K in 1..4 record
     writes c_j ^= f_j(x,a,m) on distinct bits at random places, clean register. Hypothesis tested per case:
     bits distinct, each written exactly once, start register a basis string. Predicate: joint position weights
     equal those of (walker+memory) with non-selective reads {P_j,1-P_j} at the same places; max diff < 1e-12.
 P1b same cases, register started in a random basis string c0 (not clean): same predicate. EXPECT PASS.
 P1c same cases: joint distribution of (record string, site) equals the selective one, string xor c0. EXPECT PASS.
 P1d same cases, record bit 0 started in |+> = (|0>+|1>)/sqrt2: same predicate as P1a. EXPECT FAIL
     (prediction: equals instead the run with read number 0 deleted; that is tested as P1d2, EXPECT PASS).
 P1e same cases restricted to words containing COPY and FLIP: joint position weights equal those of the
     WALKER ALONE (memory operations deleted) with the reads (predicates evaluated at m=0). EXPECT FAIL.
 P1f cases with K>=2 where bits 0 and 1 are merged into one bit (written twice): equals two reads. EXPECT FAIL.
 P1g same cases, register classically correlated with the walker (mixture of two walker starts each with its
     own basis string): joint position weights equal the mixture of the read runs. EXPECT PASS.
 P2a exact, t=1..9, V in {0, pi x/4}: fresh bit records the rail [a=-1] after every tick 1..t; position
     weights = count B_t exactly.
 P2b exact: records only after ticks 2..t-1 (t-2 bits): = count exactly.
 P2c exact, V=0: omitting one single tick s in 2..t-1 from P2b gives a distribution different from the
     count, for every t in 3..9 and every s. (Also reported for V=pi x/4, no prediction.)
 P2d exact: predicate [x odd] recorded after every tick: position weights = square exactly (records nothing).
 P2e exact: predicate [x mod 4 in {2,3}] recorded after every tick: = count exactly.
 P2f exact: predicate [x=0] (REC on fresh bits) after every tick: report TV to square and to count; no prediction.
 P2g float, 100 random states on 5 sites, random V, t=1..6: rail read after every tick gives
     pi_t = B_t*q + [(B_{t-1}*r)(y-1) - (B_{t-1}*r)(y+1)]/2 (ZG2 B8 formula). EXPECT PASS.
 P2h same cases: SITE read after every tick gives the same formula. EXPECT FAIL (B8 restricts it to a vertex start).
 P2i exact, V in {0, pi x/4}, t=2..9, K=1: rail recorded once after tick s (1<=s<t): table of TV to square/count.
 P3a exact, t=1..10, V in {0, pi x/4}, from (0,+1): one reused bit, word (COPY after each TICK): position
     weights = square exactly; and at every joint vertex of nonzero amplitude m = [(t-x)/2 odd].
     TV to the count reported.
 P3b float, 100 random starts on 5 sites: (TICK COPY)^t position weights equal the square from the same
     start. EXPECT FAIL.  P3c: they equal the mixture of squares from the four parts of the start with
     x = j mod 4. EXPECT PASS.
"""
import sys, json, math
from fractions import Fraction as F
import numpy as np
SEED = 20261113

# ---------- exact part: Z[zeta_8] ----------
def zmul(a, k):
    k %= 8; a = list(a)
    for _ in range(k): a = [-a[3], a[0], a[1], a[2]]
    return tuple(a)
def zadd(a, b): return tuple(p+q for p, q in zip(a, b))
def zneg(a): return tuple(-p for p in a)
def nrm(a):  # |a|^2 = p + q sqrt2
    return (a[0]**2+a[1]**2+a[2]**2+a[3]**2, a[0]*a[1]+a[1]*a[2]+a[2]*a[3]-a[0]*a[3])
ZERO = (0, 0, 0, 0)
def tick(st, slope):  # slope: V = slope*pi*x/4
    out = {}
    for (x, a, reg), amp in st.items():
        amp = zmul(amp, -slope*x)
        for b in (1, -1):
            g = zneg(amp) if (a == -1 and b == -1) else amp
            k = (x+b, b, reg); out[k] = zadd(out.get(k, ZERO), g)
    return {k: v for k, v in out.items() if v != ZERO}
def write(st, j, f):  # reg[j] ^= f(x,a)
    out = {}
    for (x, a, reg), amp in st.items():
        r = list(reg); r[j] ^= int(f(x, a)); out[(x, a, tuple(r))] = amp
    return out
def posw(st, t):
    w = {}
    for (x, a, reg), amp in st.items():
        p, q = nrm(amp); o = w.get(x, (0, 0)); w[x] = (o[0]+p, o[1]+q)
    assert all(q == 0 for p, q in w.values()), "irrational position weight"
    return {x: F(p, 2**t) for x, (p, q) in w.items() if p}
def tv(u, v): return sum(abs(u.get(x, 0)-v.get(x, 0)) for x in set(u) | set(v))/2
def count(t): return {t-2*k: F(math.comb(t, k), 2**t) for k in range(t+1)}
def run_exact(t, slope, ticks_rec, f, reuse=False):
    nb = 1 if reuse else max(1, len(ticks_rec))
    st = {(0, 1, (0,)*nb): (1, 0, 0, 0)}; j = 0
    for s in range(1, t+1):
        st = tick(st, slope)
        if s in ticks_rec:
            st = write(st, 0 if reuse else j, f); j += 1
    return st
fr = lambda d: {str(k): str(v) for k, v in sorted(d.items())}

# ---------- float part ----------
N = 16
def idx(x, a, m): return ((x % N)*2 + (0 if a == 1 else 1))*2 + m
DS = N*4
def mat_tick(V):
    U = np.zeros((DS, DS), complex); h = 1/math.sqrt(2)
    for x in range(N):
        for a in (1, -1):
            for m in (0, 1):
                for b in (1, -1):
                    U[idx(x+b, b, m), idx(x, a, m)] = h*(-1 if (a == -1 and b == -1) else 1)*np.exp(-1j*V[x])
    return U
def mat_perm(fn):
    U = np.zeros((DS, DS))
    for x in range(N):
        for a in (1, -1):
            for m in (0, 1):
                U[idx(*fn(x, a, m)), idx(x, a, m)] = 1
    return U
COPY = mat_perm(lambda x, a, m: (x, a, m ^ (a == -1)))
FLIP = mat_perm(lambda x, a, m: (x, -a if m else a, m))
def pos_sys(rho):
    return np.real(np.diag(rho)).reshape(N, 4).sum(1)

def main():
    out = open(sys.argv[1], 'x')
    R = {"seed": SEED, "argv": sys.argv[1:], "numpy": np.__version__}
    rng = np.random.default_rng(SEED)
    # C0, W4x
    st = run_exact(8, 1, [], None); R["C0_origin_TICK8"] = str(posw(st, 8).get(0, 0))
    R["C0_pass"] = posw(st, 8).get(0, 0) == F(226, 256)
    st = run_exact(8, 1, [4], lambda x, a: x == 0); w = posw(st, 8).get(0, 0)
    R["W4x_origin"] = str(w); R["W4x_num_over_256"] = str(w*256); R["W4x_pass"] = w == F(118, 256)
    # ---- item 2 exact
    rail = lambda x, a: a == -1
    for name, f in (("P2a_rail_every_tick", rail), ("P2d_site_parity", lambda x, a: x % 2 == 1),
                    ("P2e_x_mod4_in_23", lambda x, a: x % 4 in (2, 3)), ("P2f_origin", lambda x, a: x == 0)):
        rows = []
        for slope in (0, 1):
            for t in range(1, 10):
                p = posw(run_exact(t, slope, list(range(1, t+1)), f), t)
                sq = posw(run_exact(t, slope, [], None), t)
                rows.append({"slope": slope, "t": t, "tv_count": str(tv(p, count(t))), "tv_square": str(tv(p, sq)),
                             "tv_square_count": str(tv(sq, count(t)))})
        R[name] = rows
    R["P2a_pass"] = all(r["tv_count"] == "0" for r in R["P2a_rail_every_tick"])
    R["P2d_pass"] = all(r["tv_square"] == "0" for r in R["P2d_site_parity"])
    R["P2e_pass"] = all(r["tv_count"] == "0" for r in R["P2e_x_mod4_in_23"])
    rows = []; ok = True
    for slope in (0, 1):
        for t in range(2, 10):
            p = posw(run_exact(t, slope, list(range(2, t)), rail), t); d = tv(p, count(t)); ok &= d == 0
            rows.append({"slope": slope, "t": t, "tv_count": str(d)})
    R["P2b_rows"] = rows; R["P2b_pass"] = ok
    rows = []; ok = True
    for slope in (0, 1):
        for t in range(3, 10):
            for s in range(2, t):
                p = posw(run_exact(t, slope, [u for u in range(2, t) if u != s], rail), t); d = tv(p, count(t))
                if slope == 0: ok &= d != 0
                rows.append({"slope": slope, "t": t, "omitted": s, "tv_count": str(d)})
    R["P2c_rows"] = rows; R["P2c_pass_V0"] = ok
    R["P2c_slope1_zero_cases"] = [(r["t"], r["omitted"]) for r in rows if r["slope"] == 1 and r["tv_count"] == "0"]
    rows = []
    for slope in (0, 1):
        for t in range(2, 10):
            sq = posw(run_exact(t, slope, [], None), t)
            for s in range(1, t):
                p = posw(run_exact(t, slope, [s], rail), t)
                rows.append({"slope": slope, "t": t, "s": s, "tv_square": str(tv(p, sq)), "tv_count": str(tv(p, count(t)))})
    R["P2i_rows"] = rows
    # ---- item 3 exact
    rows = []; ok = True; okm = True
    for slope in (0, 1):
        for t in range(1, 11):
            st = run_exact(t, slope, list(range(1, t+1)), rail, reuse=True)
            p = posw(st, t); sq = posw(run_exact(t, slope, [], None), t)
            okm &= all(reg[0] == ((t-x)//2) % 2 for (x, a, reg) in st)
            ok &= tv(p, sq) == 0
            rows.append({"slope": slope, "t": t, "tv_square": str(tv(p, sq)), "tv_count": str(tv(p, count(t))),
                         "weights": fr(p) if t in (8, 10) else None})
    R["P3a_rows"] = rows; R["P3a_pass_equals_square"] = ok; R["P3a_pass_m_function_of_x"] = okm
    # ---- item 1 float
    res = {k: [] for k in ("P1a", "P1b", "P1c", "P1d", "P1d2", "P1e", "P1f", "P1g")}
    qualify = 0; ncase = 200
    for case in range(ncase):
        V = rng.uniform(-math.pi, math.pi, N); T = mat_tick(V)
        K = int(rng.integers(1, 5)); L = int(rng.integers(K+1, 8))
        ops = []; nt = 0
        for i in range(L):
            c = rng.choice(["T", "T", "T", "C", "Fl"]); ops.append(str(c))
        places = sorted(rng.choice(np.arange(1, L), size=min(K, L-1), replace=False).tolist()); K = len(places)
        preds = [rng.integers(0, 2, DS).astype(float) for _ in range(K)]  # f_j(x,a,m), diagonal 0/1
        psi = np.zeros(DS, complex)
        for x in range(-2, 3):
            for a in (1, -1): psi[idx(x, a, 0)] = rng.normal()+1j*rng.normal()
        psi /= np.linalg.norm(psi)
        opm = {"T": T, "C": COPY, "Fl": FLIP}
        # hypothesis check
        bits = list(range(K)); hyp = len(set(bits)) == K
        qualify += hyp
        def joint(regstate, bitmap=None, drop=None):
            # state as array [DS, 2^K]; regstate: array 2^K
            bm = bitmap or list(range(K))
            J = np.outer(psi, regstate)
            for i, o in enumerate(ops):
                J = opm[o] @ J
                for j, pl in enumerate(places):
                    if pl == i+1:
                        b = bm[j]; f = preds[j]; J2 = J.copy()
                        for c in range(2**K):
                            J2[:, c] = (1-f)*J[:, c] + f*J[:, c ^ (1 << b)]
                        J = J2
            return J
        def reads(rho, skip=(), walker_only=False):
            for i, o in enumerate(ops):
                if walker_only and o != "T": pass
                else: rho = opm[o] @ rho @ opm[o].conj().T
                for j, pl in enumerate(places):
                    if pl == i+1 and j not in skip:
                        f = preds[j].copy()
                        if walker_only:  # evaluate at m=0
                            f = np.repeat(f.reshape(N*2, 2)[:, 0], 2)
                        rho = (f[:, None]*rho*f[None, :]) + ((1-f)[:, None]*rho*(1-f)[None, :])
            return rho
        rho0 = np.outer(psi, psi.conj())
        ref = pos_sys(reads(rho0))
        e0 = np.zeros(2**K); e0[0] = 1
        J = joint(e0); pj = (abs(J)**2).sum(1).reshape(N, 4).sum(1)
        res["P1a"].append(float(abs(pj-ref).max()))
        c0 = int(rng.integers(0, 2**K)); e = np.zeros(2**K); e[c0] = 1
        Jb = joint(e); pb = (abs(Jb)**2).sum(1).reshape(N, 4).sum(1)
        res["P1b"].append(float(abs(pb-ref).max()))
        # P1c selective
        worst = 0.0
        for c in range(2**K):
            v = psi.copy()
            for i, o in enumerate(ops):
                v = opm[o] @ v
                for j, pl in enumerate(places):
                    if pl == i+1:
                        v = (preds[j] if (c >> j) & 1 else 1-preds[j])*v
            sel = (abs(v)**2).reshape(N, 4).sum(1)
            got = (abs(Jb[:, c ^ c0])**2).reshape(N, 4).sum(1)
            worst = max(worst, float(abs(sel-got).max()))
        res["P1c"].append(worst)
        plus = np.zeros(2**K); plus[0] = plus[1] = 1/math.sqrt(2)
        Jd = joint(plus); pd = (abs(Jd)**2).sum(1).reshape(N, 4).sum(1)
        res["P1d"].append(float(abs(pd-ref).max()))
        res["P1d2"].append(float(abs(pd-pos_sys(reads(rho0, skip=(0,)))).max()))
        if "C" in ops and "Fl" in ops:
            res["P1e"].append(float(abs(pj-pos_sys(reads(rho0, walker_only=True))).max()))
        if K >= 2:
            Jf = joint(e0, bitmap=[0, 0]+list(range(2, K))); pf = (abs(Jf)**2).sum(1).reshape(N, 4).sum(1)
            res["P1f"].append(float(abs(pf-ref).max()))
        # P1g classical correlation
        psi2 = np.zeros(DS, complex)
        for x in range(-2, 3):
            for a in (1, -1): psi2[idx(x, a, 0)] = rng.normal()+1j*rng.normal()
        psi2 /= np.linalg.norm(psi2); c1 = int(rng.integers(0, 2**K)); e1 = np.zeros(2**K); e1[c1] = 1
        psi_keep = psi.copy(); psi[:] = psi2; Jg = joint(e1); psi[:] = psi_keep
        pg = 0.3*pb + 0.7*(abs(Jg)**2).sum(1).reshape(N, 4).sum(1)
        refg = pos_sys(reads(0.3*rho0 + 0.7*np.outer(psi2, psi2.conj())))
        res["P1g"].append(float(abs(pg-refg).max()))
    R["P1_cases"] = ncase; R["P1_hypothesis_qualifying"] = int(qualify)
    for k, v in res.items():
        R[k] = {"n": len(v), "max": max(v), "min": min(v), "n_below_1e-12": sum(x < 1e-12 for x in v),
                "smallest_above_1e-12": min([x for x in v if x >= 1e-12], default=None)}
    # ---- P2g, P2h, P3b, P3c float (walker with m as idle or COPY)
    g = {k: [] for k in ("P2g", "P2h", "P3b", "P3c")}
    for case in range(100):
        V = rng.uniform(-math.pi, math.pi, N); T = mat_tick(V)
        psi = np.zeros(DS, complex)
        for x in range(-2, 3):
            for a in (1, -1): psi[idx(x, a, 0)] = rng.normal()+1j*rng.normal()
        psi /= np.linalg.norm(psi); rho0 = np.outer(psi, psi.conj())
        q = pos_sys(rho0)
        r = np.array([2*np.real(rho0[idx(x, 1, 0), idx(x, -1, 0)]) for x in range(N)])
        B1 = lambda u: (np.roll(u, 1)+np.roll(u, -1))/2
        railp = [np.array([1.0 if ((i//2) % 2 == (0 if a == 1 else 1)) else 0.0 for i in range(DS)]) for a in (1, -1)]
        sitep = [np.array([1.0 if i//4 == x else 0.0 for i in range(DS)]) for x in range(N)]
        rr, rs = rho0, rho0; form = None
        vj = np.zeros((DS,), complex); vj[:] = psi
        parts = [np.where(np.array([(((i//4)+2) % N - 2) % 4 == j for i in range(DS)]), psi, 0) for j in range(4)]
        vsq = psi.copy()
        for t in range(1, 7):
            rr = T @ rr @ T.conj().T; rr = sum(p[:, None]*rr*p[None, :] for p in railp)
            rs = T @ rs @ T.conj().T; rs = sum(p[:, None]*rs*p[None, :] for p in sitep)
            form = (B1(q) + (np.roll(r, 1)-np.roll(r, -1))/2) if t == 1 else B1(form)
            g["P2g"].append(float(abs(pos_sys(rr)-form).max()))
            g["P2h"].append(float(abs(pos_sys(rs)-form).max()))
            vj = COPY @ (T @ vj); vsq = T @ vsq; parts = [T @ p for p in parts]
            pj = (abs(vj)**2).reshape(N, 4).sum(1)
            g["P3b"].append(float(abs(pj-(abs(vsq)**2).reshape(N, 4).sum(1)).max()))
            g["P3c"].append(float(abs(pj-sum((abs(p)**2).reshape(N, 4).sum(1) for p in parts)).max()))
    for k, v in g.items():
        R[k] = {"n": len(v), "max": max(v), "n_below_1e-12": sum(x < 1e-12 for x in v),
                "smallest_above_1e-12": min([x for x in v if x >= 1e-12], default=None)}
    json.dump(R, out, indent=1, sort_keys=True); out.write("\n"); out.close()
    for k in sorted(R):
        if not k.endswith("rows") and not isinstance(R[k], list): print(k, R[k])
main()
