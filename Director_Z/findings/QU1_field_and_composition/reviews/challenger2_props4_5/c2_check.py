"""challenger2 check of QU1 Props 4 and 5. Predicates fixed before first run.

Model (stated assumption, not tested here): a carrier is (rho, H_e=G, m vertices,
offsets g_y). By (H) at large k every integer combination sum_h n_h rho(g_y h) at
each vertex is an event vector (Prop 1(c) proof); we sample n_h in [-3,3].
Product event vectors of product carriers are kron of factor vectors (G8 Prop 7.1
extended); arbitrary integer combinations of product single-walk vectors are
product-carrier event vectors (same (H) argument). Tolerance TOL=1e-8: all entries
are small integers times unitary entries, float64 error ~1e-13; a separation is
also reported (min nonzero |value|) to show TOL is not load-bearing.

(H) per carrier: H1 irreducible (sum|chi|^2/|H| == 1), H2 non-trivial, report nu.
C0  control: (a(x)b)^T (J(x)J)(a(x)b) = 0 for 1000 random real a,b.
P4a for each ordered pair of nu!=0 carriers: dim_R span{rho1(h1)(x)rho2(h2)} == (d1 d2)^2
    == dim_R W1 * dim_R W2, and max |Im HS form| on that span basis <= TOL.
P4b mixed pair (nu1!=0, nu2==0): psi=(e0+i e1)(x)u, psi'=(e0-i e1)(x)u are distinct rays
    (p<1-TOL) and have equal p to 500 sampled product events. EXPECTED TRUE
    (shows mixed field must be excluded).
P4c both complex: the analogous pair (complex structure from factor 1) differs on
    some sampled product event. EXPECTED TRUE.
P4d both same field: 200 random pairs U,W of product rays with U!=W ray: some sampled
    product event separates them. EXPECTED TRUE.
P5a for every nu!=0 carrier A (B=C=A): psi+- of the note; all 500 sampled product
    tests agree (|dq|<=TOL*scale); entangled T gives q+>TOL, q-<=TOL. Report values.
P5b for complex A,B: rank_R span{aa^dag (x) bb^dag} over sampled events == (N_A N_B)^2.
P5c psi+- construction with A=B complex, C any (complex or real): some product test
    separates q(psi+;.) and q(psi-;.). EXPECTED TRUE.
P5d class = complex carriers + one real carrier R: (i) fails at triple (R,R,R) (=P5a for R).
P5e cycle C_L, Z3 gain on edge opposite x: smallest k (by parity) at which every
    gain of g_y H_e occurs at every reached vertex; report vs L (threshold unbounded in L?).
"""
import numpy as np, itertools, os, sys, json
OUT = sys.argv[1] if len(sys.argv) > 1 else "c2_result.json"
if os.path.exists(OUT):
    sys.exit("refusing to overwrite " + OUT)
rng = np.random.default_rng(20261222)
TOL = 1e-8
res = {"predicates": {}, "values": {}, "hyp": {}}

def close(gens):
    d = gens[0].shape[0]; els = [np.eye(d, dtype=complex)]
    frontier = list(els)
    while frontier:
        nf = []
        for X in frontier:
            for g in gens:
                Y = X @ g
                if not any(np.allclose(Y, Z) for Z in els):
                    els.append(Y); nf.append(Y)
        frontier = nf
    return els
w = np.exp(2j*np.pi/3)
r120 = np.array([[np.cos(2*np.pi/3), -np.sin(2*np.pi/3)], [np.sin(2*np.pi/3), np.cos(2*np.pi/3)]], complex)
refl = np.array([[1, 0], [0, -1]], complex)
qi = np.array([[1j, 0], [0, -1j]]); qj = np.array([[0, 1], [-1, 0]], complex)
r90 = np.array([[0, -1], [1, 0]], complex)
Z2 = close([np.array([[-1]], complex)]); Z3 = close([np.array([[w]])])
S3 = close([r120, refl]); Q8 = close([qi, qj]); D4 = close([r90, refl])
Q8Z3 = [np.kron(a, b) for a in Q8 for b in Z3]
Z4 = close([np.array([[1j]])])
reps = {"Z2": Z2, "S3std": S3, "D4std": D4, "Q8": Q8, "Z3": Z3, "Z4": Z4, "Q8xZ3": Q8Z3}

def hyp(G):
    n = len(G); ch = np.array([np.trace(g) for g in G])
    irr = abs(np.sum(abs(ch)**2)/n - 1) < 1e-9
    d = G[0].shape[0]
    nontriv = not all(np.allclose(g, np.eye(d)) for g in G)
    nu = np.real(np.sum([np.trace(g @ g) for g in G]))/n
    return irr, nontriv, int(round(nu))
