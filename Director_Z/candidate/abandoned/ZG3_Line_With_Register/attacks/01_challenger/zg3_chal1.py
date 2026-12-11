"""zg3_chal1.py  challenger program for ZG3 FORM.md draft 0.  Usage: python3 zg3_chal1.py OUTFILE SEED
Refuses to overwrite OUTFILE. Conventions: rail index 0 = +1 (moves right), 1 = -1. H|+>=(|+>+|->)/r2, H|->=(|+>-|->)/r2.
TICK = M then H then S. Words are applied left to right in time. Zero site is x=0.
PREDICATES (fixed before first run):
 C0 control: exact origin weight after TICK^8 from (0,+1), V=pi x/4, printed as n/256 (no expected value assumed; W1 says 226).
 P1 (G1): M,H,S,COPY,FLIP,REC unitary on joint space (ring N=8), max |U*U-1| < 1e-12 (float roundoff of 64x64.. matrices).
 P2 (W1): exact: bits stay 0 under TICK^8; c=1 weight after TICK^8 REC == 226/256 exactly.
 P3 (W2): for random V, starts (pure all-site complex; mixtures rank 3), t in 0..3N: pos weights unchanged by REC;
          w(c=1)==w(x=0); w(c=1,x!=0)=w(c=0,x=0)=0. tolerance 1e-12 (unit-norm vectors, <=100 unitary steps, eps 2e-16).
 P4 (W3): same starts, all 1<=s<t<=3N on ring N=8 (past wraparound), and N=32 t<=9: joint pos weights after TICK^s REC TICK^(t-s)
          == diag of walker density matrix with outside read after tick s. tol 1e-12. Also start at origin, s=t-1, s=1.
 P4b: same as P4 with register start c=1 (V3 violated, uncorrelated). Record whether W3 still holds (FORM V3 says W1-W3 false).
 P4c: register start entangled with walker (V3 violated): record whether W3 fails.
 P4d: W3 at s=0 and s=t (outside stated range): record.
 P5 (W4): exact origin weight after TICK^4 REC TICK^4 from (0,+1), V=pi x/4 == 118/256 exactly.
 P6 (W5): V=0, rho0 = W*(P0/2)W with W=S H. (a) after H,S,COPY walker marginal == W rho0 W* ; (b) for m fixed 0 and 1,
          FLIP S applied to that marginal == W^2 rho0 W*^2 (full walker state); (c) final pos weights of H S COPY FLIP S = {+1:1};
          (d) ideal pos = {+1:.5,-1:.5}; (e) word without COPY has pos == ideal. tol 1e-12.
 P7 (W6): REC REC == identity exactly (permutation); TICK^s REC REC TICK^(t-s) pos == ideal.
Hypothesis per case: start has unit norm/trace and both bits 0 (except P4b/P4c by design); count reported.
"""
import sys, os, json
from fractions import Fraction as F
import numpy as np
out, seed = sys.argv[1], int(sys.argv[2])
if os.path.exists(out): sys.exit("refuse to overwrite "+out)
rng = np.random.default_rng(seed)
R = {"seed": seed, "argv": sys.argv}
# ---------- exact: Z[zeta8], amplitude = z / sqrt2^k
def zmul(a, p):  # multiply 4-vector by zeta^p
    p %= 8; r = list(a)
    for _ in range(p): r = [-r[3], r[0], r[1], r[2]]
    return tuple(r)
def zadd(a, b): return tuple(x+y for x, y in zip(a, b))
def zneg(a): return tuple(-x for x in a)
def nrm(a):  # |a|^2 = p + q*sqrt2 ; a=a0+a1 z+a2 z^2+a3 z^3
    a0, a1, a2, a3 = a
    return (a0*a0+a1*a1+a2*a2+a3*a3, a0*a1+a1*a2+a2*a3-a0*a3)  # coefficient of (z+z^-1)=sqrt2
def tick(st):  # st: dict (x,rail)->z ; returns unnormalised (factor sqrt2 per tick)
    new = {}
    for (x, a), z in st.items():
        z = zmul(z, -x)                       # e^{-i pi x/4}
        for b in (0, 1):
            w = zneg(z) if (a == 1 and b == 1) else z
            key = (x+1, 0) if b == 0 else (x-1, 1)
            new[key] = zadd(new.get(key, (0, 0, 0, 0)), w)
    return {k: v for k, v in new.items() if any(v)}
