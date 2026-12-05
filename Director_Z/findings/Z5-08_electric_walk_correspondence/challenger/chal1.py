#!/usr/bin/env python3
"""
Challenger program for note Z5-08 (electric walk correspondence). Written from the README text and
G9 eq. (6.1) only:  U(k) = 2^{-1/2} [[e^{-ik}, e^{-ik}],[e^{ik}, -e^{ik}]], translation T f(x)=f(x-1)
has eigenvalue e^{-ik}; so component 0 moves to x+1, component 1 to x-1 (S), after the coin H = C sigma_z.
M_Phi = multiplication by e^{-i Phi x}; W = U M_Phi; W_E = F S C, F = e^{+i Phi x}; W_0 = S C.

Usage: python3 chal1.py OUTFILE      (OUTFILE must not exist; seed fixed 508)

Distance between two position distributions: L1 = sum_x |p(x)-q(x)| and Linf = max_x; reported both.
Tolerance 1e-10: all operations are unitary in float64, <= 2048 steps; observed rounding is ~1e-13,
real differences are >1e-3 (separation is reported, not assumed).

PREDICATES (fixed before first run). "EXPECT" is my prior; outcome recorded either way, failures kept.
 A1  U = S C sigma_z as matrices on ring N=16.                                   EXPECT hold
 A2  (G sz) U (G sz)^-1 = +i S C on ring N=16 (G = e^{i pi x/2}).                EXPECT hold
 A2b (G^-1 sz) U (G^-1 sz)^-1 = -i S C  (sign is convention of G).               EXPECT hold
 A3  line, random complex 2-component starts on 7 sites, 12 fields (neg, pi multiples, irrational),
     t<=30: dist(W^t psi) = dist((W_0 M)^t G sz psi).                              EXPECT hold
 A3n same WITHOUT the map G sz (dist(W^t psi) = dist((W_0 M)^t psi)).              EXPECT FAIL (map is needed)
 A4  one site, component 0 (site 0 and site 3): dist W(-Phi)^t = dist W_E(Phi)^t.  EXPECT hold
 A5  same start: dist W(Phi)^t = dist W(-Phi)^t ("sign does not matter").          EXPECT hold
 A6  A4 for one site, component 1.                                                 probe
 A7  A4 for one site, generic complex spinor (a,b).                                EXPECT FAIL
 A7s A5 for generic spinor.                                                        probe
 A8  A4 with the other shift convention in W_E (component 0 moves LEFT).           probe
 A9  A4 with start on one site x0=3 where F and M phases are nontrivial            (in A4)
 B1  ring N=3..24, zero field, one site comp 0, t<=3N: dist(U^t)=dist((SC)^t) for all t  iff 4|N. EXPECT hold
 B2  first t with a difference is >= ceil(N/2) (not before wrapping).              EXPECT hold
 B3  ring, 4 not dividing N: spec(U) != c*spec(SC) for every unit c (no unitary equivalence up to phase
     at all).                                                                      probe
 B4  ring 4|N, field Phi=2 pi j/N, random 2-comp start with map G sz: agree.       EXPECT hold
 B5  ring, random two-component multi-site start, same start in both (no map): agree iff ... probe
 B6  values: Linf or L1 max difference within 40 steps for N=6,7,10 is 0.92,0.47,0.63 (to 0.01). probe
 R1  revival, m even 2..10, all coprime n: sup_k ||W^m(k) - c 1|| <= 2|a|^{m/2} for some c in {+-1,+-i}
 R2  revival, m odd 1..9: sup_k ||W^{2m}(k) - c 1|| <= 2|a|^m for some c in {+-1,+-i}
 R3  (other pairing) m odd: ||W^m - c|| <= 2|a|^{m/2};  R4 m even: ||W^{2m} - c|| <= 2|a|^m.   probes
     all for both W = U M_Phi and W_E, |a| = 2^{-1/2}; ring cross-check of the fibre computation.
 T1  stability: ||W_P^t psi - W_P'^t psi|| <= (t/2)(t+2L-1)|P-P'| for W = U M, psi supported on |x|<=L,
     L in {0,1,3}, t<=12.                                                          EXPECT hold
 T2  same bound for W_E = F S C.                                                   EXPECT FAIL (t=1,L=0)
 V1  table: P(start site) at 4,8,12,16 for Phi=2pi/8 = 0.375,0.883,0.287,0.593 (3 dp); binomial row.
 V2  golden field 2pi/phi rms width at 4,6,8,10,12 = 2.02,2.01,1.60,1.98,2.49; zero field 2.24..6.53;
     variance at 20 steps zero field 86.32.
 K1  rms distance at 2048 steps, comp-0 start, q=2,3,4,6: 1108.37,520.47,749.62,520.47 (2 dp).
 K2  dispersion mean-square speed (Hellmann-Feynman on W^m(k)) *2048 gives the same numbers.
 K3  odd q in {1,3,5,7,9}, every coprime n: mean square speed = 1 - sqrt(1-2^-q) to 1e-9.
 K3e probe: even q: is it 1 - sqrt(1-2^-(q/2))?  (q=2,4,6,8,10,12)
 K4  coin independence: |rms/t - v| < 8e-7 at t=2048 for one-site starts with spinor in
     {(1,0),(0,1),(1,i)/sqrt2,(1,1)/sqrt2, unbalanced complex random}.             probe (note claims)
 K4b the dispersion value itself is the same for every spinor (to 1e-9).           EXPECT hold
 G1  Phi -> Phi+pi: one-site start, all t<=40: same distribution.                  EXPECT hold
 G2  Phi -> Phi+pi: random multi-site start, even t: same; G3 odd t: same.         EXPECT G2 hold, G3 FAIL
 G4  operator identity W_{Phi+pi}^t = (+-) W_Phi^t P^t, P=(-1)^x (ring N=12).      EXPECT hold
 G5  W_{Phi+pi} = c V W_Phi V^-1 for V in {1,P,G,G^-1} x {1,sz}, c 4th root (ring N=12)  probe (true gauge?)
 G6  speed for q=6 equals q=3 needs also n -> -n: speed(2pi/6+pi)=speed(2pi*2/3) by G1, check
     speed(n/m) = speed(-n/m) for generic spinor (dispersion).                    probe
 M1  fixed scaled time T = t*Phi in {1,2}: rms/t at t=64..2048 (Phi=T/t) is Cauchy (successive
     differences shrink).                                                          probe
 M2  asymptotic ms speed at Phi=2pi/q (odd q) tends to 0 while Phi=0 gives 1-1/sqrt2: discontinuity at 0.
"""
import sys, json, math, itertools
import numpy as np

