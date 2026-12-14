"""ZG1 Stepped Line, challenger 2 program (own code). Command: python3 zg1_chal2.py 20261205
argv[1] = seed (int). Result: results_zg1_chal2_seed<seed>.json, opened with mode 'x' (never overwritten).
Tolerance TOL=1e-9. Basis: all quantities are sums of at most 2^16 terms of size <=1 in doubles (eps 2.2e-16),
so rounding is below 1e-11; exact claims (6/16 etc.) are done in integer arithmetic in Z[zeta_8] instead.
Convention: index (x,a), a=+1 first. Site window [-L,L], L=24; starts lie in [-1,3], t<=16, so no boundary is touched.
Position weight at x = weight(x,+1)+weight(x,-1). TV = half the L1 distance of position distributions.

PREDICATES (fixed before the first run; expected outcome from hand analysis in brackets; failures are kept):
P0  control: theta=pi/2, start (0,+1), t=2: site 0 weight square = 1/2 and count = 1/2.
P1  Prop 1: by explicit enumeration of all 2^t histories, t<=10, theta in {0, 2pi/8, 1.0}, both rails:
    A_t(v) = 2^{t/2}<v|W^t|v0> and sum_v w_t(v) = 1.
P1b C1 remark: rails added before squaring gives total 3/2 at t=2, theta=0.
P2  Prop 2: enumeration t=1..12, a0=+-1, x0 in {0,3}: N_t(x,b) = C(t-1,(t-1+x-b-x0)/2) (0 if not integer in range),
    and position count = C(t,(t+x-x0)/2). t=1 separately: N_1 = 1 exactly at (x0+b,b).
P3a Prop 3: p=1, single-vertex starts (x0 in {0,3}, both rails), theta in THETAS, t<=16: vertex weights == c_t.
P3b p=1, vertex-diagonal mixed starts (20 random): == count evolved from the initial vertex distribution.
P3c C6/S2 as worded ("p = 1 always is the count"): start (|0,+>+|0,->)/sqrt2, position weights at t=1..16 ==
    convolution of initial position distribution with binomial.  [expect FAIL]
P3d same, start (|0,+>+i|0,->)/sqrt2. [expect hold]
P3e same, start (|0,+>+|2,->)/sqrt2. [expect hold]
P3f 200 random starts (100 pure, 100 mixed, support sites -1..3). Hypothesis tested per instance:
    H = "Re rho0((x,+),(x,-)) = 0 at every site" (|.|<1e-12). Half the instances are built to satisfy H.
    Predicate: (p=1 equals count from diag rho0 at all t<=8)  <=>  H. Report counts qualifying.
P3g site-only read after every tick, single-vertex starts: == count, for (1) THETAS linear fields,
    (2) 20 random nonlinear fields e^{-iV(x)}, (3) 20 random per-site unitary "phase-only" coins [[1,e^{ia}],[e^{ib},-e^{i(a+b)}]]/sqrt2
    times random site phases. t<=16. [expect hold: proved by hand]
P3h site-only read, start (|0,+>+|2,->)/sqrt2, THETAS: == count. [expect FAIL when cos 2theta != 0];
    recorded with it: vertex read from the same start (expect == count), and weight of (2,+) at t=2 against (1-cos2theta)/4.
P3i complete record in another rail basis (read basis = eigenvectors of Hadamard at each site), p=1, start = site 0 with
    first basis vector, theta=0 and 2pi/8: == count binomial. [expect FAIL]
P4i (a) chi(+1)=+1: step unitary iff chi(-1)=-1, and then equals W_theta'. (b) chi(+1)=-1,chi(-1)=+1 gives -W (unitary).
    (c) FORM S3 "norm-preserving assignments of phases ... are exactly those with the sign of h kept and the slope arbitrary":
    test whether coin phases [[1,i],[i,1]] (no sign) and field e^{-iV(x)} nonlinear are unitary. [expect unitary => "exactly" FAILS]
P4ii W_{theta+pi} = W_theta G, G W = -W G; position weights equal for theta and theta+pi for 50 random complex pure and
    50 random mixed starts, t<=16.
P4iii K W_theta K = W_{-theta}; position weights equal for theta and -theta for 50 random REAL starts.
    Necessity: (n1) start (|0,+>+i|1,+>)/sqrt2 (not a phase times a real vector): equal? [expect equal => "needs real" FAILS]
    (n2) start (|0,+>+i|0,->)/sqrt2: equal? (n3) 50 random complex starts: how many differ.
P5  OVERVIEW/C4 numbers, exact in Z[zeta_8], theta=2pi/8, start (0,+1): vertex weights == count at t=1,2,3;
    t=4 site -2: 6/16 vs 4/16, TV 1/8; t=8 site 0: 226/256 vs 70/256. Same from (0,-1) (reported).
P5b first tick at which square and count position weights differ, start (0,+1), for theta in THETAS (reported; "fourth tick" is
    expected only when cos 2theta = 0).
P5c theta = pi: square position weights from (0,+1) equal those of theta=0 (a nonzero force with no response under the square).
P6  C6 numbers theta=2pi/8, t=8, start (0,+1): TV to count 0.609 (p=0), 0.360 (p=0.1), 0 (p=1); origin 0.883, 0.633, 0.273
    (to 3 decimals); TV nonincreasing on p = 0,0.01,...,1.
P7  Monotonicity elsewhere: for theta in SCAN (2pi n/m, m<=12, plus irrationals), t=1..16, start (0,+1), p=0,0.02,...,1:
    TV(p) to count nonincreasing (increase > TOL is a violation) and TV(p) <= TV(0)+TOL ("lies in between"). [unknown]
P8  A9: A=Pr(X3=+1)=(3+2cos2theta)/8, B=Pr(X4=+2)=(1+(1+2cos2theta)^2)/16 at 25 fields.
P9  identifiability of p: list (theta in SCAN, t>=4) where TV(square,count) < TOL (p not identifiable there). [unknown]
P10 mean position t=0..16 at theta=2pi/8 and 2pi/32 from (0,+1) (reported, for "drift, turn round and come back").
"""
import sys, json, itertools, math
import numpy as np
seed = int(sys.argv[1]); rng = np.random.default_rng(seed)
OUT = f"results_zg1_chal2_seed{seed}.json"
fout = open(OUT, "x")
TOL = 1e-9; L = 24; NS = 2*L+1; D = 2*NS
def idx(x, a): return 2*(x+L) + (0 if a == 1 else 1)
Hc = np.array([[1, 1], [1, -1]], dtype=complex)  # rows b=+1,-1 cols a=+1,-1 (unnormalised h)
def build(phase, coin=None):
    W = np.zeros((D, D), dtype=complex)
    for x in range(-L, L+1):
        C = Hc if coin is None else coin(x)
        for ai, a in enumerate((1, -1)):
            for bi, b in enumerate((1, -1)):
                if -L <= x+b <= L:
                    W[idx(x+b, b), idx(x, a)] = C[bi, ai]*phase(x)/math.sqrt(2)
    return W