def posw(st, k):
    d = {}
    for (x, a), z in st.items():
        p, q = nrm(z); o = d.get(x, (F(0), F(0)))
        d[x] = (o[0]+F(p, 2**k), o[1]+F(q, 2**k))
    return d
st = {(0, 0): (1, 0, 0, 0)}
hist = [st]
for _ in range(8): st = tick(st); hist.append(st)
w8 = posw(hist[8], 8)
R["C0_origin_weight_TICK8"] = [str(w8.get(0, (0, 0))[0]*256)+"/256", "sqrt2 coeff "+str(w8.get(0, (0, 0))[1])]
R["C0_total"] = [str(sum(v[0] for v in w8.values())), str(sum(v[1] for v in w8.values()))]
R["P2_c1_weight_exact_is_226_256"] = (w8.get(0, (0, 0)) == (F(226, 256), F(0)))
# W4 exact: after 4 ticks split into origin part (c=1) and rest (c=0), evolve each 4 more ticks
h4 = hist[4]
A = {k: v for k, v in h4.items() if k[0] == 0}; B = {k: v for k, v in h4.items() if k[0] != 0}
R["W4_origin_weight_after_tick4"] = str(posw(h4, 4).get(0, (F(0), F(0))))
for _ in range(4): A = tick(A); B = tick(B)
wa, wb = posw(A, 8).get(0, (F(0), F(0))), posw(B, 8).get(0, (F(0), F(0)))
tot = (wa[0]+wb[0], wa[1]+wb[1])
R["P5_W4_origin_exact"] = [str(tot[0]*256)+"/256", "sqrt2 coeff "+str(tot[1]), "c=1 part "+str(wa), "c=0 part "+str(wb)]
R["P5_W4_is_118_256"] = (tot == (F(118, 256), F(0)))
R["W4_exact_sites_TICK8"] = {str(x): str(v[0]*256) for x, v in sorted(w8.items())}
# ---------- numeric joint simulation on ring N
def ops(N, V):
    D = N*8
    def idx(x, a, m, c): return ((x % N)*2+a)*4+m*2+c
    Hc = np.array([[1, 1], [1, -1]])/np.sqrt(2)
    M = np.zeros((D, D), complex); H = np.zeros((D, D), complex); S = np.zeros((D, D)); CP = np.zeros((D, D)); FL = np.zeros((D, D)); RC = np.zeros((D, D))
    for x in range(N):
        xs = x if x <= N//2 else x-N   # signed site for V
        for a in (0, 1):
            for m in (0, 1):
                for c in (0, 1):
                    i = idx(x, a, m, c)
                    M[i, i] = np.exp(-1j*V(xs))
                    for b in (0, 1): H[idx(x, b, m, c), i] = Hc[b, a]
                    S[idx(x+(1 if a == 0 else -1), a, m, c), i] = 1
                    CP[idx(x, a, m ^ (a == 1), c), i] = 1
                    FL[idx(x, a ^ m, m, c), i] = 1
                    RC[idx(x, a, m, c ^ (x == 0)), i] = 1
    return dict(M=M, H=H, S=S, COPY=CP, FLIP=FL, REC=RC, T=S@H@M), idx
def pos(vecs, N):  # list of (prob, joint vec)
    p = np.zeros(N)
    for pr, v in vecs: p += pr*(abs(v)**2).reshape(N, 8).sum(1)
    return p
def run(word, O, vecs):
    for name in word: vecs = [(pr, O[name]@v) for pr, v in vecs]
    return vecs
def walker_ops(N, V):
    D = N*2; Hc = np.array([[1, 1], [1, -1]])/np.sqrt(2)
    M = np.zeros((D, D), complex); H = np.kron(np.eye(N), Hc); S = np.zeros((D, D))
    for x in range(N):
        xs = x if x <= N//2 else x-N
        for a in (0, 1):
            M[2*x+a, 2*x+a] = np.exp(-1j*V(xs)); S[2*((x+(1 if a == 0 else -1)) % N)+a, 2*x+a] = 1
    return S@H@M, S, H
def embed(w, N, m=0, c=0):
    v = np.zeros(N*8, complex); v.reshape(N*2, 4)[:, m*2+c] = w; return v