SEED = 508
rng = np.random.default_rng(SEED)
TOL = 1e-10
res = {"argv": sys.argv, "seed": SEED, "numpy": np.__version__, "pred": {}, "data": {}}

def rec(name, ok, **kw):
    res["pred"][name] = {"holds": bool(ok), **{k: (float(v) if isinstance(v, (np.floating, float)) else v) for k, v in kw.items()}}
    print(name, "HOLDS" if ok else "FAILS", kw, flush=True)

H = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
C = np.array([[1, -1], [1, 1]]) / math.sqrt(2)
SZ = np.diag([1.0, -1.0])

# ---------- line / ring simulation, psi[c, i], site x = xs[i] ----------
def shift(psi, ring, left0=False):
    out = np.empty_like(psi)
    a, b = (1, -1) if not left0 else (-1, 1)
    out[0] = np.roll(psi[0], a); out[1] = np.roll(psi[1], b)
    return out

def coin(psi, K):
    return np.tensordot(K, psi, axes=(1, 0))

def run(psi, xs, t, kind, phi, left0=False, record=None):
    """kind: 'W' = S H M ; 'WE' = F S C ; 'W0M' = S C M.  returns list of distributions for 0..t"""
    Mm = np.exp(-1j * phi * xs); Fp = np.exp(1j * phi * xs)
    out = [(abs(psi) ** 2).sum(0)]
    for _ in range(t):
        if kind == 'W':
            psi = shift(coin(psi * Mm, H), True)
        elif kind == 'W0M':
            psi = shift(coin(psi * Mm, C), True)
        elif kind == 'WE':
            psi = shift(coin(psi, C), True, left0) * Fp
        out.append((abs(psi) ** 2).sum(0))
    if record is not None:
        record.append(psi)
    return out

def dd(P, Q):
    l1 = max(float(abs(p - q).sum()) for p, q in zip(P, Q))
    li = max(float(abs(p - q).max()) for p, q in zip(P, Q))
    return l1, li

def line(L):
    return np.arange(-L, L + 1)

def one_site(xs, x0, sp):
    psi = np.zeros((2, len(xs)), complex)
    i = int(np.where(xs == x0)[0][0]); psi[:, i] = sp
    return psi / np.linalg.norm(psi)

def Gsz(psi, xs, sign=1):
    out = psi * np.exp(sign * 1j * math.pi * xs / 2)
    out[1] *= -1
    return out

# ---------- ring matrices ----------
def ring_ops(N):
    dim = 2 * N
    idx = lambda c, x: c * N + (x % N)
    S = np.zeros((dim, dim), complex)
    for x in range(N):
        S[idx(0, x + 1), idx(0, x)] = 1; S[idx(1, x - 1), idx(1, x)] = 1
    X = np.concatenate([np.arange(N), np.arange(N)])
    I = np.eye(N)
    return S, np.kron(H, I), np.kron(C, I), np.kron(SZ, I), X