nus = {}
for k, G in reps.items():
    irr, nt, nu = hyp(G); nus[k] = nu
    res["hyp"][k] = {"order": len(G), "d": G[0].shape[0], "irreducible": bool(irr), "nontrivial": nt, "nu": nu}
res["hyp"]["qualify"] = sum(1 for k in reps if res["hyp"][k]["irreducible"] and res["hyp"][k]["nontrivial"])
res["hyp"]["total"] = len(reps)

class Carrier:
    def __init__(s, name, m=2):
        s.name = name; s.G = reps[name]; s.d = s.G[0].shape[0]; s.m = m; s.nu = nus[name]
        s.off = [s.G[rng.integers(len(s.G))] for _ in range(m)]
        s.N = s.d*s.d*m
    def single(s, y, h=0):
        v = np.zeros((s.m, s.d, s.d), complex); v[y] = s.off[y] @ s.G[h]; return v.ravel()
    def event(s):
        v = np.zeros((s.m, s.d, s.d), complex)
        for y in range(s.m):
            n = rng.integers(-3, 4, size=len(s.G))
            v[y] = s.off[y] @ sum(c*g for c, g in zip(n, s.G))
        return v.ravel()
def ip(u, v):  # D = <v|u> style: sum u conj(v)
    return np.vdot(v, u)
def p(u, v):
    return abs(ip(u, v))**2/(np.real(ip(u, u))*np.real(ip(v, v)))

# C0
J = np.array([[0, -1], [1, 0]], float)
c0 = max(abs(np.kron(a, b) @ np.kron(J, J) @ np.kron(a, b)) for a, b in (rng.normal(size=(2, 2)) for _ in range(1000)))
res["predicates"]["C0"] = bool(c0 <= TOL); res["values"]["C0_max"] = float(c0)

def rdim(mats):
    M = np.array([np.concatenate([X.ravel().real, X.ravel().imag]) for X in mats])
    return np.linalg.matrix_rank(M, tol=1e-8)
real_names = [k for k in reps if nus[k] != 0]; cx_names = [k for k in reps if nus[k] == 0]
# P4a
ok = True; vals = {}
for a, b in itertools.product(real_names, repeat=2):
    prods = [np.kron(x, y) for x in reps[a] for y in reps[b]]
    da, db = reps[a][0].shape[0], reps[b][0].shape[0]
    dim = rdim(prods); wa, wb = rdim(reps[a]), rdim(reps[b])
    # orthonormal-free check: HS form imaginary part on all pairs of spanning elements
    im = max(abs(np.trace(X @ Y.conj().T).imag) for X in prods[:24] for Y in prods)
    vals[a+"*"+b] = [int(dim), (da*db)**2, int(wa*wb), float(im)]
    ok &= (dim == (da*db)**2 == wa*wb) and im <= TOL
res["predicates"]["P4a"] = bool(ok); res["values"]["P4a"] = vals
# P4b / P4c
def pair_test(A, B, ntest=500):
    e0, e1 = A.single(0), A.single(1); u = B.event()
    ps, pm = np.kron(e0 + 1j*e1, u), np.kron(e0 - 1j*e1, u)
    diff = 0.0
    for _ in range(ntest):
        t = np.kron(A.event(), B.event())
        if np.real(ip(t, t)) < 1e-9: continue
        diff = max(diff, abs(p(ps, t) - p(pm, t)))
    return p(ps, pm), diff
v4b = {}; ok = True
for a in real_names:
    for b in cx_names:
        pp, df = pair_test(Carrier(a), Carrier(b)); v4b[a+"*"+b] = [float(pp), float(df)]
        ok &= (pp < 1 - TOL) and df <= TOL
res["predicates"]["P4b"] = bool(ok); res["values"]["P4b"] = v4b
v4c = {}; ok = True
for a in cx_names:
    for b in cx_names:
        pp, df = pair_test(Carrier(a), Carrier(b)); v4c[a+"*"+b] = [float(pp), float(df)]
        ok &= df > TOL
res["predicates"]["P4c"] = bool(ok); res["values"]["P4c"] = v4c
# P4d
ok = True; minsep = 1.0
for fam in (real_names, cx_names):
    for _ in range(200):
        A, B = Carrier(fam[rng.integers(len(fam))]), Carrier(fam[rng.integers(len(fam))])
        def pe():
            # entangled product-carrier event vector: sum of 3 product vectors
            return sum(np.kron(A.event(), B.event()) for _ in range(3))
        U, W = pe(), pe()
        if p(U, W) > 1 - 1e-9: continue
        if min(np.real(ip(U, U)), np.real(ip(W, W))) < 1e-9: continue  # v2: zero vector is not a ray
        ts = [t for t in (np.kron(A.event(), B.event()) for _ in range(60)) if np.real(ip(t, t)) > 1e-9]
        sep = max(abs(p(U, t) - p(W, t)) for t in ts)
        minsep = min(minsep, sep); ok &= sep > TOL