tol = 1e-12
N = 8; O, idx = ops(N, lambda x: 0.3*x)
R["P1_unitarity_max_dev"] = {k: float(abs(U.conj().T@U-np.eye(N*8)).max()) for k, U in O.items()}
R["P7_RECREC_identity_exact"] = bool((O["REC"]@O["REC"] == np.eye(N*8)).all())
stats = {k: dict(cases=0, qualify=0, fail=0, worst=0.0) for k in ("P3", "P4", "P4b", "P4c", "P4d", "P7b")}
fails = []
def note(k, dev, info):
    s = stats[k]; s["cases"] += 1; s["qualify"] += 1; s["worst"] = max(s["worst"], float(dev))
    if dev > tol:
        s["fail"] += 1
        if len(fails) < 40: fails.append([k, float(dev), info])
def starts(N):
    L = []
    w = np.zeros(2*N, complex); w[0] = 1; L.append(("origin+", [(1.0, w)]))
    w = np.zeros(2*N, complex); w[1] = 1; L.append(("origin-", [(1.0, w)]))
    for j in range(3):
        w = rng.normal(size=2*N)+1j*rng.normal(size=2*N); L.append(("pure_all_sites%d" % j, [(1.0, w/np.linalg.norm(w))]))
    w = rng.normal(size=2*N)+1j*rng.normal(size=2*N); w[0] = w[1] = 0; L.append(("pure_no_origin", [(1.0, w/np.linalg.norm(w))]))
    for j in range(2):
        pr = rng.dirichlet([1, 1, 1]); mix = []
        for q in pr:
            w = rng.normal(size=2*N)+1j*rng.normal(size=2*N); mix.append((float(q), w/np.linalg.norm(w)))
        L.append(("mixture_rank3_%d" % j, mix))
    return L
def outside(Tw, mix, s, t, N):
    P = np.zeros((2*N, 2*N)); P[0, 0] = P[1, 1] = 1; Q = np.eye(2*N)-P
    rho = sum(pr*np.outer(w, w.conj()) for pr, w in mix)
    for _ in range(s): rho = Tw@rho@Tw.conj().T
    rho = P@rho@P+Q@rho@Q
    for _ in range(t-s): rho = Tw@rho@Tw.conj().T
    return np.real(np.diag(rho)).reshape(N, 2).sum(1)