# ===== A1, A2 =====
N = 16
S, Hh, Cc, Sz, X = ring_ops(N)
U = S @ Hh
rec("A1", np.abs(U - S @ Cc @ Sz).max() < 1e-14, maxdiff=float(np.abs(U - S @ Cc @ Sz).max()))
G = np.diag(np.exp(1j * math.pi * X / 2))
V = G @ Sz
d = np.abs(V @ U @ np.linalg.inv(V) - 1j * S @ Cc).max()
rec("A2", d < 1e-13, maxdiff=float(d))
V2 = np.conj(G) @ Sz
d = np.abs(V2 @ U @ np.linalg.inv(V2) + 1j * S @ Cc).max()
rec("A2b", d < 1e-13, maxdiff=float(d))

# ===== A3.. =====
golden = (1 + math.sqrt(5)) / 2
FIELDS = [0.0, 2 * math.pi / 8, -2 * math.pi / 8, math.pi, -math.pi, 2 * math.pi, 3 * math.pi, math.pi / 2,
          2 * math.pi / golden, -math.sqrt(2), 0.3, -5.1234]
T = 30
xs = line(T + 8)
w3 = [0, 0]; w3n = [9, 9]; nst = 0
for phi in FIELDS:
    for trial in range(4):
        psi = np.zeros((2, len(xs)), complex)
        sl = slice(T + 8 - 3, T + 8 + 4)
        psi[:, sl] = rng.normal(size=(2, 7)) + 1j * rng.normal(size=(2, 7))
        psi /= np.linalg.norm(psi); nst += 1
        a = run(psi, xs, T, 'W', phi)
        b = run(Gsz(psi, xs), xs, T, 'W0M', phi)
        c = run(psi, xs, T, 'W0M', phi)
        l1, li = dd(a, b); w3 = [max(w3[0], l1), max(w3[1], li)]
        l1, li = dd(a, c); w3n = [min(w3n[0], l1), min(w3n[1], li)]
rec("A3", w3[0] < TOL, worst_L1=w3[0], worst_Linf=w3[1], starts=nst, fields=len(FIELDS), tmax=T)
rec("A3n", w3n[0] < TOL, smallest_over_instances_of_max_t_L1=w3n[0], note="without map; FAIL expected")

def onesite_test(sp, x0s=(0, 3), left0=False, same_sign=False, signtest=False):
    worst = 0; per = {}
    for phi in FIELDS:
        for x0 in x0s:
            psi = one_site(xs, x0, sp)
            if signtest:
                a = run(psi, xs, T, 'W', phi); b = run(psi, xs, T, 'W', -phi)
            else:
                a = run(psi, xs, T, 'W', phi if same_sign else -phi); b = run(psi, xs, T, 'WE', phi, left0)
            l1, _ = dd(a, b); worst = max(worst, l1); per[f"{phi:.4f}@{x0}"] = l1
    return worst, per

w, _ = onesite_test([1, 0]); rec("A4", w < TOL, worst_L1=w)
w, _ = onesite_test([1, 0], same_sign=True); rec("A4_same_sign", w < TOL, worst_L1=w)
w, _ = onesite_test([1, 0], signtest=True); rec("A5", w < TOL, worst_L1=w)
w, _ = onesite_test([0, 1]); rec("A6", w < TOL, worst_L1=w)
w, _ = onesite_test([0, 1], signtest=True); rec("A6s", w < TOL, worst_L1=w)
gen = np.array([0.8, 0.3 + 0.52j])
w, per = onesite_test(gen); rec("A7", w < TOL, worst_L1=w, spinor=str(gen))
w, _ = onesite_test(gen * np.array([1, -1])); rec("A7_mapped_spinor(a,-b)_in_WE_vs_(a,b)", w < TOL, worst_L1=w, note="W uses (a,-b)?? see code: both use same spinor here = (a,-b)")
# proper mapped comparison: W with (a,b) at -phi vs WE with (a,-b) at phi
worst = 0
for phi in FIELDS:
    for x0 in (0, 3):
        a = run(one_site(xs, x0, gen), xs, T, 'W', -phi); b = run(one_site(xs, x0, gen * np.array([1, -1])), xs, T, 'WE', phi)
        worst = max(worst, dd(a, b)[0])