res["predicates"]["P4d"] = bool(ok); res["values"]["P4d_min_sep"] = float(minsep)

# Prop 5 machinery
def marg(psi, NAB, Cc, fs):
    M = psi.reshape(NAB, -1)
    return [M @ f.conj() for f in fs]   # u_y ; D(S,T x w_y) = <T(x)f | psi> = conj(T).u_y
def q(us, t):
    return sum(abs(np.vdot(t, u))**2 for u in us)
def construct(A, B, Cc):
    e0, e1 = A.single(0), A.single(1); g0, g1 = B.single(0), B.single(1)
    f0, f1 = Cc.single(0), Cc.single(1)
    out = {}
    for s in (+1, -1):
        out[s] = np.kron(np.kron(e0, g0) + s*np.kron(e1, g1), f0) + np.kron(np.kron(e0, g1) - s*np.kron(e1, g0), f1)
    NAB = A.N*B.N
    us = {s: marg(out[s], NAB, Cc, [f0, f1]) for s in out}
    T = np.kron(e0, g0) + np.kron(e1, g1)
    return us, T
def prodtests(A, B, us, n=500):
    md = 0.0; sc = 0.0
    for _ in range(n):
        t = np.kron(A.event(), B.event())
        a, b = q(us[1], t), q(us[-1], t); md = max(md, abs(a-b)); sc = max(sc, a, b)
    return md, sc
v5a = {}; ok = True
for a in real_names:
    A = Carrier(a); B = Carrier(a); Cc = Carrier(a)
    us, T = construct(A, B, Cc); md, sc = prodtests(A, B, us)
    qp, qm = q(us[1], T), q(us[-1], T)
    v5a[a] = {"max_dq_product": float(md), "scale": float(sc), "q+T": float(qp), "q-T": float(qm)}
    ok &= md <= TOL*max(1, sc) and qp > TOL and qm <= TOL
res["predicates"]["P5a"] = bool(ok); res["values"]["P5a"] = v5a
# P5b
v5b = {}; ok = True
for a, b in [("Z3", "Z3"), ("Z3", "Z4"), ("Z3", "Q8xZ3")]:
    A, B = Carrier(a), Carrier(b); n = A.N*B.N
    rows = []
    for _ in range(int(1.5*n*n) + 20):
        t = np.kron(A.event(), B.event()); H = np.outer(t, t.conj())
        rows.append(np.concatenate([H.real.ravel(), H.imag.ravel()]))
    r = np.linalg.matrix_rank(np.array(rows), tol=1e-6)
    v5b[a+"*"+b] = [int(r), n*n]; ok &= (r == n*n)
res["predicates"]["P5b"] = bool(ok); res["values"]["P5b"] = v5b
# P5c
v5c = {}; ok = True
for a in cx_names:
    for c in list(cx_names) + ["Z2", "Q8"]:
        A, B, Cc = Carrier(a), Carrier(a), Carrier(c)
        us, T = construct(A, B, Cc); md, sc = prodtests(A, B, us, n=200)
        v5c[a+"|C="+c] = float(md); ok &= md > TOL
res["predicates"]["P5c"] = bool(ok); res["values"]["P5c"] = v5c
# P5d
res["predicates"]["P5d"] = bool(all(v5a[r]["max_dq_product"] <= TOL*max(1, v5a[r]["scale"]) and v5a[r]["q-T"] <= TOL for r in ["Z2", "S3std"]))
# P5e cycles
def cyc_threshold(L, kmax=60):
    # vertices 0..L-1, x=0, gain w (Z3 index 1) on edge (L//2 -> L//2+1), reversed -1
    def gain(a, b):
        e = L//2
        if (a, b) == (e, (e+1) % L): return 1
        if (a, b) == ((e+1) % L, e): return 2
        return 0
    cnt = {(0, 0): 1}; first = {}
    for k in range(1, kmax+1):
        new = {}
        for (v, g), c in cnt.items():
            for u in ((v+1) % L, (v-1) % L):
                key = (u, (g+gain(v, u)) % 3); new[key] = new.get(key, 0)+c
        cnt = new
        verts = {v for v, _ in cnt}
        full = all(all((v, g) in cnt for g in range(3)) for v in verts)
        if full and (k % 2) not in first: first[k % 2] = k
        if len(first) == 2: break
    return first
v5e = {L: cyc_threshold(L) for L in (3, 5, 7, 9, 11, 13)}
res["values"]["P5e_first_full_k_by_parity"] = {str(L): {str(a): b for a, b in v.items()} for L, v in v5e.items()}
res["predicates"]["P5e_threshold_grows"] = all(min(v5e[L].values()) >= L//2 for L in v5e)
with open(OUT, "x") as fh:
    json.dump(res, fh, indent=1, default=str)
print(json.dumps(res["predicates"]), json.dumps(res["hyp"]))
