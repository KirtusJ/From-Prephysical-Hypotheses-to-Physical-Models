"""ZG2 challenger 1 program. Predicates fixed before first run (see notes.txt STEP 1):
P0 control; P1 B1; P2 B2; P3a-e B3; P4a-g B8; P5,P5b,P5c D2; P6 D3; P7 B5 on section-1 W.
Usage: python3 chal.py <seed> <outfile>   (refuses to overwrite outfile)
Conventions: vertex (x,a); index rail 0 = +1, rail 1 = -1. W = S H M. H[b,a]: h=+1 except (b,a)=(-1,-1).
Window: sites -L..L, L=16, non-periodic; all starts supported in |x|<=3, t<=10, so the edge is never reached.
"""
import sys, os, itertools, math, cmath
from fractions import Fraction as F
import numpy as np
from scipy.optimize import minimize_scalar

seed = int(sys.argv[1]); out = sys.argv[2]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
rng = np.random.default_rng(seed)
res = []
def rec(name, ok, info=""):
    res.append((name, bool(ok), info)); print(("PASS " if ok else "FAIL ") + name + " | " + str(info), flush=True)

L = 16; NS = 2 * L + 1; D = 2 * NS
def idx(x, a): return 2 * (x + L) + (0 if a == 1 else 1)
Hm = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
def Wmat(V):
    """V: function int->float. Returns D x D matrix (edge columns truncated)."""
    W = np.zeros((D, D), complex)
    for x in range(-L, L + 1):
        ph = cmath.exp(-1j * V(x))
        for ai, a in enumerate((1, -1)):
            for bi, b in enumerate((1, -1)):
                y = x + b
                if -L <= y <= L:
                    W[idx(y, b), idx(x, a)] += Hm[bi, ai] * ph
    return W
def h(b, a): return -1 if (b == -1 and a == -1) else 1
def pathsum(V, v0, t):
    """dict vertex -> (A, N) by explicit enumeration of histories"""
    Acc = {}
    for bs in itertools.product((1, -1), repeat=t):
        x, a = v0; g = 1
        for b in bs:
            g *= h(b, a) * cmath.exp(-1j * V(x)); x, a = x + b, b
        A, N = Acc.get((x, a), (0, 0)); Acc[(x, a)] = (A + g, N + 1)
    return Acc
def pos(vec2):  # vertex weights (len D) -> position weights
    return vec2.reshape(NS, 2).sum(1)
def binom_pos(t):
    B = np.zeros(NS)
    for k in range(t + 1): B[(2 * k - t) + L] = math.comb(t, k) / 2 ** t
    return B
def conv(B, q):
    o = np.zeros(NS)
    for i in range(NS):
        if q[i] == 0: continue
        for j in range(NS):
            if B[j] == 0: continue
            y = (i - L) + (j - L)
            if -L <= y <= L: o[y + L] += q[i] * B[j]
    return o
def rand_psi(real=False, sup=3):
    psi = np.zeros(D, complex)
    for x in range(-sup, sup + 1):
        for a in (1, -1):
            psi[idx(x, a)] = rng.normal() + (0 if real else 1j * rng.normal())
    return psi / np.linalg.norm(psi)
def rand_rho(sup=2, rank=3):
    rho = np.zeros((D, D), complex)
    p = rng.dirichlet(np.ones(rank))
    for k in range(rank):
        s = rand_psi(sup=sup); rho += p[k] * np.outer(s, s.conj())
    return rho

rtab = rng.normal(size=NS) * 2
pots = {"zero": lambda x: 0.0, "pi/4": lambda x: math.pi / 4 * x, "theta=1": lambda x: 1.0 * x,
        "random": lambda x: float(rtab[x + L]), "quad": lambda x: 0.37 * x * x}

# P0 control
W = Wmat(lambda x: math.pi * x); e = np.zeros(D, complex); e[idx(0, 1)] = 1
p3 = pos(abs(np.linalg.matrix_power(W, 3) @ e) ** 2)
ctrl = {x: round(float(p3[x + L]), 12) for x in range(-3, 4) if p3[x + L] > 1e-14}
rec("P0 control", ctrl == {-3: .125, -1: .125, 1: .625, 3: .125}, ctrl)