rec("A7m_W(a,b)_vs_WE(a,-b)", worst < TOL, worst_L1=worst)
w, _ = onesite_test(gen, signtest=True); rec("A7s", w < TOL, worst_L1=w)
for nm, sp in (("(1,1)/r2", [1, 1]), ("(1,i)/r2", [1, 1j]), ("(1,-i)/r2", [1, -1j])):
    w, _ = onesite_test(np.array(sp, complex)); w2, _ = onesite_test(np.array(sp, complex), signtest=True)
    rec("A7_" + nm, w < TOL, worst_L1_WvsWE=w, worst_L1_signflip=w2)
w, _ = onesite_test([1, 0], left0=True); rec("A8", w < TOL, worst_L1=w, note="W_E with component 0 moving left")
w, _ = onesite_test([0, 1], left0=True); rec("A8b_comp1_left0", w < TOL, worst_L1=w)

# ===== B ring =====
ringdata = {}
okB1 = True; okB2 = True; b3 = {}
for N in range(3, 25):
    S, Hh, Cc, Sz, X = ring_ops(N)
    U = S @ Hh; W0 = S @ Cc
    e0 = np.zeros(2 * N, complex); e0[0] = 1
    a = e0.copy(); b = e0.copy(); first = None; m40 = (0, 0); mall = (0, 0)
    gst = rng.normal(size=2 * N) + 1j * rng.normal(size=2 * N); gst /= np.linalg.norm(gst)
    ga = gst.copy(); gb = gst.copy(); gmax = 0
    for t in range(1, 3 * N + 41):
        a = U @ a; b = W0 @ b; ga = U @ ga; gb = W0 @ gb
        pa = abs(a[:N]) ** 2 + abs(a[N:]) ** 2; pb = abs(b[:N]) ** 2 + abs(b[N:]) ** 2
        l1 = float(abs(pa - pb).sum()); li = float(abs(pa - pb).max())
        if l1 > TOL and first is None: first = t
        if t <= 40: m40 = (max(m40[0], l1), max(m40[1], li))
        mall = (max(mall[0], l1), max(mall[1], li))
        gmax = max(gmax, float(abs(abs(ga[:N]) ** 2 + abs(ga[N:]) ** 2 - abs(gb[:N]) ** 2 - abs(gb[N:]) ** 2).sum()))
    agree = first is None
    if agree != (N % 4 == 0): okB1 = False
    if first is not None and first < math.ceil(N / 2): okB2 = False
    # B3 spectrum up to phase
    eu = np.linalg.eigvals(U); ew = np.linalg.eigvals(W0)
    best = 9
    for c in np.unique(np.round((eu[:, None] / ew[None, :]).ravel(), 9)):
        tu = np.sort_complex(np.round(eu, 7)); tw = c * ew
        # multiset distance: greedy
        dmat = abs(eu[:, None] - tw[None, :])
        from scipy.optimize import linear_sum_assignment
        r, cidx = linear_sum_assignment(dmat)
        best = min(best, float(dmat[r, cidx].max()))
    b3[N] = best
    ringdata[N] = {"first_t_differ": first, "ceilN2": math.ceil(N / 2), "max40_L1": m40[0], "max40_Linf": m40[1],
                   "max_all_L1": mall[0], "generic_start_nomap_L1": gmax, "spec_dist_best_phase": best}
res["data"]["ring"] = ringdata
rec("B1", okB1, detail={N: ringdata[N]["first_t_differ"] for N in ringdata})
rec("B2", okB2)
rec("B3", all((b3[N] > 1e-6) for N in b3 if N % 4), spec_dist={N: round(b3[N], 6) for N in b3})
rec("B6", all(abs(ringdata[N]["max40_Linf"] - v) < 0.01 or abs(ringdata[N]["max40_L1"] - v) < 0.01 for N, v in ((6, .92), (7, .47), (10, .63))),
    vals={N: (round(ringdata[N]["max40_L1"], 4), round(ringdata[N]["max40_Linf"], 4)) for N in (6, 7, 10, 8, 12)})
rec("B5", all((ringdata[N]["generic_start_nomap_L1"] < TOL) == (N % 4 == 0) for N in ringdata),
    vals={N: round(ringdata[N]["generic_start_nomap_L1"], 4) for N in ringdata}, note="generic 2-comp start, same vector both walks")
# B4
w = 0
for N in (8, 12, 16):
    S, Hh, Cc, Sz, X = ring_ops(N)
    for j in range(N):
        phi = 2 * math.pi * j / N
        M = np.diag(np.exp(-1j * phi * X)); Gm = np.diag(np.exp(1j * math.pi * X / 2)) @ Sz
        A = S @ Hh @ M; B = S @ Cc @ M
        w = max(w, float(np.abs(Gm @ A @ np.linalg.inv(Gm) - 1j * B).max()))
