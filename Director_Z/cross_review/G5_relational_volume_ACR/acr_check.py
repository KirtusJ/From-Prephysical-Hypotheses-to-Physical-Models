"""ACR Z5 on "What can volume measurements distinguish in quantum cosmology?" (source sha256 28e38e47...2aa6).
Director Z5's own check of the manuscript's computed statements. Predicates fixed before the first run.
Each is "the manuscript's stated value or inequality is reproduced". Expect True for all; any False is kept.

 S3a  kinetic bracket sum(l_i'^2) - (sum l_i')^2 = (2/3)(-x'^2 + |y'|^2) for an explicit orthonormal e      (sympy)
 S3b  Legendre transform of L gives C = (6 pi G/V)(-px^2 + |py|^2 + ptau^2) times N                         (sympy)
 S4a  e^{mu x} Theta_mu e^{-mu x} = hbar^2(-d^2 + mu^2)                                                   (sympy)
 S5a  g_b: norm 1; rho_0 formula; Pr{|x-t|<=b} = 1/2 + 1/pi; variance b^2                                  (sympy)
 S5b  centroid speed at b|mu| = 1 is < 3/sqrt(13)                                                          (mpmath)
 S5c  phase separation in [2+sqrt5-sqrt13, 2) on I x J; int_I w > 1/32; int_J w > 3/32; centre gap > 3/(2048 pi)
 S5d  Pr_0 - Pr_mu on |x-2| <= 2^-15 exceeds 1/(2^24 pi) (direct quadrature of both densities)              (mpmath)
 S5e  |psi| <= 2/sqrt(2 pi), |psi'| <= 4/sqrt(2 pi) bounds: int w = 1, int k w = 2                          (sympy)
 S9a  v_x^2 - |v_y|^2 = 1 - mu^2/omega^2 ; G(v) = 1/2 + mu^2/(2(2k^2+mu^2))                                 (sympy)
 S9b  marked modes: omega = 4/5 both, v = 5/4 both, shape speeds 3/4 and sqrt(109)/4, integrand 25/29       (sympy)
 S9c  |grad G| <= 1 and |d G(lambda u)/d log lambda| <= 1/2 on 200000 random u in R^3 (seed 20261204); maxima reported
 S10a omega difference bound (6) on a grid; gamma formula
 A1   appendix aperture: 0.1792553539 (initial), flat c = t = 15 equal, scan deficit 0.0008493029, 0.1780172418 at c = 12.2,
      same number after j-transport of source/weights with physical kernel, 0.1148782398 with canonical j aperture
 A2   appendix eight outcomes: sum to 1 (both), mu = 2 with r'^2 = r^2 + 4 equal to flat, unchanged radii max discrepancy 0.0711480464
 A2n  (note, not a manuscript claim) in A2 the embedded comparator has the same allowed modes and frequencies as the flat
      one, so its agreement is by construction; reported as allowed-set and frequency equality True/False.
Printed values are to 10 decimals; "reproduced" means agreement to 5e-11 with the manuscript's printed number.
Exit 0 iff all True. Refuses to overwrite its result file. Command: python3 acr_check.py (no arguments)
"""
import json, sys, math, itertools
import numpy as np, sympy as sp, mpmath as mp
R = {}; V = {}
# S3a
xd, y1, y2 = sp.symbols('xd y1 y2', real=True)
e = sp.Matrix([[1/sp.sqrt(2), 1/sp.sqrt(6)], [-1/sp.sqrt(2), 1/sp.sqrt(6)], [0, -2/sp.sqrt(6)]])
l = [xd/3 + sp.sqrt(sp.Rational(2, 3))*(e[i, 0]*y1 + e[i, 1]*y2) for i in range(3)]
R["S3a"] = sp.simplify(sum(a**2 for a in l) - sum(l)**2 - sp.Rational(2, 3)*(-xd**2 + y1**2 + y2**2)) == 0
# S3b
Vv, G, N, td, px, py1, py2, pt = sp.symbols('V G N td p_x p_y1 p_y2 p_t', positive=True)
L = Vv/(24*sp.pi*G*N)*(-xd**2 + y1**2 + y2**2 + td**2)
mom = {q: sp.diff(L, q) for q in (xd, y1, y2, td)}
sol = sp.solve([mom[xd]-px, mom[y1]-py1, mom[y2]-py2, mom[td]-pt], [xd, y1, y2, td], dict=True)[0]
H = (px*xd + py1*y1 + py2*y2 + pt*td - L).subs(sol)
R["S3b"] = sp.simplify(H - N*6*sp.pi*G/Vv*(-px**2 + py1**2 + py2**2 + pt**2)) == 0 and sp.simplify(sol[xd] + 12*sp.pi*G*N*px/Vv) == 0
# S4a
x, mu, hb = sp.symbols('x mu hbar', real=True); f = sp.Function('f')(x)
psi = sp.exp(-mu*x)*f
Th = -hb**2*sp.exp(-2*mu*x)*sp.diff(sp.exp(2*mu*x)*sp.diff(psi, x), x)
R["S4a"] = sp.simplify(sp.exp(mu*x)*Th - hb**2*(-sp.diff(f, x, 2) + mu**2*f)) == 0
# S5a
k, b, u = sp.symbols('k b u', positive=True); ur = sp.symbols('ur', real=True)
norm = sp.integrate((2*b**sp.Rational(3, 2)*k*sp.exp(-b*k))**2, (k, 0, sp.oo))
amp = sp.integrate(2*b**sp.Rational(3, 2)*k*sp.exp(-k*(b - sp.I*ur)), (k, 0, sp.oo), conds='none')/sp.sqrt(2*sp.pi)
rho = sp.simplify(amp*sp.conjugate(amp)); rho0 = 2*b**3/(sp.pi*(b**2 + ur**2)**2)
pr = sp.integrate(rho0, (ur, -b, b)); var = sp.integrate(ur**2*rho0, (ur, -sp.oo, sp.oo))
R["S5a"] = bool(sp.simplify(norm - 1) == 0 and sp.simplify(rho - rho0) == 0 and sp.simplify(pr - (sp.Rational(1, 2) + 1/sp.pi)) == 0 and sp.simplify(var - b**2) == 0)
# S5b
mp.mp.dps = 30
speed = mp.quad(lambda q: 4*q**2*mp.e**(-2*q)*q/mp.sqrt(q*q + 1), [0, 1, 5, mp.inf]); V["S5b_speed"] = float(speed); V["S5b_3_over_sqrt13"] = 3/math.sqrt(13)
R["S5b"] = bool(speed < 3/mp.sqrt(13))
# S5c
th = lambda kk: 2*(kk - mp.sqrt(kk*kk + 1)); w = lambda kk: kk*mp.e**(-kk)
smin = th(mp.mpf(3)/2) - th(mp.mpf(1)/2); smax = th(2) - th(mp.mpf(1)/4)
iI = mp.quad(w, [0.25, 0.5]); iJ = mp.quad(w, [1.5, 2])
re = mp.quad(lambda kk: w(kk)*mp.cos(th(kk)), [0, 1, 4, 20, mp.inf]); im = mp.quad(lambda kk: w(kk)*mp.sin(th(kk)), [0, 1, 4, 20, mp.inf])
gap_c = 2/mp.pi*(1 - (re*re + im*im))
V.update(S5c_sep_min=float(smin), S5c_sep_max=float(smax), S5c_intI=float(iI), S5c_intJ=float(iJ), S5c_centre_gap=float(gap_c), S5c_bound=float(3/(2048*mp.pi)))
R["S5c"] = bool(abs(smin - (2 + mp.sqrt(5) - mp.sqrt(13))) < 1e-25 and smin > mp.mpf(3)/5 and smax < 2 and 1 - mp.cos(smin) > mp.mpf(1)/8 and 1 - mp.cos(smax) > mp.mpf(1)/8 and iI > mp.mpf(1)/32 and iJ > mp.mpf(3)/32 and gap_c > 3/(2048*mp.pi))
# S5d
def rho_mu(xx, t=2):
    ph = lambda kk: kk*xx - t*mp.sqrt(kk*kk + 1)
    a = mp.quad(lambda kk: w(kk)*mp.cos(ph(kk)), [0, 1, 4, 20, mp.inf]); c = mp.quad(lambda kk: w(kk)*mp.sin(ph(kk)), [0, 1, 4, 20, mp.inf])
    return 2/mp.pi*(a*a + c*c)
