"""Independent check of Neon's PR 321 reply to 7b0fd75 (note sha 775f39ee..., zip scripts by sha in README).
Map cell: none (principal's request; matched-contact work is Director Codex's lane).
Predicates fixed before the first run:
 Q1 (sec 3) Neon's closed forms shift = -i tan^2(th) sinE/(cosE-cosK), ratio = 1 + tan^2(th)(cosE-1)/(cosE-cosK)
    equal the script's a_e/A_d and (b_e - a_e B_d/A_d)/b_o exactly (difference simplifies to 0 at random rational points, exact).
 Q2 (sec 3) P/theta^2 at beta=kappa=1 stays bounded as theta -> 0: values at theta = 0.05, 0.025, 0.0125 differ by < 10% successive (informational convergence; the threshold is a convergence reading, not a basis claim).
 Q3 (sec 4) the table's nu_ideal (exact-gate Trotter) values 0.219284, 0.217725, 0.217206 reproduce to 1e-6.
 Q4 (sec 4) the dt=0.025 error 9.08e-4 is not a dt effect alone: with SK depth 4 at dt=0.025 the error is >= 2e-3 (tests 'continuum trend' reading).
 Q5 (sec 5) W3^k != I for every proper divisor k of 18 and W3^18 = I (period exactly 18).
 Q6 (sec 5) distinct eigenvalues of W3 counted by index mod 18 (branch-safe) is 13.
 Q7 (sec 5) Loschmidt echo of the one-plaquette state under W3 is 1/81 at tick 6, 1/3 at tick 12, 1 at tick 18 (to 1e-12).
 Q8 (sec 5) 'permanently below 0.0822': max Loschmidt under W6 over ticks 1..20000 stays below 0.0822.
 Q9 (sec 5) table rows g^2 = 1.8, 3.0: Delta_glue, flux gaps, W11, W12 reproduce to the printed digits (half-unit window).
 Q10 (sec 5) 2x2: Delta_glue(1.0) == Delta_glue(3.0) to 1e-9; 2x3: they differ by > 1e-3.
"""
import sys, os, numpy as np, sympy as sp
from fractions import Fraction
from scipy.linalg import expm
sys.path.insert(0, sys.argv[1]); out = sys.argv[2]
import importlib.util
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(sys.argv[1], n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
R = {}
f = open(out, 'x')
def rec(k, ok, msg): R[k] = ok; print(f"{k} {'PASS' if ok else 'FAIL'}: {msg}", file=f, flush=True); print(k, ok, msg)

# ---- Q1: rebuild the script's symbolic objects (same construction) ----
s, z, w, uK, cs = sp.symbols('s z w uK c')
def reduce_c(expr):
    p = sp.Poly(sp.expand(expr), cs); res = 0
    for (deg,), co in p.terms(): res += co * (cs if deg % 2 else 1) * (1 - s**2) ** (deg // 2)
    return sp.expand(res)
C = sp.Matrix([[cs, -sp.I*s], [-sp.I*s, cs]]); W0 = sp.diag(uK, w, 1/w, 1/uK) * sp.kronecker_product(C, C)
M = z*sp.eye(4) - W0; detM = reduce_c(sp.cancel(M.det(method='berkowitz'))); adj = M.adjugate(method='berkowitz')
xe = adj * ((z*sp.eye(4)+W0)*sp.Matrix([0,1,-1,0])); xo = adj * ((z*sp.eye(4)+W0)*sp.Matrix([0,-w,1,0]))
Fe = sp.cancel(reduce_c(xe[1]-xe[2])/(2*detM)); Fo = sp.cancel(reduce_c(-xo[1]/w+xo[2])/(2*detM))
ne, de = sp.fraction(Fe); no, do = sp.fraction(Fo); noc = sp.expand(sp.cancel(no*de/do))
pd, pe, po = sp.Poly(de, w), sp.Poly(ne, w), sp.Poly(noc, w)
A, Bd = pd.nth(2), pd.nth(1); ae, be, bo = pe.nth(2), pe.nth(1), po.nth(1)
shift_s = ae/A; ratio_s = (be - ae*Bd/A)/bo
# exact rational points: s = 2t/(1+t^2) gives c = (1-t^2)/(1+t^2); z, uK on unit circle via rational Cayley
bad = 0; npts = 0
import random; random.seed(7)
for _ in range(12):
    t = sp.Rational(random.randint(1, 9), random.randint(10, 19)); sv = 2*t/(1+t**2); cv = (1-t**2)/(1+t**2)
    a = sp.Rational(random.randint(1, 30), 7); b = sp.Rational(random.randint(1, 30), 11)
    zv = (1+sp.I*a)/(1-sp.I*a); uv = (1+sp.I*b)/(1-sp.I*b)
    cosE, sinE = sp.re(sp.expand_complex(zv)), sp.im(sp.expand_complex(zv)); cosK = sp.re(sp.expand_complex(uv))
    tan2 = sv**2/cv**2
    sh_n = -sp.I*tan2*sinE/(cosE-cosK); ra_n = 1 + tan2*(cosE-1)/(cosE-cosK)
    d1 = sp.simplify(shift_s.subs({s: sv, z: zv, uK: uv}) - sh_n); d2 = sp.simplify(ratio_s.subs({s: sv, z: zv, uK: uv}) - ra_n)
    npts += 1; bad += (d1 != 0) + (d2 != 0)
rec('Q1', bad == 0, f"closed forms vs script coefficients at {npts} exact rational points: {bad} non-zero differences")

# ---- Q2: P/theta^2 at beta=kappa=1, smaller theta (Neon's numeric recipe) ----
fA, fB, fae, fbe, fbo = [sp.lambdify((s, z, uK), e, 'mpmath') for e in (A, Bd, ae, be, bo)]
import mpmath as mp; mp.mp.dps = 40
def Pc(th):
    th = mp.mpf(th); cv, sv = mp.cos(th), mp.sin(th); K = q = th
    E = mp.acos(cv*mp.cos(K/2+q)) + mp.acos(cv*mp.cos(K/2-q)); zv = mp.exp(1j*E)*(1+mp.mpf('1e-25')); uv = mp.exp(1j*K)
    Av, Bv = fA(sv, zv, uv), fB(sv, zv, uv); disc = mp.sqrt(Bv**2-4*Av**2)
    w1, w2 = (-Bv+disc)/(2*Av), (-Bv-disc)/(2*Av); wi, wo = (w1, w2) if abs(w1) < abs(w2) else (w2, w1)
    I0 = 1/(Av*(wi-wo)); Fo_ = fbo(sv, zv, uv)*I0; Fe_ = fae(sv, zv, uv)/Av + (fbe(sv, zv, uv)-fae(sv, zv, uv)*Bv/Av)*I0
    de_ = mp.atan2(1, (1+mp.im(Fe_))/mp.re(Fe_)); do_ = mp.atan2(1, (1+mp.im(Fo_))/mp.re(Fo_))
    return mp.sin(de_-do_)**2, mp.im(Fo_)
vals = []
for th in ['0.4', '0.05', '0.025', '0.0125', '0.00625']:
    P, imfo = Pc(th); vals.append(P/mp.mpf(th)**2); print(f"  th={th}: P={mp.nstr(P,12)} P/th^2={mp.nstr(vals[-1],10)} ImFo={mp.nstr(imfo,3)}", file=f)
rel = [abs(vals[i+1]-vals[i])/vals[i] for i in range(1, len(vals)-1)]
rec('Q2', all(r < 0.10 for r in rel[1:]), f"P/theta^2 = {[mp.nstr(v,8) for v in vals]}; successive relative changes {[mp.nstr(r,3) for r in rel]}")

# ---- Q3, Q4: Schwinger mu8 budget ----
m8 = load('replay_fixed_alphabet_mu8_schwinger')
L, mm, g2h, T = 10, 0.5, 1.0, 2.0
basis, links, idx = m8.build_open_chain_sector(L, (0,)*L); dim = len(basis)
dM = np.array([sum(((-1)**x)*fb[x] for x in range(L)) for fb in basis], float); dE = np.array([sum(e*e for e in l) for l in links], float)
H = np.diag(mm*dM + g2h*dE).astype(complex)
for x in range(L-1):
    for i, fb in enumerate(basis):
        if fb[x] != fb[x+1]:
            fn = list(fb); fn[x], fn[x+1] = fb[x+1], fb[x]; H[idx[tuple(fn)], i] -= 1.0
psi0 = np.zeros(dim, complex); psi0[idx[tuple(x % 2 for x in range(L))]] = 1
pop = np.array([sum(fb[x] if x % 2 == 0 else 1-fb[x] for x in range(L))/L for fb in basis])
nu_ex = np.real(np.vdot(*(lambda p: (p, pop*p))(expm(-1j*H*T)@psi0)))
def layer(bonds, U2):
    U = np.eye(dim, dtype=complex)
    for x in bonds:
        Ux = np.zeros((dim, dim), complex)
        for i, fb in enumerate(basis):
            if fb[x] == fb[x+1]: Ux[i, i] = 1
            else:
                fn = list(fb); fn[x], fn[x+1] = fb[x+1], fb[x]; j = idx[tuple(fn)]
                Ux[i, i], Ux[j, i] = (U2[0, 0], U2[1, 0]) if fb[x] == 1 else (U2[1, 1], U2[0, 1])
        U = Ux @ U
    return U
def nu_of(Ub, phM, phE, n):
    Wst = layer(range(1, L-1, 2), Ub) @ layer(range(0, L-1, 2), Ub) @ np.diag(np.exp(-1j*phM*dM)) @ np.diag(np.exp(-1j*phE*dE))
    p = np.linalg.matrix_power(Wst, n) @ psi0; return np.real(np.vdot(p, pop*p))
mats, vecs, hc = m8.build_base_net()
def skc(U, d):
    if d == 0:
        qv = np.array([U[0,0].real, U[0,0].imag, U[0,1].real, U[0,1].imag]); k = int(np.argmax(np.abs(vecs@qv))); return mats[k], int(hc[k])
    Up, hp = skc(U, d-1); V, Wm = m8.gc_decompose(U@Up.conj().T); Vc, hV = skc(V, d-1); Wc, hW = skc(Wm, d-1)
    return Vc@Wc@Vc.conj().T@Wc.conj().T@Up, 2*hV+2*hW+hp
def dist(U, V):  # operator-norm distance up to sign
    return min(np.linalg.norm(U-V, 2), np.linalg.norm(U+V, 2))
print(f"  nu_exact={nu_ex:.6f}", file=f)
ideal_tab = {0.1: 0.219284, 0.05: 0.217725, 0.025: 0.217206}; okq3 = True
for dt, d in [(0.1, 4), (0.05, 4), (0.025, 5), (0.025, 4), (0.025, 3)]:
    n = int(round(T/dt)); Ub_t = np.array([[np.cos(dt), 1j*np.sin(dt)], [1j*np.sin(dt), np.cos(dt)]])
    Um_t = np.diag([np.exp(-1j*mm*dt), np.exp(1j*mm*dt)]); Ue_t = np.diag([np.exp(-1j*g2h*dt), np.exp(1j*g2h*dt)])
    nid = nu_of(Ub_t, mm*dt, g2h*dt, n)
    Ub, hb = skc(Ub_t, d); Um, _ = skc(Um_t, d); Ue, _ = skc(Ue_t, d)
    if np.real(np.trace(Ub_t.conj().T@Ub)) < 0: Ub = -Ub
    if np.real(np.trace(Um_t.conj().T@Um)) < 0: Um = -Um
    if np.real(np.trace(Ue_t.conj().T@Ue)) < 0: Ue = -Ue
    nc = nu_of(Ub, -np.angle(Um[0,0]), -np.angle(Ue[0,0]), n)
    # what a faithful use of the compiled M,E gates would need: off-diagonal size
    offM, offE = abs(Um[0,1]), abs(Ue[0,1])
    print(f"  dt={dt} SK={d} Hcnt={hb}: eps_b={dist(Ub,Ub_t):.3e} eps_M={dist(Um,Um_t):.3e} eps_E={dist(Ue,Ue_t):.3e} |offdiag M,E|={offM:.2e},{offE:.2e} nu_ideal={nid:.6f} nu_c={nc:.6f} err={abs(nc-nu_ex):.3e} trotter_err={abs(nid-nu_ex):.3e}", file=f, flush=True)
    if d == {0.1: 4, 0.05: 4, 0.025: 5}[dt] and abs(nid - ideal_tab[dt]) > 1e-6: okq3 = False
    if dt == 0.025 and d == 4: err4 = abs(nc-nu_ex)
rec('Q3', okq3, "nu_ideal of the table reproduced (see lines above)")
rec('Q4', err4 >= 2e-3, f"dt=0.025 at SK depth 4: err={err4:.3e}")

# ---- Q5..Q10: 2+1D ----
g = load('replay_2d_z3_gauge_2x3')
from collections import deque
def sector(Lx, Ly, seed):
    hl, vl, pl, gauss, wind, sh = g.make_torus(Lx, Ly); P = len(pl)
    seen = {seed: 0}; sts = [seed]; qq = deque([seed])
    while qq:
        e = qq.popleft()
        for p in range(P):
            for sg in (1, -1):
                en = sh(e, p, sg)
                if en not in seen: seen[en] = len(sts); sts.append(en); qq.append(en)
    n = len(sts); HE = np.diag([sum(v != 0 for v in e) for e in sts]).astype(float)
    Bs = []
    for p in range(P):
        Bp = np.zeros((n, n))
        for i, e in enumerate(sts): Bp[seen[sh(e, p, 1)], i] += 1; Bp[seen[sh(e, p, -1)], i] += 1
        Bs.append(Bp)
    W12 = np.zeros((n, n))
    for i, e in enumerate(sts): W12[seen[sh(sh(e, 0, 1), 1, 1)], i] += 1; W12[seen[sh(sh(e, 0, -1), 1, -1)], i] += 1
    return sts, seen, HE, sum(Bs), Bs, W12, hl, vl, sh
nL = 2*3*2
st, sn, HE, HB, Bs, W12, hl, vl, sh = sector(3, 2, (0,)*12)
W3 = expm(1j*(2*np.pi/9)*HB) @ expm(-1j*(2*np.pi/3)*HE); W6 = expm(1j*(np.pi/3)*HB) @ expm(-1j*(2*np.pi/3)*HE)
I = np.eye(len(st)); devs = {k: np.max(np.abs(np.linalg.matrix_power(W3, k)-I)) for k in (1, 2, 3, 6, 9, 18)}
rec('Q5', all(devs[k] > 1e-6 for k in (1, 2, 3, 6, 9)) and devs[18] < 1e-10, f"max|W3^k - I| = { {k: float('%.3g' % v) for k, v in devs.items()} }")
ev = np.linalg.eigvals(W3); ix = np.round(np.angle(ev)*18/(2*np.pi)); off = np.max(np.abs(np.angle(ev)*18/(2*np.pi)-ix))
rec('Q6', len(set(int(v) % 18 for v in ix)) == 13 and off < 1e-8, f"distinct by index mod 18: {len(set(int(v)%18 for v in ix))}; max distance from an 18th root (in index units) {off:.2e}")
psi = np.zeros(len(st), complex); psi[sn[sh((0,)*12, 0, 1)]] = 1
le = {k: abs(np.vdot(psi, np.linalg.matrix_power(W3, k)@psi))**2 for k in (6, 12, 18)}
rec('Q7', abs(le[6]-1/81) < 1e-12 and abs(le[12]-1/3) < 1e-12 and abs(le[18]-1) < 1e-12, f"LE(6,12,18) = {le}")
# Q8 long horizon via eigendecomposition of W6 (unitary)
ev6, V6 = np.linalg.eig(W6); c = np.linalg.solve(V6, psi); a = np.conj(V6.T@np.conj(psi)) if False else None
Q, _ = np.linalg.qr(V6)  # not orthonormal-eigen in general if degenerate; use Schur instead
from scipy.linalg import schur
Tm, Z = schur(W6, output='complex'); lam = np.diag(Tm)
offT = np.max(np.abs(np.triu(Tm, 1)))
amp = np.abs(Z.conj().T@psi)**2
ks = np.arange(1, 20001); LE = np.abs(np.exp(1j*np.outer(ks, np.angle(lam)))@amp)**2
first_over = int(ks[np.argmax(LE > 0.0822)]) if np.any(LE > 0.0822) else None
rec('Q8', first_over is None, f"Schur off-diagonal max {offT:.1e}; max LE over 1..24 = {LE[:24].max():.4f}, over 1..20000 = {LE.max():.4f} at tick {int(ks[LE.argmax()])}; first tick above 0.0822: {first_over}")
nd = {r: len(np.unique(np.round(np.angle(np.linalg.eigvals(W6)), r))) for r in (4, 5, 6, 7, 8, 9)}
print(f"  W6 distinct-eigenvalue count by rounding decimals: {nd}", file=f)
# Q9 table rows
_, _, HE10, HB10, *_ = sector(3, 2, tuple(1 if i in [hl(x, 0) for x in range(3)] else 0 for i in range(12)))
_, _, HE01, HB01, *_ = sector(3, 2, tuple(1 if i in [vl(0, y) for y in range(2)] else 0 for i in range(12)))
tab = {1.8: (1.630, 0.59851, 1.19167, 0.49383, 0.31552), 3.0: (5.071, 2.72457, 4.26533, 0.12173, 0.01793),
       0.4: (14.500, 0.00005, 0.00541, 0.99964, 0.99940), 4.5: (8.485, 4.42196, 6.69580, 0.05130, 0.00309)}
okq9 = True
for g2, row in tab.items():
    e0, v0 = np.linalg.eigh(g2/2*HE - 1/g2*HB); e10 = np.linalg.eigvalsh(g2/2*HE10 - 1/g2*HB10); e01 = np.linalg.eigvalsh(g2/2*HE01 - 1/g2*HB01)
    gs = v0[:, 0]; w11 = gs@Bs[0]@gs/2; w12 = gs@W12@gs/2
    got = (e0[1]-e0[0], e01[0]-e0[0], e10[0]-e0[0], w11, w12)
    dec = (3, 5, 5, 5, 5); hit = [abs(Fraction(repr(float(gv))) - Fraction(str(rv))) <= Fraction(1, 2*10**d) for gv, rv, d in zip(got, row, dec)]
    print(f"  g2={g2}: got Dglue={got[0]:.6f} Dfy={got[1]:.6f} Dfx={got[2]:.6f} W11={got[3]:.6f} W12={got[4]:.6f}; table {row}; match {hit}; e0[1..3]={e0[1:4]-e0[0]}", file=f)
    if g2 in (1.8, 3.0) and not all(hit): okq9 = False
rec('Q9', okq9, "rows g^2 = 1.8, 3.0 against the table at printed digits (Delta_glue read as first excited level of the trivial sector; other g^2 rows informational)")
# Q10 2x2 coincidence
s22, _, HE22, HB22, *_ = sector(2, 2, (0,)*8)
gl = lambda HE_, HB_, g2: (lambda e: e[1]-e[0])(np.linalg.eigvalsh(g2/2*HE_ - 1/g2*HB_))
d22 = (gl(HE22, HB22, 1.0), gl(HE22, HB22, 3.0)); d23 = (gl(HE, HB, 1.0), gl(HE, HB, 3.0))
rec('Q10', abs(d22[0]-d22[1]) < 1e-9 and abs(d23[0]-d23[1]) > 1e-3, f"2x2 (dim {len(s22)}): {d22}; 2x3: {d23}")
print("SUMMARY", {k: v for k, v in R.items()}, file=f); f.close()