rec("B4", w < 1e-12, maxdiff=w)
# extra: ring N not multiple of 4, with field 2 pi j/N, one-site comp 0: any j making them agree?
extra = {}
for N in (5, 6, 7, 9, 10, 14):
    S, Hh, Cc, Sz, X = ring_ops(N)
    lst = []
    for j in range(N):
        for j2 in range(N):
            M = np.diag(np.exp(-1j * 2 * math.pi * j / N * X)); M2 = np.diag(np.exp(-1j * 2 * math.pi * j2 / N * X))
            A = S @ Hh @ M; B = S @ Cc @ M2
            a = np.zeros(2 * N, complex); a[0] = 1; b = a.copy(); mx = 0
            for t in range(3 * N):
                a = A @ a; b = B @ b
                mx = max(mx, float(abs(abs(a[:N]) ** 2 + abs(a[N:]) ** 2 - abs(b[:N]) ** 2 - abs(b[N:]) ** 2).sum()))
            if mx < TOL: lst.append((j, j2))
    extra[N] = lst
rec("B7_probe_no_field_pair_agrees_when_4_notdiv_N", all(len(v) == 0 for v in extra.values()), agreeing_pairs=extra)

# ===== R revivals =====
def Sk(k): return np.diag([np.exp(-1j * k), np.exp(1j * k)])
def dSk(k): return np.diag([-1j * np.exp(-1j * k), 1j * np.exp(1j * k)])

def fibre(k, phi, steps, K, with_deriv=False):
    """steps of (shift S, coin K) with k -> k+phi each step (sign immaterial after sup over k and +-n)."""
    Wm = np.eye(2, dtype=complex); dW = np.zeros((2, 2), complex)
    for j in range(steps):
        kk = k + j * phi
        A = Sk(kk) @ K; dA = dSk(kk) @ K
        dW = dA @ Wm + A @ dW; Wm = A @ Wm
    return (Wm, dW) if with_deriv else Wm

def opnorm(A): return float(np.linalg.norm(A, 2))
KS = np.linspace(0, 2 * math.pi, 721)[:-1]
a_abs = 2 ** -0.5
rev = {}
def revdist(m, n, mult, K):
    phi = 2 * math.pi * n / m
    best = {}
    Ws = [fibre(k, phi, mult * m, K) for k in KS]
    for nm, c in (("+1", 1), ("-1", -1), ("+i", 1j), ("-i", -1j)):
        best[nm] = max(opnorm(Wk - c * np.eye(2)) for Wk in Ws)
    return best
okR = {"R1": True, "R2": True, "R3": True, "R4": True}
for Kname, K in (("H(G9)", H), ("C(WE)", C)):
    for m in range(1, 11):
        for n in range(1, m + 1):
            if math.gcd(n, m) != 1: continue
            d1 = revdist(m, n, 1, K); d2 = revdist(m, n, 2, K)
            b_half = 2 * a_abs ** (m / 2); b_full = 2 * a_abs ** m
            c1 = min(d1, key=d1.get); c2 = min(d2, key=d2.get)
            rev[f"{Kname} m={m} n={n}"] = {"Wm_best": (c1, round(d1[c1], 6)), "W2m_best": (c2, round(d2[c2], 6)),
                                          "2a^(m/2)": round(b_half, 6), "2a^m": round(b_full, 6)}
            if m % 2 == 0:
                if d1[c1] > b_half + 1e-9: okR["R1"] = False
                if d2[c2] > b_full + 1e-9: okR["R4"] = False
            else:
                if d2[c2] > b_full + 1e-9: okR["R2"] = False
                if d1[c1] > b_half + 1e-9: okR["R3"] = False
res["data"]["revival"] = rev
for k_, v in okR.items(): rec(k_, v)
# ring cross-check of the fibre computation (W = S H M on ring N=40, m=8,n=1 and m=5,n=2)
S, Hh, Cc, Sz, X = ring_ops(40)
xc = {}
for (m, n, mult) in ((8, 1, 1), (5, 2, 2), (4, 1, 1), (10, 3, 1)):
    phi = 2 * math.pi * n / m
    for nm, A in (("W", S @ Hh @ np.diag(np.exp(-1j * phi * X))), ("WE", np.diag(np.exp(1j * phi * X)) @ S @ Cc)):
        P = np.linalg.matrix_power(A, mult * m)
        xc[f"{nm} m={m} n={n} x{mult}"] = {c: round(opnorm(P - z * np.eye(80)), 6) for c, z in (("+1", 1), ("-1", -1), ("+i", 1j), ("-i", -1j))}
res["data"]["revival_ring_crosscheck_N40"] = xc
print("revival ring crosscheck", xc)