# P1
worst = 0; worstsum = 0; worstu = 0
for nm, V in pots.items():
    W = Wmat(V)
    # unitarity on interior columns/rows: (W^dag W) restricted to |x|<=L-1 must be identity
    G = W.conj().T @ W; inner = [idx(x, a) for x in range(-L + 1, L) for a in (1, -1)]
    worstu = max(worstu, abs(G[np.ix_(inner, inner)] - np.eye(len(inner))).max())
    G2 = W @ W.conj().T
    worstu = max(worstu, abs(G2[np.ix_(inner, inner)] - np.eye(len(inner))).max())
    for a0 in (1, -1):
        e = np.zeros(D, complex); e[idx(0, a0)] = 1
        for t in range(0, 11):
            psi = np.linalg.matrix_power(W, t) @ e
            Acc = pathsum(V, (0, a0), t); tot = 0
            chk = np.zeros(D, complex)
            for (x, a), (A, N) in Acc.items(): chk[idx(x, a)] = A / 2 ** (t / 2); tot += abs(A) ** 2 / 2 ** t
            worst = max(worst, abs(chk - psi).max()); worstsum = max(worstsum, abs(tot - 1))
rec("P1 B1 pathsum=2^{t/2}<v|W^t|v0>, sum=1, unitary", worst < 1e-10 and worstsum < 1e-10 and worstu < 1e-12,
    f"maxdev={worst:.2e} sumdev={worstsum:.2e} unitdev={worstu:.2e}")

# P2: count from vertex start: N_t per position = binomial; mixed: linear
ok = True
for a0 in (1, -1):
    for t in range(0, 11):
        Acc = pathsum(pots["random"], (0, a0), t); c = np.zeros(NS)
        for (x, a), (A, N) in Acc.items(): c[x + L] += N / 2 ** t
        ok &= abs(c - binom_pos(t)).max() < 1e-15
rec("P2 B2 count=binomial (vertex start, V random; N_t carries no V)", ok)

# P3
def posw(V, psi, t): return pos(abs(np.linalg.matrix_power(Wmat(V), t) @ psi) ** 2)
da = db = dc = 0; dd = 0; nd = 0
for trial in range(40):
    th = rng.uniform(0, 2 * math.pi); psi = rand_psi(); psr = rand_psi(real=True)
    for t in range(1, 9):
        da = max(da, abs(posw(lambda x: th * x, psi, t) - posw(lambda x: (th + math.pi) * x, psi, t)).max())
        db = max(db, abs(posw(pots["random"], psi, t) - posw(lambda x: pots["random"](x) + math.pi * x, psi, t)).max())
        dc = max(dc, abs(posw(lambda x: th * x, psr, t) - posw(lambda x: -th * x, psr, t)).max())
        d = abs(posw(lambda x: th * x, psi, t) - posw(lambda x: -th * x, psi, t)).max(); dd = max(dd, d)
rec("P3a B3 theta~theta+pi, complex starts on both parities (40 qualify: support -3..3)", da < 1e-10, f"maxdev={da:.2e}")
rec("P3b general V ~ V+pi x", db < 1e-10, f"maxdev={db:.2e}")
rec("P3c real starts theta~-theta (40 real starts)", dc < 1e-10, f"maxdev={dc:.2e}")
rec("P3d complex starts theta vs -theta differ somewhere (expected)", dd > 1e-3, f"maxdev={dd:.3e}")
e = np.zeros(D, complex); e[idx(0, 1)] = 1; de = 0
for t in range(1, 9): de = max(de, abs(posw(lambda x: 0.3 * x, e, t) - posw(lambda x: (0.3 + math.pi / 2) * x, e, t)).max())
rec("P3e theta vs theta+pi/2 differ from vertex start (expected)", de > 1e-3, f"maxdev={de:.3e}")
# extra, recorded: vertex start theta vs -theta (real) and theta vs pi/2-theta
dx = 0
for t in range(1, 9): dx = max(dx, abs(posw(lambda x: 0.3 * x, e, t) - posw(lambda x: (math.pi / 2 - 0.3) * x, e, t)).max())
rec("P3x (info, not fixed in advance) theta vs pi/2-theta from vertex start equal?", dx < 1e-10, f"maxdev={dx:.3e}")