def Wth(th): return build(lambda x: np.exp(-1j*th*x))
INNER = [idx(x, a) for x in range(-L+1, L) for a in (1, -1)]
def is_unitary_inner(W):
    # columns of interior vertices are orthonormal, and rows of interior vertices are orthonormal
    c = W[:, INNER]; r = W[INNER, :]
    return bool(np.allclose(c.conj().T@c, np.eye(len(INNER)), atol=1e-12) and np.allclose(r@r.conj().T, np.eye(len(INNER)), atol=1e-12))
Pm_ = (np.abs(Wth(0.0))**2)  # count's stochastic matrix (1/2 on each arc)
def pos(d): return d.reshape(NS, 2).sum(axis=1).real
def tv(a, b): return 0.5*float(np.abs(a-b).sum())
SITEMASK = np.kron(np.eye(NS), np.ones((2, 2)))
def tick(rho, W, p, mode="vertex", R=None):
    r = W@rho@W.conj().T
    if p == 0: return r
    if mode == "vertex": d = np.diag(np.diag(r))
    elif mode == "site": d = r*SITEMASK
    else:
        rr = R.conj().T@r@R; d = R@np.diag(np.diag(rr))@R.conj().T
    return (1-p)*r + p*d
def pure(vec):
    v = np.zeros(D, dtype=complex)
    for (x, a), c in vec.items(): v[idx(x, a)] = c
    v /= np.linalg.norm(v); return np.outer(v, v.conj())