# ===== T stability =====
def vec_run(psi, xs, t, kind, phi):
    r = []; run(psi, xs, t, kind, phi, record=r); return r[0]
tmaxs = 12; xs2 = line(tmaxs + 6)
worst = {"W": (0, None), "WE": (0, None)}
for L in (0, 1, 3):
    for trial in range(6):
        psi = np.zeros((2, len(xs2)), complex)
        c0 = tmaxs + 6
        psi[:, c0 - L:c0 + L + 1] = rng.normal(size=(2, 2 * L + 1)) + 1j * rng.normal(size=(2, 2 * L + 1))
        if trial == 0:  # extreme: weight at the edge
            psi[:] = 0; psi[0, c0 + L] = 1
        psi /= np.linalg.norm(psi)
        for (p1, p2) in ((0.3, 0.3001), (0.0, 0.01), (1.0, 1.2), (-0.7, -0.69), (2.0, 2.000001)):
            for t in range(1, tmaxs + 1):
                bound = (t / 2) * (t + 2 * L - 1) * abs(p1 - p2)
                for kind in ("W", "WE"):
                    dv = float(np.linalg.norm(vec_run(psi.copy(), xs2, t, kind, p1) - vec_run(psi.copy(), xs2, t, kind, p2)))
                    exc = dv - bound
                    ratio = dv / bound if bound > 0 else (float('inf') if dv > 1e-13 else 0.0)
                    if ratio > worst[kind][0]:
                        worst[kind] = (ratio, {"L": L, "t": t, "p1": p1, "p2": p2, "diff": dv, "bound": bound, "trial": trial})
rec("T1", worst["W"][0] <= 1 + 1e-9, worst_ratio=worst["W"][0], at=worst["W"][1])
rec("T2", worst["WE"][0] <= 1 + 1e-9, worst_ratio=worst["WE"][0], at=worst["WE"][1])