# P4 read channels
def read_vertex(rho): return np.diag(np.diag(rho))
def read_site(rho):
    o = np.zeros_like(rho)
    for s in range(NS): o[2 * s:2 * s + 2, 2 * s:2 * s + 2] = rho[2 * s:2 * s + 2, 2 * s:2 * s + 2]
    return o
def read_basis(U):
    def f(rho):
        o = np.zeros_like(rho)
        for s in range(NS):
            blk = rho[2 * s:2 * s + 2, 2 * s:2 * s + 2]
            for k in range(2):
                u = U[:, k:k + 1]; o[2 * s:2 * s + 2, 2 * s:2 * s + 2] += (u.conj().T @ blk @ u)[0, 0] * (u @ u.conj().T)
        return o
    return f
def run(rho, W, t, read):
    for _ in range(t): rho = read(W @ rho @ W.conj().T)
    return rho
def rq(rho):
    q = pos(np.real(np.diag(rho))); r = np.array([2 * rho[2 * s, 2 * s + 1].real for s in range(NS)]); return q, r
def formula(q, r, t):
    f = conv(binom_pos(t - 1), r); o = conv(binom_pos(t), q)
    for y in range(-L + 1, L): o[y + L] += (f[y - 1 + L] - f[y + 1 + L]) / 2
    return o
Xb = np.array([[1, 1], [1, -1]]) / math.sqrt(2); Yb = np.array([[1, 1], [1j, -1j]]) / math.sqrt(2)
dev = 0; n_r0 = 0; n_rn = 0; dev0 = 0; mintv = 9; dY = 0; dXmax = 0; dYstate = 0
Wr = Wmat(pots["random"])
for trial in range(200):
    kind = trial % 4
    if kind == 0: rho = rand_rho()
    elif kind == 1: s = rand_psi(sup=2); rho = np.outer(s, s.conj())
    elif kind == 2:  # r=0 by construction: imaginary rail coherence only (pure), cross-site coherence kept
        s = np.zeros(D, complex)
        for x in range(-2, 3):
            c = rng.normal() + 1j * rng.normal(); m = rng.uniform(0, 1); sg = rng.choice([1, -1])
            s[idx(x, 1)] = c * m; s[idx(x, -1)] = c * 1j * sg * math.sqrt(1 - m * m)
        s /= np.linalg.norm(s); rho = np.outer(s, s.conj())
    else:  # mixed, diagonal in vertices plus cross-site coherences removed
        rho = read_vertex(rand_rho())
    q, r = rq(rho); is0 = abs(r).max() < 1e-14
    n_r0 += is0; n_rn += (not is0)
    for t in range(1, 7):
        pt = pos(np.real(np.diag(run(rho, Wr, t, read_vertex))))
        dev = max(dev, abs(pt - formula(q, r, t)).max())
        tv = 0.5 * abs(pt - conv(binom_pos(t), q)).sum()
        if is0: dev0 = max(dev0, tv)
        else: mintv = min(mintv, tv)
        py = pos(np.real(np.diag(run(rho, Wr, t, read_basis(Yb))))); dY = max(dY, abs(py - pt).max())
        px = pos(np.real(np.diag(run(rho, Wr, t, read_basis(Xb))))); dXmax = max(dXmax, abs(px - pt).max())
    dYstate = max(dYstate, abs(run(rho, Wr, 3, read_basis(Yb)) - run(rho, Wr, 3, read_vertex)).max())