h = mp.mpf(2)**-15
p0 = mp.quad(lambda xx: 2/(mp.pi*(1 + (xx - 2)**2)**2), [2 - h, 2 + h]); pm = mp.quad(rho_mu, [2 - h, 2 + h])
V.update(S5d_diff=float(p0 - pm), S5d_bound=float(1/(mp.mpf(2)**24*mp.pi)))
R["S5d"] = bool(p0 - pm > 1/(mp.mpf(2)**24*mp.pi))
# S5e
R["S5e"] = bool(sp.integrate(k*sp.exp(-k), (k, 0, sp.oo)) == 1 and sp.integrate(k*k*sp.exp(-k), (k, 0, sp.oo)) == 2)
# S9a
kk, ss, m = sp.symbols('k s mu', positive=True); om2 = kk**2 + m**2 - ss**2
Gv = (1 + ss**2/om2)/(1 + (kk**2 + ss**2)/om2)
R["S9a"] = bool(sp.simplify((kk**2 - ss**2)/om2 - (1 - m**2/om2)) == 0 and sp.simplify(Gv - (sp.Rational(1, 2) + m**2/(2*(2*kk**2 + m**2)))) == 0)
# S9b
r0 = sp.Rational(3, 5); r1 = sp.sqrt(4 + r0**2); o0 = sp.sqrt(1 - r0**2); o1 = sp.sqrt(1 + 4 - r1**2)
R["S9b"] = bool(o0 == sp.Rational(4, 5) and o1 == sp.Rational(4, 5) and 1/o0 == sp.Rational(5, 4) and r0/o0 == sp.Rational(3, 4) and sp.simplify(r1/o1 - sp.sqrt(109)/4) == 0 and sp.Rational(4)/(o1**2 + 4) == sp.Rational(25, 29))
# S9c
rng = np.random.default_rng(20261204); uu = rng.normal(size=(200000, 3))*rng.exponential(2.0, size=(200000, 1))
n2 = 1 + (uu**2).sum(1); a = (uu[:, 1:]**2).sum(1); ux = uu[:, 0]
gx = 2*ux*(1 + a)/n2**2; gy = 2*ux**2*np.sqrt(a)/n2**2; gn = np.sqrt(gx**2 + gy**2); dil = 2*ux**2/n2**2
V.update(S9c_max_grad=float(gn.max()), S9c_max_dilation=float(dil.max()))
R["S9c"] = bool(gn.max() <= 1 and dil.max() <= 0.5)
# S10a
ok = True
for a_, b_, S_, m_ in itertools.product([0.5, 1, 2], [2.5, 4], [0.1, 0.3, 0.49], [0, 0.5, 2]):
    bd = S_**2/(math.sqrt(a_*a_ + m_*m_) + math.sqrt(a_*a_ + m_*m_ - S_*S_))
    for kq in np.linspace(a_, b_, 41):
        for sq in np.linspace(0, S_, 41):
            ok &= math.sqrt(kq*kq + m_*m_) - math.sqrt(kq*kq + m_*m_ - sq*sq) <= bd + 1e-15
    if m_ > S_: ok &= abs((1 - b_*b_/(b_*b_ + m_*m_ - S_*S_)) - (m_*m_ - S_*S_)/(b_*b_ + m_*m_ - S_*S_)) < 1e-15