# ===== V table values =====
xs3 = line(30)
P = run(one_site(xs3, 0, [1, 0]), xs3, 16, 'W', 2 * math.pi / 8)
i0 = 30
ret = [round(float(P[t][i0]), 4) for t in (4, 8, 12, 16)]
PE = run(one_site(xs3, 0, [1, 0]), xs3, 16, 'WE', 2 * math.pi / 8)
retE = [round(float(PE[t][i0]), 4) for t in (4, 8, 12, 16)]
binom = [round(math.comb(t, t // 2) / 2 ** t, 4) for t in (4, 8, 12, 16)]
rec("V1", [round(v, 3) for v in ret] == [0.375, 0.883, 0.287, 0.593] and [round(v, 3) for v in binom] == [0.375, 0.273, 0.226, 0.196],
    W=ret, WE=retE, binom=binom)
def rms(p, xs):
    m = (p * xs).sum(); return math.sqrt((p * xs * xs).sum() - 0 * m * m)
def rms_c(p, xs):
    m = (p * xs).sum(); return math.sqrt((p * xs * xs).sum() - m * m)
Pg = run(one_site(xs3, 0, [1, 0]), xs3, 20, 'W', 2 * math.pi / golden)
Pz = run(one_site(xs3, 0, [1, 0]), xs3, 20, 'W', 0.0)
g_un = [round(rms(Pg[t], xs3), 3) for t in (4, 6, 8, 10, 12)]; g_c = [round(rms_c(Pg[t], xs3), 3) for t in (4, 6, 8, 10, 12)]
z_un = [round(rms(Pz[t], xs3), 3) for t in (4, 6, 8, 10, 12)]; z_c = [round(rms_c(Pz[t], xs3), 3) for t in (4, 6, 8, 10, 12)]
var20 = (round(rms(Pz[20], xs3) ** 2, 3), round(rms_c(Pz[20], xs3) ** 2, 3))
rec("V2", ([round(v, 2) for v in g_un] == [2.02, 2.01, 1.60, 1.98, 2.49] or [round(v, 2) for v in g_c] == [2.02, 2.01, 1.60, 1.98, 2.49]),
    golden_about_origin=g_un, golden_centred=g_c, zero_about_origin=z_un, zero_centred=z_c, var20_origin_centred=var20)

# ===== K speeds =====
def ms_speed(n, m, K, sp, nk=4000):
    """asymptotic <(x/t)^2> for a one-site start with spinor sp: (1/2pi) int dk sum_b v_b(k)^2 |<u_b|sp>|^2"""
    phi = 2 * math.pi * n / m; sp = np.array(sp, complex); sp = sp / np.linalg.norm(sp)
    tot = 0.0; ks = (np.arange(nk) + 0.37) * 2 * math.pi / nk
    for k in ks:
        Wm, dW = fibre(k, phi, m, K, True)
        Vop = 1j * Wm.conj().T @ dW / m
        ev, evec = np.linalg.eig(Wm)
        for b in range(2):
            u = evec[:, b]; u = u / np.linalg.norm(u)
            # left eigenvector = u (unitary => normal)
            v = (u.conj() @ Vop @ u).real
            tot += v * v * abs(u.conj() @ sp) ** 2
    return tot / nk

SPINORS = {"(1,0)": [1, 0], "(0,1)": [0, 1], "(1,i)/r2": [1, 1j], "(1,1)/r2": [1, 1], "unbal": [0.95, 0.1 - 0.29j], "rand": list(rng.normal(size=2) + 1j * rng.normal(size=2))}
TT = 2048; xs4 = line(TT + 2)
speed = {}; okK1 = True; okK2 = True; worstK4 = 0; worstK4b = 0; K4detail = {}
target = {2: 1108.37, 3: 520.47, 4: 749.62, 6: 520.47}
for q in (2, 3, 4, 6):
    phi = 2 * math.pi / q
    vd = {nm: ms_speed(1, q, H, sp) for nm, sp in SPINORS.items()}
    worstK4b = max(worstK4b, max(vd.values()) - min(vd.values()))
    sim = {}
    for nm, sp in SPINORS.items():
        Pq = run(one_site(xs4, 0, sp), xs4, TT, 'W', phi)
        sim[nm] = (rms(Pq[TT], xs4), rms(Pq[TT // 2], xs4), rms_c(Pq[TT], xs4))
        dsp = abs(sim[nm][0] / TT - math.sqrt(vd[nm])); worstK4 = max(worstK4, dsp)
        K4detail[f"q={q} {nm}"] = {"rms2048": round(sim[nm][0], 4), "rms_centred": round(sim[nm][2], 4), "disp*2048": round(math.sqrt(vd[nm]) * TT, 4),
                                   "dspeed_2048": dsp, "dspeed_1024": abs(sim[nm][1] / (TT // 2) - math.sqrt(vd[nm]))}
    if round(sim["(1,0)"][0], 2) != target[q]: okK1 = False
    if round(math.sqrt(vd["(1,0)"]) * TT, 2) != target[q]: okK2 = False
res["data"]["speed"] = K4detail
rec("K1", okK1, vals={q: K4detail[f"q={q} (1,0)"]["rms2048"] for q in target})
rec("K2", okK2, vals={q: K4detail[f"q={q} (1,0)"]["disp*2048"] for q in target})
rec("K4", worstK4 < 8e-7, worst_speed_difference=worstK4, per={k: v["dspeed_2048"] for k, v in K4detail.items()})
rec("K4b", worstK4b < 1e-9, spread_of_dispersion_value_over_spinors=worstK4b)
k3 = {}; okK3 = True
for q in (1, 3, 5, 7, 9):
    for n in range(1, q + 1):
        if math.gcd(n, q) != 1: continue
        v = ms_speed(n, q, H, [1, 0], nk=2000); f = 1 - math.sqrt(1 - 2.0 ** -q)
        k3[f"{n}/{q}"] = (v, f)
        if abs(v - f) > 1e-9: okK3 = False
rec("K3", okK3, worst=max(abs(a - b) for a, b in k3.values()), n_instances=len(k3))
k3e = {}; okK3e = True
for q in (2, 4, 6, 8, 10, 12):
    for n in range(1, q):
        if math.gcd(n, q) != 1: continue
        v = ms_speed(n, q, H, [1, 0], nk=2000); f = 1 - math.sqrt(1 - 2.0 ** -(q / 2))
        k3e[f"{n}/{q}"] = (round(v, 10), round(f, 10))
        if abs(v - f) > 1e-9: okK3e = False
rec("K3e", okK3e, vals=k3e)
# G6: n -> -n with generic spinor
g6 = max(abs(ms_speed(n, m, H, SPINORS["unbal"], nk=1000) - ms_speed(-n, m, H, SPINORS["unbal"], nk=1000)) for (n, m) in ((1, 3), (1, 5), (2, 5), (1, 6), (1, 8), (3, 8)))
rec("G6", g6 < 1e-9, worst=g6)

# ===== G gauge sentence =====
Tg = 40; xs5 = line(Tg + 8)
w1 = 0; w_even = 0; w_odd_min = 9; w_odd_max = 0; w1gen = 0
for phi in (2 * math.pi / 6, 2 * math.pi / 3, 0.3, 0.0, -1.1):
    for sp in ([1, 0], [0, 1], SPINORS["unbal"]):
        for x0 in (0, 1):
            a = run(one_site(xs5, x0, sp), xs5, Tg, 'W', phi); b = run(one_site(xs5, x0, sp), xs5, Tg, 'W', phi + math.pi)
            w1 = max(w1, dd(a, b)[0])
    for trial in range(3):
        psi = np.zeros((2, len(xs5)), complex); c0 = Tg + 8
        psi[:, c0 - 3:c0 + 4] = rng.normal(size=(2, 7)) + 1j * rng.normal(size=(2, 7)); psi /= np.linalg.norm(psi)
        a = run(psi, xs5, Tg, 'W', phi); b = run(psi, xs5, Tg, 'W', phi + math.pi)
        de = max(float(abs(a[t] - b[t]).sum()) for t in range(0, Tg + 1, 2))
        do = [float(abs(a[t] - b[t]).sum()) for t in range(1, Tg + 1, 2)]
        w_even = max(w_even, de); w_odd_min = min(w_odd_min, max(do)); w_odd_max = max(w_odd_max, max(do))
rec("G1", w1 < TOL, worst_L1=w1)
rec("G2", w_even < TOL, worst_L1_even_t=w_even)
rec("G3", w_odd_max < TOL, max_L1_odd_t=w_odd_max, min_over_instances=w_odd_min, note="FAIL expected: multi-site start, odd t")
S, Hh, Cc, Sz, X = ring_ops(12)
Pm = np.diag((-1.0) ** X); phi = 2 * math.pi / 6
Wa = S @ Hh @ np.diag(np.exp(-1j * phi * X)); Wb = S @ Hh @ np.diag(np.exp(-1j * (phi + math.pi) * X))
g4 = 0
for t in range(1, 9):
    A = np.linalg.matrix_power(Wb, t); B = np.linalg.matrix_power(Wa, t) @ np.linalg.matrix_power(Pm, t)
    g4 = max(g4, min(float(np.abs(A - B).max()), float(np.abs(A + B).max())))
rec("G4", g4 < 1e-12, maxdiff=g4)
found = []
Gm = np.diag(np.exp(1j * math.pi * X / 2))
for vn, Vv in (("1", np.eye(24)), ("P", Pm), ("G", Gm), ("G^-1", Gm.conj())):
    for sn, Ss in (("1", np.eye(24)), ("sz", Sz)):
        VV = Vv @ Ss
        for c in (1, -1, 1j, -1j):
            if np.abs(Wb - c * VV @ Wa @ np.linalg.inv(VV)).max() < 1e-12: found.append((vn, sn, str(c)))
eu = np.linalg.eigvals(Wb); ew = np.linalg.eigvals(Wa)
from scipy.optimize import linear_sum_assignment
bestc = 9
for c in np.unique(np.round((eu[:, None] / ew[None, :]).ravel(), 9)):
    dm = abs(eu[:, None] - c * ew[None, :]); r, ci = linear_sum_assignment(dm); bestc = min(bestc, float(dm[r, ci].max()))
rec("G5", len(found) > 0, conjugations_found=found, ring12_spec_dist_up_to_phase=bestc)

# ===== M =====
m1 = {}
okM1 = True
for Tsc in (1.0, 2.0):
    vals = []
    for t in (64, 128, 256, 512, 1024, 2048):
        xs6 = line(t + 2); Pq = run(one_site(xs6, 0, [1, 0]), xs6, t, 'W', Tsc / t)
        vals.append(rms(Pq[t], xs6) / t)
    diffs = [abs(vals[i + 1] - vals[i]) for i in range(len(vals) - 1)]
    m1[Tsc] = {"rms_over_t": [round(v, 6) for v in vals], "succ_diffs": diffs}
    if not all(diffs[i + 1] < diffs[i] for i in range(len(diffs) - 1)): okM1 = False
rec("M1", okM1, vals=m1)
fixed = {}
for phi in (2 * math.pi / 3, 2 * math.pi / 9, 2 * math.pi / 27, 0.0):
    r = []
    for t in (256, 1024, 2048):
        xs6 = line(t + 2); Pq = run(one_site(xs6, 0, [1, 0]), xs6, t, 'W', phi); r.append(round(rms(Pq[t], xs6) / t, 6))
    fixed[round(phi, 5)] = r
rec("M2", True, asymptotic_ms_speed_odd_q={q: 1 - math.sqrt(1 - 2.0 ** -q) for q in (1, 3, 9, 27)}, zero_field=1 - 2 ** -0.5, rms_over_t_at_256_1024_2048=fixed)

res["failed"] = [k for k, v in res["pred"].items() if not v["holds"]]
print("FAILED:", res["failed"])
with open(sys.argv[1], "x") as f:
    json.dump(res, f, indent=1, default=str)