rec("P4a B8 formula, 200 starts (mixed/pure), random V, t=1..6", dev < 1e-12, f"maxdev={dev:.2e}")
rec("P4b iff: r=0 -> count", dev0 < 1e-12, f"qualifying r=0 starts={n_r0}, maxTV={dev0:.2e}")
rec("P4b iff: r!=0 -> not count at every t=1..6", mintv > 0, f"r!=0 starts={n_rn}, minTV={mintv:.3e}")
# P4d
dS = 0; dSe = 0
for nm, V in pots.items():
    Wv = Wmat(V)
    for a0 in (1, -1):
        rho = np.zeros((D, D), complex); rho[idx(0, a0), idx(0, a0)] = 1
        for t in range(1, 7): dS = max(dS, abs(run(rho, Wv, t, read_site) - run(rho, Wv, t, read_vertex)).max())
rec("P4d site-only read == vertex read from single vertex (5 potentials x 2 rails, t<=6, full state)", dS < 1e-12, f"maxdev={dS:.2e}")
s = np.zeros(D, complex); s[idx(0, 1)] = s[idx(0, -1)] = 1 / math.sqrt(2); rho = np.outer(s, s.conj())
s2 = np.zeros(D, complex); s2[idx(0, 1)] = s2[idx(2, -1)] = 1 / math.sqrt(2); rho2 = np.outer(s2, s2.conj())
for t in range(1, 7):
    dSe = max(dSe, abs(run(rho2, Wr, t, read_site) - run(rho2, Wr, t, read_vertex)).max())
rec("P4e site-only read differs from vertex read for start (|0,+>+|2,->)/sqrt2 (r=0, two sites) (expected)", dSe > 1e-3, f"maxdev={dSe:.3e}")
rec("P4f X-basis complete record: different position distribution for some start (existential)", dXmax > 1e-3, f"maxdev={dXmax:.3e}")
rec("P4g Y-basis complete record: SAME position distribution as vertex read, all 200 starts, t=1..6", dY < 1e-12, f"pos maxdev={dY:.2e}; state maxdev at t=3={dYstate:.3e}")

# P5 exact in Z[zeta], zeta = e^{-i pi/4}, zeta^4=-1 ; element = 4 ints
def exact(t, v0=(0, 1)):
    acc = {}
    for bs in itertools.product((1, -1), repeat=t):
        x, a = v0; sg = 1; ex = 0
        for b in bs: sg *= h(b, a); ex += x; x, a = x + b, b
        ex %= 8
        if ex >= 4: ex -= 4; sg = -sg
        c, N = acc.get((x, a), ([0, 0, 0, 0], 0)); c = list(c); c[ex] += sg; acc[(x, a)] = (c, N + 1)
    sq = {}; ct = {}; irr = {}
    vs = {}; vc = {}
    for (x, a), (c, N) in acc.items():
        rat = sum(k * k for k in c); ir = 2 * (c[0] * c[1] + c[1] * c[2] + c[2] * c[3] - c[3] * c[0])  # |A|^2 = rat + ir*(sqrt2/2)
        sq[x] = sq.get(x, 0) + F(rat, 2 ** t); irr[x] = irr.get(x, 0) + ir; ct[x] = ct.get(x, 0) + F(N, 2 ** t)
        vs[(x, a)] = (F(rat, 2 ** t), ir); vc[(x, a)] = F(N, 2 ** t)
    return sq, irr, ct, vs, vc
info = {}; okagree = True; okv = True
for t in (1, 2, 3):
    sq, irr, ct, vs, vc = exact(t)
    okagree &= (sq == ct and all(v == 0 for v in irr.values()))
    okv &= all(vs[v] == (vc[v], 0) for v in vs)
rec("P5 D2 agree t=1..3 position level", okagree); rec("P5 D2 agree t=1..3 vertex level", okv)
sq, irr, ct, vs, vc = exact(4)
tv4 = sum(abs(sq[x] - ct[x]) for x in sq) / 2
rec("P5 D2 t=4 differ, site -2 6/16 vs 4/16, TV 1/8", sq != ct and sq[-2] == F(6, 16) and ct[-2] == F(4, 16) and tv4 == F(1, 8) and all(v == 0 for v in irr.values()),
    f"square={ {x: str(sq[x]) for x in sorted(sq)} } count={ {x: str(ct[x]) for x in sorted(ct)} } TV={tv4} irr={irr}")
