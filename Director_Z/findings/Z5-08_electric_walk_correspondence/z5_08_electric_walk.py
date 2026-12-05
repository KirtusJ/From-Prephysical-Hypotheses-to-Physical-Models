"""Z5-08: the step of G9 (6.1) with a linear gain against the electric quantum walk of Genske et al. (2013).

Models (line of 2L+1 sites, L larger than the number of steps; two internal components, index 0 moves right).
 G9:   W  = U M_Phi,   (Uf)(x,0) = (f(x-1,0)+f(x-1,1))/sqrt2, (Uf)(x,1) = (f(x+1,0)-f(x+1,1))/sqrt2,
       M_Phi = multiplication by exp(-i Phi x).
 Exp:  W_E = F S C,  C = exp(-i pi sigma_y/4) = [[1,-1],[1,1]]/sqrt2 on the internal space,
       S moves component 0 one site right and component 1 one site left, F = multiplication by exp(+i Phi x)
       (the operators as written in the paper's text; start: one site, component 0, "spin up").
Derived by hand before the run: U = S C sigma_z, sigma_z U sigma_z = i S(k+pi/2) C, so with the gauge
exp(i pi x/2) the two steps agree up to a phase, and W with Phi corresponds to W_E with -Phi.
Predicates (fixed before the first run):
E0 control: with Phi = 0 both give the Hadamard-walk distribution; variance of position at t = 20 from the
   start (0, component 0) equals that of W_E from (0, component 0) to 1e-12, and exceeds t/2 (ballistic,
   not the classical value t for +-1 steps... classical variance is t; quantum > t at t = 20).
E1 for Phi_exp in {2pi/8, 2pi/phi_golden, 2pi/3, 2pi/6, pi, 1.0} and t = 1..20: the position distribution of
   W_E^t from (0,0) equals that of W^t with Phi = -Phi_exp from (0,0), max abs difference < 1e-12.
E2 control: with the same sign of Phi (not reversed) the distributions differ by more than 1e-3 for
   Phi_exp = 1.0 at some t <= 20.  (If they do not, the sign is immaterial for this start and E1's
   statement of the sign carries no content: recorded either way.)
Reported: probability at the origin at t = 4, 8, 12, 16 for Phi = 2pi/8; rms width at t = 4..12 for the
golden field and for Phi = pi; the classical count's distribution (binomial) origin probability at t = 8, 16.
Usage: python3 z5_08_electric_walk.py OUTFILE   (never overwrites)
"""
import sys, os, json, math
import numpy as np
out = sys.argv[1]; assert not os.path.exists(out)
L = 40; x = np.arange(-L, L+1); s2 = math.sqrt(2)
def stepG9(p, Phi):
    p = p*np.exp(-1j*Phi*x)
    a = (np.roll(p[0], 1)+np.roll(p[1], 1))/s2; b = (np.roll(p[0], -1)-np.roll(p[1], -1))/s2
    return np.stack([a, b])
def stepExp(p, Phi):
    c0 = (p[0]-p[1])/s2; c1 = (p[0]+p[1])/s2
    q = np.stack([np.roll(c0, 1), np.roll(c1, -1)])
    return q*np.exp(1j*Phi*x)
def dists(step, Phi, T=20):
    p = np.zeros((2, 2*L+1), complex); p[0, L] = 1; res = []
    for t in range(T):
        p = step(p, Phi); res.append((abs(p)**2).sum(axis=0))
    return res
R = {"argv": sys.argv, "numpy": np.__version__}
a = dists(stepG9, 0.0); b = dists(stepExp, 0.0)
va = float((x**2*a[-1]).sum()-(x*a[-1]).sum()**2); vb = float((x**2*b[-1]).sum()-(x*b[-1]).sum()**2)
R["E0"] = {"var_G9": va, "var_exp": vb, "classical_var": 20, "holds": bool(abs(va-vb) < 1e-12 and va > 20)}
gold = (1+math.sqrt(5))/2
fields = {"2pi/8": 2*math.pi/8, "2pi/golden": 2*math.pi/gold, "2pi/3": 2*math.pi/3, "2pi/6": 2*math.pi/6, "pi": math.pi, "1.0": 1.0}
e1 = {}; ok = True
for name, Phi in fields.items():
    e = dists(stepExp, Phi); g = dists(stepG9, -Phi)
    d = max(float(abs(u-v).max()) for u, v in zip(e, g)); e1[name] = d; ok &= d < 1e-12
R["E1"] = {"max_abs_diff": e1, "holds": bool(ok)}
e = dists(stepExp, 1.0); g = dists(stepG9, 1.0)
d2 = max(float(abs(u-v).max()) for u, v in zip(e, g))
R["E2"] = {"max_abs_diff_same_sign": d2, "holds": bool(d2 > 1e-3)}
e = dists(stepExp, 2*math.pi/8)
R["origin_prob_2pi_over_8"] = {str(t): float(e[t-1][L]) for t in (4, 8, 12, 16)}
R["binomial_origin"] = {str(t): math.comb(t, t//2)/2**t for t in (8, 16)}
for name in ("2pi/golden", "pi"):
    e = dists(stepExp, fields[name])
    R["rms_width_"+name] = {str(t): float(math.sqrt((x**2*e[t-1]).sum())) for t in (4, 6, 8, 10, 12)}
e = dists(stepExp, 0.0)
R["rms_width_zero_field"] = {str(t): float(math.sqrt((x**2*e[t-1]).sum())) for t in (4, 6, 8, 10, 12, 20)}
json.dump(R, open(out, "x"), indent=1, sort_keys=True)
for k in ("E0", "E1", "E2"): print(k, R[k]["holds"])
print(json.dumps({k: R[k] for k in R if k.startswith(("origin", "binom", "rms"))}))