def binom_pos(t, x0=0):
    d = np.zeros(NS)
    for k in range(t+1): d[x0 + 2*k - t + L] = math.comb(t, k)/2**t
    return d
def count_from(d0, t):
    d = d0.copy()
    for _ in range(t): d = Pm_@d
    return d
THETAS = [0.0, 2*math.pi/8, math.pi/2, math.pi, 1.0, 2*math.pi/((1+5**0.5)/2), 2*math.pi/5, 0.3]
res = {"command": "python3 " + " ".join(sys.argv), "seed": seed, "TOL": TOL, "predicates": {}}
def rec(name, ok, **kw):
    res["predicates"][name] = {"holds": (None if ok is None else bool(ok)), **kw}
    print(name, "HOLDS" if ok else ("REPORTED" if ok is None else "FAILED"), json.dumps(kw)[:600])

# P0
W = Wth(math.pi/2); rho = pure({(0, 1): 1})
for _ in range(2): rho = tick(rho, W, 0)
sq0 = pos(np.diag(rho))[L]; c0 = pos(count_from(np.diag(pure({(0, 1): 1})).real, 2))[L]
rec("P0", abs(sq0-.5) < TOL and abs(c0-.5) < TOL, square=sq0, count=c0)

# enumeration
def enum(th, x0, a0, t):
    A = {}; N = {}
    for mv in itertools.product((1, -1), repeat=t):
        x, a, g = x0, a0, 1+0j
        for b in mv:
            g *= (-1 if (a == -1 and b == -1) else 1)*np.exp(-1j*th*x); x += b; a = b
        A[(x, a)] = A.get((x, a), 0)+g; N[(x, a)] = N.get((x, a), 0)+1
    return A, N
ok = True; worst = 0; n = 0
for th in (0.0, 2*math.pi/8, 1.0):
    W = Wth(th)
    for a0 in (1, -1):
        v = np.zeros(D, dtype=complex); v[idx(0, a0)] = 1
        for t in range(1, 11):
            v = W@v; A, N = enum(th, 0, a0, t); n += 1
            full = np.zeros(D, dtype=complex)
            for k, g in A.items(): full[idx(*k)] = g
            e = np.abs(full - 2**(t/2)*v).max(); s = abs(sum(abs(g)**2 for g in A.values())/2**t - 1)
            worst = max(worst, e, s); ok &= e < TOL and s < TOL