sq, irr, ct, vs, vc = exact(8)
rec("P5 D2 t=8 origin 226/256 vs 70/256", sq[0] == F(226, 256) and ct[0] == F(70, 256) and irr[0] == 0, f"square0={sq[0]} (x256={sq[0]*256}) count0={ct[0]} irr0={irr[0]} full={ {x: str(sq[x]*256) for x in sorted(sq)} }")
# also start rail -1 (info)
sqm = exact(8, (0, -1))[0]; rec("P5 info: start (0,-1), t=8 origin x256", True, str(sqm[0] * 256))
def first_diff(th, a0=1):
    e = np.zeros(D, complex); e[idx(0, a0)] = 1
    for t in range(1, 9):
        if abs(posw(lambda x: th * x, e, t) - binom_pos(t)).max() > 1e-9: return t
    return None
rec("P5b theta=0 first difference at tick 3", first_diff(0.0) == 3, first_diff(0.0))
fd = {k: first_diff(k * math.pi / 24) for k in range(0, 48)}
agree3 = sorted(k for k, v in fd.items() if v != 3)
rec("P5c grid k*pi/24: first diff is tick 3 except k=6 mod 12", agree3 == [6, 18, 30, 42], f"k with first diff !=3: { {k: fd[k] for k in agree3} }")

# P6
N1 = {v: n for v, (A, n) in pathsum(pots["random"], (0, 1), 8).items()}; N2 = {v: n for v, (A, n) in pathsum(pots["quad"], (0, 1), 8).items()}
d6 = 0
for trial in range(20):
    psi = rand_psi()
    for t in range(1, 9): d6 = max(d6, abs(posw(lambda x: math.pi * x, psi, t) - posw(lambda x: 0.0, psi, t)).max())
rec("P6 D3 N_t independent of V; theta=pi == theta=0 from 20 random complex starts", N1 == N2 and d6 < 1e-10, f"maxdev={d6:.2e}")

# P7: W^m(k) = prod_{j=m..1} S(k-j theta) H ; S(k)=diag(e^{-ik}, e^{ik})
def Wk(m, th, k):
    Mx = np.eye(2, dtype=complex)
    for j in range(1, m + 1):
        kk = k - j * th; Mx = np.diag([cmath.exp(-1j * kk), cmath.exp(1j * kk)]) @ Hm @ Mx
    return Mx
def supnorm(m, th, sign):
    f = lambda k: -np.linalg.norm(Wk(m, th, k) + sign * np.eye(2), 2)
    ks = np.linspace(0, 2 * math.pi, 20001); vals = [f(k) for k in ks]; i = int(np.argmin(vals))
    r = minimize_scalar(f, bounds=(ks[max(i - 1, 0)], ks[min(i + 1, 20000)]), method="bounded", options={"xatol": 1e-13})
    return -min(r.fun, vals[i])
fails = []; rows = []
for m in range(1, 13):
    for n in range(1, m + 1):
        if math.gcd(n, m) != 1: continue
        th = 2 * math.pi * n / m
        if m % 2 == 0: got = supnorm(m, th, +1); want = 2 * 2 ** (-m / 4)
        else: got = supnorm(2 * m, th, -1); want = 2 * 2 ** (-m / 2)
        rows.append((m, n, got, want))
        if abs(got - want) > 1e-8: fails.append((m, n, round(got, 10), round(want, 10)))
rec("P7 B5 norms on section-1 W, m<=12, all coprime n", not fails, f"instances={len(rows)} fails={fails[:12]}")
# info: opposite sign for comparison
alt = []
for (m, n) in [(2, 1), (4, 1), (8, 1), (1, 1), (3, 1)]:
    th = 2 * math.pi * n / m
    alt.append((m, n, round(supnorm(m if m % 2 == 0 else 2 * m, th, -1 if m % 2 == 0 else +1), 8)))
rec("P7 info: opposite-sign norms (m,n,value)", True, alt)

with open(out, "x") as fh:
    fh.write(f"argv={sys.argv}\n")
    for n_, ok_, inf_ in res: fh.write(f"{'PASS' if ok_ else 'FAIL'}\t{n_}\t{inf_}\n")
print("FAILED:", [n_ for n_, ok_, _ in res if not ok_])