R["S10a"] = bool(ok)
# A1
kn = 1 + (np.arange(64) + 0.5)/64; wt = np.full(64, 1/64); g = np.sqrt(2)*np.sin(np.pi*(kn - 1)); d = 0.7
def cap(c, t, om, kv=kn, gv=g, wv=wt, kern=None):
    kern = kv if kern is None else kern
    D = kern[:, None] - kern[None, :]; O = om[:, None] - om[None, :]
    return float(d/np.pi*np.sum((gv*wv)[:, None]*(gv*wv)[None, :]*np.sinc(d*D/np.pi)*np.cos(D*c - t*O)))
om0 = kn.copy(); om1 = np.sqrt(kn**2 + 1)
P0 = cap(0, 0, om0); Pflat = cap(15, 15, om0); scan = max(cap(15*(0.6 + 0.005*i), 15, om1) for i in range(81)); P122 = cap(12.2, 15, om1)
jn = np.sqrt(kn**2 + 1) - 1; djdk = kn/np.sqrt(kn**2 + 1)
Pj_phys = cap(12.2, 15, om1, gv=g/np.sqrt(djdk), wv=wt*djdk)           # W g with dj weights, kernel still in physical k
Pj_canon = cap(12.2, 15, om1, gv=g/np.sqrt(djdk), wv=wt*djdk, kern=jn)  # kernel in j: the canonical j aperture
V.update(A1_P0=P0, A1_Pflat=Pflat, A1_scan_deficit=P0 - scan, A1_P122=P122, A1_Pj_phys=Pj_phys, A1_Pj_canon=Pj_canon)
cl = lambda a, bb: abs(a - bb) < 5e-11
R["A1"] = bool(cl(P0, 0.1792553539) and cl(Pflat, P0) and cl(P0 - scan, 0.0008493029) and cl(P122, 0.1780172418) and cl(Pj_phys, P122) and cl(Pj_canon, 0.1148782398))
# A2
ks = np.arange(-4, 5); shells = [1.25, 6.25]; laps = [1, 0.4, 0.7]; cells = [2, 4, 1]
def probs(mu_, radii, init_allowed_radii):
    out = np.zeros(8)
    for r2, r2i in zip(radii, init_allowed_radii):
        allow = ks**2 + mu_**2 - r2 > 0; init = ks**2 - r2i > 0
        amp = np.where(init, (1 + 1j*ks)/(1 + np.abs(ks)), 0); amp = amp/np.linalg.norm(amp)*math.sqrt(0.5); amp = amp[allow]
        om = np.sqrt((ks**2 + mu_**2 - r2)[allow]); kk_ = ks[allow]
        for idx, outc in enumerate(itertools.product([0, 1], repeat=3)):
            st = amp.copy()
            for t_, z_, o_ in zip(laps, cells, outc):
                st = np.exp(-1j*t_*om)*st; v = np.exp(-2j*np.pi*kk_*z_/9)/3; c = np.linalg.norm(v)
                st = v*(np.vdot(v, st))/c if o_ else st - v*np.vdot(v, st)/(1 + math.sqrt(1 - c*c))
            out[idx] += np.linalg.norm(st)**2
    return out
pf = probs(0, shells, shells); pe = probs(2, [r + 4 for r in shells], shells); pu = probs(2, shells, shells)
V.update(A2_flat=[float(q) for q in pf], A2_sum_flat=float(pf.sum()), A2_sum_emb=float(pe.sum()), A2_sum_unch=float(pu.sum()), A2_max_emb_diff=float(np.abs(pf - pe).max()), A2_max_unch_diff=float(np.abs(pf - pu).max()))
R["A2"] = bool(abs(pf.sum() - 1) < 1e-12 and abs(pe.sum() - 1) < 1e-12 and abs(pu.sum() - 1) < 1e-12 and np.abs(pf - pe).max() < 1e-12 and cl(np.abs(pf - pu).max(), 0.0711480464))
R["A2n_same_modes_and_frequencies_by_construction"] = bool(all(np.array_equal(ks**2 - r > 0, ks**2 + 4 - (r + 4) > 0) for r in shells))
out = {"predicates": R, "values": V, "command": "python3 acr_check.py", "versions": [sys.version.split()[0], np.__version__, sp.__version__, mp.__version__]}
open("acr_check_result.json", "x").write(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1)); sys.exit(0 if all(R.values()) else 1)