for N, tmax, nV in ((8, 24, 3), (32, 9, 2)):
    for iv in range(nV+2):
        if iv == 0: V = lambda x: 0.0; vn = "V=0"
        elif iv == 1: V = lambda x: np.pi*x/4; vn = "V=pi x/4"
        else:
            tab = rng.uniform(-np.pi, np.pi, size=N+1); V = (lambda tab: (lambda x: tab[x+N//2]))(tab); vn = "random%d" % iv
        O, idx = ops(N, V); Tw, Sw, Hw = walker_ops(N, V)
        for sn, mix in starts(N):
            ok = abs(sum(pr*np.vdot(w, w).real for pr, w in mix)-1) < 1e-12
            if not ok: continue
            j0 = [(pr, embed(w, N)) for pr, w in mix]
            cur = j0
            for t in range(0, tmax+1):
                if t > 0: cur = run(["T"], O, cur)
                after = run(["REC"], O, cur)
                p0, p1 = pos(cur, N), pos(after, N)
                c1 = sum(pr*(abs(v.reshape(N, 2, 2, 2)[:, :, :, 1])**2).sum() for pr, v in after)
                bad1 = sum(pr*(abs(v.reshape(N, 2, 2, 2)[1:, :, :, 1])**2).sum() for pr, v in after)
                bad2 = sum(pr*(abs(v.reshape(N, 2, 2, 2)[0, :, :, 0])**2).sum() for pr, v in after)
                note("P3", max(abs(p0-p1).max(), abs(c1-p0[0]), bad1, bad2), [N, vn, sn, t])
            for t in range(1, tmax+1):
                for s in range(0, t+1):
                    word = ["T"]*s+["REC"]+["T"]*(t-s)
                    ref = outside(Tw, mix, s, t, N)
                    d = abs(pos(run(word, O, j0), N)-ref).max()
                    note("P4" if 1 <= s < t else "P4d", d, [N, vn, sn, s, t])
                    if 1 <= s < t and (s in (1, t-1) or t == tmax):
                        j1 = [(pr, embed(w, N, 0, 1)) for pr, w in mix]
                        note("P4b", abs(pos(run(word, O, j1), N)-ref).max(), [N, vn, sn, s, t])
                        # entangled register: (|w,c=0> + |w2,c=1>)/sqrt2, walker marginal = mix of w,w2
                        w = mix[0][1]; w2 = rng.normal(size=2*N)+1j*rng.normal(size=2*N); w2 /= np.linalg.norm(w2)
                        je = [(1.0, (embed(w, N, 0, 0)+embed(w2, N, 0, 1))/np.sqrt(2))]
                        refe = outside(Tw, [(0.5, w), (0.5, w2)], s, t, N)
                        note("P4c", abs(pos(run(word, O, je), N)-refe).max(), [N, vn, sn, s, t])
                        ideal = pos(run(["T"]*t, O, j0), N)
                        note("P7b", abs(pos(run(["T"]*s+["REC", "REC"]+["T"]*(t-s), O, j0), N)-ideal).max(), [N, vn, sn, s, t])
R["stats"] = stats; R["first_failures"] = fails
# W4 float cross-check and how far W3 action is from ideal
O, idx = ops(32, lambda x: np.pi*x/4); j = [(1.0, embed(np.eye(64)[0].astype(complex), 32))]
R["W4_float"] = [float(pos(run(["T"]*4+["REC"]+["T"]*4, O, j), 32)[0]), float(pos(run(["T"]*8, O, j), 32)[0])]
aft = run(["T"]*8, O, j)[0][1].reshape(32, 2, 2, 2)
R["P2_bits_stay_0_weight_outside_m0c0"] = float((abs(aft)**2).sum()-(abs(aft[:, :, 0, 0])**2).sum())
# ---------- W5
N = 8; O, idx = ops(N, lambda x: 0.0); Tw, Sw, Hw = walker_ops(N, lambda x: 0.0)
P = np.zeros((2*N, 2*N)); P[0, 0] = P[1, 1] = 1
rho0 = Tw.conj().T@(P/2)@Tw
ev, U = np.linalg.eigh(rho0); mix = [(float(e), U[:, i]) for i, e in enumerate(ev) if e > 1e-14]
R["W5_start_rank_trace"] = [len(mix), float(sum(e for e, _ in mix))]
j0 = [(pr, embed(w, N)) for pr, w in mix]
def wmarg(vecs):
    r = np.zeros((2*N, 2*N), complex)
    for pr, v in vecs:
        A_ = v.reshape(2*N, 4); r += pr*A_@A_.conj().T
    return r
def mmarg(vecs): return [float(sum(pr*(abs(v.reshape(2*N, 2, 2)[:, m, :])**2).sum() for pr, v in vecs)) for m in (0, 1)]
a3 = run(["H", "S", "COPY"], O, j0)
R["P6a_marg_after_H_S_COPY_vs_ideal_1tick"] = float(abs(wmarg(a3)-Tw@rho0@Tw.conj().T).max())
R["P6a_marg_vs_P0_half"] = float(abs(wmarg(a3)-P/2).max())
R["W5_memory_weights_after_COPY"] = mmarg(a3)
ideal2 = Tw@Tw@rho0@Tw.conj().T@Tw.conj().T
flipw = np.kron(np.eye(N), np.array([[0, 1], [1, 0]]))
m3 = wmarg(a3)
R["P6b_FLIP_S_on_marginal_m0_vs_ideal2"] = float(abs(Sw@m3@Sw.T-ideal2).max())
R["P6b_FLIP_S_on_marginal_m1_vs_ideal2"] = float(abs(Sw@flipw@m3@flipw@Sw.T-ideal2).max())
fin = pos(run(["H", "S", "COPY", "FLIP", "S"], O, j0), N)
R["P6c_final_pos"] = {str(x if x <= N//2 else x-N): round(float(p), 15) for x, p in enumerate(fin) if p > 1e-14}
idp = np.real(np.diag(ideal2)).reshape(N, 2).sum(1)
R["P6d_ideal_pos"] = {str(x if x <= N//2 else x-N): round(float(p), 15) for x, p in enumerate(idp) if p > 1e-14}
R["P6e_noCOPY_minus_ideal"] = float(abs(pos(run(["H", "S", "FLIP", "S"], O, j0), N)-idp).max())
R["P6_extra_full_walker_state_final_vs_ideal2"] = float(abs(wmarg(run(["H", "S", "COPY", "FLIP", "S"], O, j0))-ideal2).max())
R["P6_extra_operator_order_reading_final_pos"] = {str(x if x <= N//2 else x-N): round(float(p), 15) for x, p in enumerate(pos(run(["S", "FLIP", "COPY", "S", "H"], O, j0), N)) if p > 1e-14}
with open(out, "x") as f: json.dump(R, f, indent=1)
print(json.dumps(R, indent=1))