rec("P1", ok, instances=n, worst_error=worst)
A, N = enum(0.0, 0, 1, 2); tot = sum(abs(sum(g for (x, a), g in A.items() if x == y))**2 for y in set(x for x, a in A))/4
rec("P1b", abs(tot-1.5) < TOL, total=tot)
# P2
ok = True; n = 0; bad = []
for t in range(1, 13):
    for a0 in (1, -1):
        for x0 in (0, 3):
            A, N = enum(0.0, x0, a0, t); n += 1
            for x in range(x0-t-2, x0+t+3):
                for b in (1, -1):
                    num = t-1+x-b-x0; f = math.comb(t-1, num//2) if (num % 2 == 0 and 0 <= num//2 <= t-1) else 0
                    if f != N.get((x, b), 0): ok = False; bad.append((t, a0, x0, x, b))
                num = t+x-x0; f = math.comb(t, num//2) if (num % 2 == 0 and 0 <= num//2 <= t) else 0
                if f != N.get((x, 1), 0)+N.get((x, -1), 0): ok = False; bad.append(("pos", t, a0, x0, x))
A, N = enum(0.0, 0, -1, 1)
rec("P2", ok, instances=n, bad=bad[:5], t1=str(sorted(N.items())))
# P3a
ok = True; n = 0; worst = 0
for th in THETAS:
    W = Wth(th)
    for x0 in (0, 3):
        for a0 in (1, -1):
            rho = pure({(x0, a0): 1}); d0 = np.diag(rho).real.copy(); n += 1
            for t in range(1, 17):
                rho = tick(rho, W, 1.0); e = np.abs(np.diag(rho).real-count_from(d0, t)).max(); worst = max(worst, e)
ok = worst < TOL
rec("P3a", ok, instances=n, worst=worst)
# P3b
worst = 0
for i in range(20):
    d0 = np.zeros(D); ii = [idx(x, a) for x in range(-1, 4) for a in (1, -1)]; w = rng.random(len(ii)); d0[ii] = w/w.sum()
    rho = np.diag(d0).astype(complex); W = Wth(THETAS[i % len(THETAS)])
    for t in range(1, 17):
        rho = tick(rho, W, 1.0); worst = max(worst, np.abs(np.diag(rho).real-count_from(d0, t)).max())
rec("P3b", worst < TOL, instances=20, worst=worst)
# P3c,d,e
def conv_test(vec, mode="vertex", thetas=THETAS, T=16):
    out = []
    for th in thetas:
        W = Wth(th); rho = pure(vec); p0 = pos(np.diag(rho)); d0 = np.diag(rho).real.copy(); worst = 0; first = None
        for t in range(1, T+1):
            rho = tick(rho, W, 1.0, mode)
            conv = pos(count_from(d0, t))  # count is linear: convolution of initial position dist with binomial
            e = tv(pos(np.diag(rho)), conv)
            if e > TOL and first is None: first = t
            worst = max(worst, e)
        out.append({"theta": th, "max_TV_to_count": worst, "first_tick_differs": first})
    return out
for nm, vec in (("P3c", {(0, 1): 1, (0, -1): 1}), ("P3d", {(0, 1): 1, (0, -1): 1j}), ("P3e", {(0, 1): 1, (2, -1): 1})):
    o = conv_test(vec); rec(nm, all(r["max_TV_to_count"] < TOL for r in o), per_theta=o)
# detail for P3c at theta=0: position distribution at t=1
W = Wth(0.0); rho = tick(pure({(0, 1): 1, (0, -1): 1}), W, 1.0); pp = pos(np.diag(rho))
res["P3c_detail_t1_theta0"] = {"site+1": pp[L+1], "site-1": pp[L-1], "count": [0.5, 0.5]}
# P3f
def rand_state(kind, satisfyH):
    sites = range(-1, 4)
    if kind == "pure":
        v = np.zeros(D, dtype=complex)
        for x in sites:
            if satisfyH:
                r1, r2 = rng.normal(size=2); ph = np.exp(1j*rng.uniform(0, 2*math.pi))
                v[idx(x, 1)] = r1*ph; v[idx(x, -1)] = 1j*r2*ph*rng.choice([1, -1])
            else:
                v[idx(x, 1)], v[idx(x, -1)] = rng.normal(size=2)+1j*rng.normal(size=2)
        v /= np.linalg.norm(v); return np.outer(v, v.conj())
    r = sum(rand_state("pure", satisfyH) for _ in range(3))/3
    return r
nq = 0; nagree = 0; ntot = 0; eq_and_H = 0; eq_notH = 0; neq_H = 0; neq_notH = 0
for kind in ("pure", "mixed"):
    for i in range(100):
        rho = rand_state(kind, i % 2 == 0); ntot += 1
        Hh = all(abs(rho[idx(x, 1), idx(x, -1)].real) < 1e-12 for x in range(-L, L+1)); nq += Hh
        d0 = np.diag(rho).real.copy(); W = Wth(THETAS[i % len(THETAS)]); worst = 0
        for t in range(1, 9):
            rho = tick(rho, W, 1.0); worst = max(worst, np.abs(np.diag(rho).real-count_from(d0, t)).max())
        eq = worst < TOL
        eq_and_H += eq and Hh; eq_notH += eq and not Hh; neq_H += (not eq) and Hh; neq_notH += (not eq) and not Hh
rec("P3f", eq_notH == 0 and neq_H == 0, instances=ntot, satisfy_H=int(nq), equal_and_H=int(eq_and_H), equal_notH=int(eq_notH), notequal_H=int(neq_H), notequal_notH=int(neq_notH))
# P3g
worst = 0; n = 0
def site_run(W, T=16):
    global worst, n
    for x0, a0 in ((0, 1), (0, -1), (3, 1), (3, -1)):
        rho = pure({(x0, a0): 1}); d0 = np.diag(rho).real.copy(); n += 1
        for t in range(1, T+1):
            rho = tick(rho, W, 1.0, "site"); worst = max(worst, np.abs(np.diag(rho).real-count_from(d0, t)).max())
            off = rho-np.diag(np.diag(rho)); worst = max(worst, np.abs(off).max())
for th in THETAS: site_run(Wth(th))
w1 = worst; n1 = n
for i in range(20):
    V = rng.uniform(0, 2*math.pi, size=NS); site_run(build(lambda x: np.exp(-1j*V[x+L])))
for i in range(20):
    V = rng.uniform(0, 2*math.pi, size=NS); al = rng.uniform(0, 2*math.pi, size=NS); be = rng.uniform(0, 2*math.pi, size=NS)
    Wg = build(lambda x: np.exp(-1j*V[x+L]), lambda x: np.array([[1, np.exp(1j*al[x+L])], [np.exp(1j*be[x+L]), -np.exp(1j*(al[x+L]+be[x+L]))]]))
    assert is_unitary_inner(Wg); site_run(Wg)
rec("P3g", worst < TOL, instances=n, linear_instances=n1, worst_linear=w1, worst_all=worst)
# P3h
o_site = conv_test({(0, 1): 1, (2, -1): 1}, "site"); o_vert = conv_test({(0, 1): 1, (2, -1): 1}, "vertex")
det = []
for th in THETAS:
    W = Wth(th); rho = pure({(0, 1): 1, (2, -1): 1})
    for _ in range(2): rho = tick(rho, W, 1.0, "site")
    det.append({"theta": th, "w(2,+)_t2": rho[idx(2, 1), idx(2, 1)].real, "(1-cos2theta)/4": (1-math.cos(2*th))/4, "count": 0.25})
rec("P3h", all(r["max_TV_to_count"] < TOL for r in o_site), site_read=o_site, vertex_read_same_start_max=max(r["max_TV_to_count"] for r in o_vert), detail=det)
# P3i
ev, U = np.linalg.eigh(np.array([[1, 1], [1, -1]])/math.sqrt(2)); R = np.kron(np.eye(NS), U)
o = []
for th in (0.0, 2*math.pi/8):
    W = Wth(th); v = np.zeros(D, dtype=complex); v[idx(0, 1)] = U[0, 0]; v[idx(0, -1)] = U[1, 0]; rho = np.outer(v, v.conj())
    for t in range(1, 9):
        rho = tick(rho, W, 1.0, "rot", R)
        if t in (1, 4, 8): o.append({"theta": th, "t": t, "TV_to_binomial": tv(pos(np.diag(rho)), binom_pos(t)), "origin": pos(np.diag(rho))[L], "trace": float(np.trace(rho).real)})
rec("P3i", all(r["TV_to_binomial"] < TOL for r in o), detail=o)
# P4i
o = {}
for thp in (0.7, 2*math.pi/8):
    for c1, cm in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        Wc = build(lambda x: np.exp(-1j*thp*x), lambda x: np.array([[c1, c1], [c1, cm]], dtype=complex))
        o[f"theta'={thp:.4f} chi(+1)={c1} chi(-1)={cm}"] = {"unitary": is_unitary_inner(Wc), "equals_W": bool(np.allclose(Wc, Wth(thp))), "equals_minus_W": bool(np.allclose(Wc, -Wth(thp)))}
okA = all((v["unitary"] == ("chi(-1)=-1" in k)) and (not v["unitary"] or v["equals_W"]) for k, v in o.items() if "chi(+1)=1" in k)
okB = all(v["unitary"] and v["equals_minus_W"] for k, v in o.items() if "chi(+1)=-1 chi(-1)=1" in k)
rec("P4i_ab", okA and okB, detail=o)
Wi = build(lambda x: 1.0, lambda x: np.array([[1, 1j], [1j, 1]])); V = rng.uniform(0, 2*math.pi, size=NS); Wn = build(lambda x: np.exp(-1j*V[x+L]))
uni = [is_unitary_inner(Wi), is_unitary_inner(Wn)]
rec("P4i_c_S3_exactly", not any(uni), coin_1_i_i_1_unitary=uni[0], nonlinear_field_unitary=uni[1], note="predicate = 'no norm-preserving phase assignment outside sign-of-h-kept + linear slope'")
# P4ii
G = np.diag([(-1.0)**(x) for x in range(-L, L+1) for a in (1, -1)])
def rand_start(real=False, mixed=False):
    def one():
        v = np.zeros(D, dtype=complex)
        for x in range(-1, 4):
            for a in (1, -1): v[idx(x, a)] = rng.normal() + (0 if real else 1j*rng.normal())
        v /= np.linalg.norm(v); return np.outer(v, v.conj())
    return sum(one() for _ in range(3))/3 if mixed else one()
def cmp_fields(th1, th2, rho0, T=16, p=0.0):
    W1, W2 = Wth(th1), Wth(th2); r1 = rho0.copy(); r2 = rho0.copy(); worst = 0
    for t in range(T):
        r1 = tick(r1, W1, p); r2 = tick(r2, W2, p); worst = max(worst, tv(pos(np.diag(r1)), pos(np.diag(r2))))
    return worst
ident = []
for th in (0.3, 2*math.pi/8, 1.0):
    W1 = Wth(th); W2 = Wth(th+math.pi)
    # identities checked on interior columns (boundary columns are truncated)
    ident.append(bool(np.allclose((W2-W1@G)[:, INNER], 0, atol=1e-12) and np.allclose((G@W1+W1@G)[:, INNER], 0, atol=1e-12)))
worst = 0
for i in range(100):
    worst = max(worst, cmp_fields(THETAS[i % 8], THETAS[i % 8]+math.pi, rand_start(mixed=i >= 50), p=(0.0 if i % 2 else 0.3)))
rec("P4ii", all(ident) and worst < TOL, identities=ident, instances=100, worst_TV=worst)
# P4iii
ident = []
for th in (0.3, 2*math.pi/8, 1.0): ident.append(bool(np.allclose(Wth(th).conj(), Wth(-th))))
worst = 0
for i in range(50): worst = max(worst, cmp_fields(THETAS[i % 8], -THETAS[i % 8], rand_start(real=True)))
rec("P4iii_real", all(ident) and worst < TOL, identities=ident, instances=50, worst_TV=worst)
n1 = max(cmp_fields(th, -th, pure({(0, 1): 1, (1, 1): 1j})) for th in THETAS)
n2 = {f"{th:.4f}": cmp_fields(th, -th, pure({(0, 1): 1, (0, -1): 1j})) for th in THETAS}
n3 = [cmp_fields(THETAS[i % 8], -THETAS[i % 8], rand_start()) for i in range(50)]
n3q = [(THETAS[i % 8] % math.pi) > 1e-9 and abs(THETAS[i % 8] % math.pi - math.pi/2) > 1e-9 for i in range(50)]
rec("P4iii_necessity_of_real", n1 > TOL, note="predicate = 'the complex start (|0,+>+i|1,+>)/sqrt2 gives different weights for theta and -theta' (i.e. real is needed)",
    n1_maxTV=n1, n2_maxTV_start_0plus_i0minus=n2, n3_random_complex_differ=int(sum(e > TOL for e in n3)), n3_instances=50,
    n3_instances_with_theta_not_multiple_of_pi_over_2=int(sum(n3q)), n3_differ_among_those=int(sum(e > TOL for e, q in zip(n3, n3q) if q)))
# P5 exact in Z[zeta8], zeta = e^{-i pi/4}
def exact(a0, T):
    amp = {(0, a0): (1, 0, 0, 0)}; out = {}
    for t in range(1, T+1):
        new = {}
        for (x, a), c in amp.items():
            k = x % 8; c2 = list(c)
            for _ in range(k): c2 = [-c2[3], c2[0], c2[1], c2[2]]
            for b in (1, -1):
                s = -1 if (a == -1 and b == -1) else 1; o = new.get((x+b, b), (0, 0, 0, 0)); new[(x+b, b)] = tuple(o[j]+s*c2[j] for j in range(4))
        amp = new
        vw = {v: (sum(q*q for q in c), c[0]*c[1]+c[1]*c[2]+c[2]*c[3]-c[0]*c[3]) for v, c in amp.items()}  # |A|^2 = R + sqrt2*I
        out[t] = vw
    return out
p5 = {}; ok = True
for a0 in (1, -1):
    ex = exact(a0, 8); d = {}
    for t in range(1, 9):
        A_, N = enum(0.0, 0, a0, t)
        vert_equal = all(vw == (N[v]*2**0 * 1 * N[v] if False else vw[0], 0) and vw[0] == N[v]*1 * (2**t)//(2**t) * 1 * 1 and True for v, vw in ex[t].items()) if False else all(vw[1] == 0 and vw[0] == N[v] for v, vw in ex[t].items())
        sites = sorted(set(x for x, a in ex[t]))
        sq = {x: (sum(vw[0] for (y, a), vw in ex[t].items() if y == x), sum(vw[1] for (y, a), vw in ex[t].items() if y == x)) for x in sites}
        cn = {x: sum(nn for (y, a), nn in N.items() if y == x) for x in sites}
        irr = any(sq[x][1] != 0 for x in sites)
        tvnum = sum(abs(sq[x][0]-cn[x]) for x in sites)  # TV = tvnum / 2^(t+1) when irr is False
        d[t] = {"vertex_weights_equal_count": bool(vert_equal), "square_num": {str(x): sq[x][0] for x in sites}, "count_num": {str(x): cn[x] for x in sites}, "den": 2**t, "sqrt2_parts_nonzero": irr, "TV_num_over_2^(t+1)": tvnum}
    p5[f"start(0,{a0})"] = d
d = p5["start(0,1)"]
ok = d[1]["vertex_weights_equal_count"] and d[2]["vertex_weights_equal_count"] and d[3]["vertex_weights_equal_count"] and d[4]["square_num"]["-2"] == 6 and d[4]["count_num"]["-2"] == 4 and d[4]["TV_num_over_2^(t+1)"] == 4 and d[8]["square_num"]["0"] == 226 and d[8]["count_num"]["0"] == 70 and not d[4]["sqrt2_parts_nonzero"] and not d[8]["sqrt2_parts_nonzero"]
rec("P5", ok, t4=d[4], t8=d[8], minus_start_t3=p5["start(0,-1)"][3], minus_start_t4=p5["start(0,-1)"][4], minus_start_t8=p5["start(0,-1)"][8])
res["P5_full"] = p5
# P5b
fd = {}
for th in THETAS:
    W = Wth(th); rho = pure({(0, 1): 1}); first = None; firstv = None
    for t in range(1, 17):
        rho = tick(rho, W, 0)
        if first is None and tv(pos(np.diag(rho)), binom_pos(t)) > TOL: first = t
    fd[f"{th:.6f}"] = first
rec("P5b", None, first_tick_position_weights_differ=fd)
W0 = Wth(0.0); Wp = Wth(math.pi); r0 = pure({(0, 1): 1}); rp = r0.copy(); worst = 0
for t in range(16): r0 = tick(r0, W0, 0); rp = tick(rp, Wp, 0); worst = max(worst, tv(pos(np.diag(r0)), pos(np.diag(rp))))
rec("P5c", worst < TOL, worst_TV_theta0_vs_pi=worst)
# P6, P7, P9
def tv_curve(th, T, ps, start={(0, 1): 1}):
    W = Wth(th); out = np.zeros((len(ps), T)); org = np.zeros((len(ps), T))
    for i, p in enumerate(ps):
        rho = pure(start)
        for t in range(1, T+1):
            rho = tick(rho, W, p); pp = pos(np.diag(rho)); out[i, t-1] = tv(pp, binom_pos(t)); org[i, t-1] = pp[L]
    return out, org
ps = [k/100 for k in range(101)]; c, o = tv_curve(2*math.pi/8, 8, ps)
vals = {"TV_p0": c[0, 7], "TV_p0.1": c[10, 7], "TV_p1": c[100, 7], "origin_p0": o[0, 7], "origin_p0.1": o[10, 7], "origin_p1": o[100, 7]}
mono = bool(np.all(np.diff(c[:, 7]) <= TOL))
ok = abs(vals["TV_p0"]-.609) < 6e-4 and abs(vals["TV_p0.1"]-.360) < 6e-4 and vals["TV_p1"] < TOL and abs(vals["origin_p0"]-.883) < 6e-4 and abs(vals["origin_p0.1"]-.633) < 6e-4 and abs(vals["origin_p1"]-.273) < 6e-4 and mono
rec("P6", ok, monotone_on_101_p=mono, **vals)
SCAN = sorted(set([round(2*math.pi*n/m, 12) for m in range(1, 13) for n in range(0, m//2+1) if math.gcd(n, m) == 1] + [1.0, 0.3, 0.05, round(2*math.pi/((1+5**0.5)/2), 12), 2.0]))
ps = [k/50 for k in range(51)]; viol = []; between = []; unident = []; ncell = 0
for th in SCAN:
    c, o = tv_curve(th, 16, ps)
    for t in range(1, 17):
        ncell += 1; col = c[:, t-1]; inc = np.diff(col)
        if inc.max() > TOL:
            k = int(inc.argmax()); viol.append({"theta": th, "t": t, "max_increase": float(inc.max()), "at_p": ps[k], "TV_p0": float(col[0]), "TV_max": float(col.max()), "p_of_max": ps[int(col.argmax())]})
        if col.max() > col[0]+TOL: between.append({"theta": th, "t": t, "TV_p0": float(col[0]), "TV_max": float(col.max()), "p_of_max": ps[int(col.argmax())]})
        if t >= 4 and col[0] < TOL: unident.append({"theta": th, "t": t, "max_TV_over_p": float(col.max())})
viol.sort(key=lambda r: -r["max_increase"]); between.sort(key=lambda r: -(r["TV_max"]-r["TV_p0"]))
rec("P7_monotone", len(viol) == 0, cells=ncell, n_theta=len(SCAN), violations=len(viol), top=viol[:6])
rec("P7_between", len(between) == 0, cells=ncell, violations=len(between), top=between[:6])
rec("P9", None, cells_t_ge_4_with_square_equal_count=len(unident), list=unident[:20])
res["P7_all_violations"] = viol; res["P7_between_all"] = between; res["SCAN"] = SCAN
# P8
worst = 0
for k in range(25):
    th = 0.1+0.25*k; W = Wth(th); rho = pure({(0, 1): 1})
    for t in range(1, 5):
        rho = tick(rho, W, 0)
        if t == 3: worst = max(worst, abs(pos(np.diag(rho))[L+1]-(3+2*math.cos(2*th))/8))
        if t == 4: worst = max(worst, abs(pos(np.diag(rho))[L+2]-(1+(1+2*math.cos(2*th))**2)/16))
rec("P8", worst < TOL, fields=25, worst=worst)
# P10
mp = {}
xs = np.arange(-L, L+1)
for th in (2*math.pi/8, 2*math.pi/32):
    W = Wth(th); rho = pure({(0, 1): 1}); m = [0.0]
    for t in range(1, 17): rho = tick(rho, W, 0); m.append(float((xs*pos(np.diag(rho))).sum()))
    mp[f"{th:.6f}"] = [round(v, 6) for v in m]
rec("P10", None, mean_position=mp)
json.dump(res, fout, indent=1, default=str); fout.close(); print("wrote", OUT)
