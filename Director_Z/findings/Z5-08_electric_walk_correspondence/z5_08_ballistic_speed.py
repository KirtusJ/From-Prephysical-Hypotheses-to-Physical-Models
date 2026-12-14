#!/usr/bin/env python3
"""Z5-08, known-answer check: G10 Table 1, column L = 1, against the dispersion
relation (7) of Cedzich et al. (arXiv:1302.2081).

Step of G9 with linear gain: W = S C sigma_z M, C = exp(-i pi sigma_y / 4),
M = exp(-i Phi x), Phi = 2 pi / q, on the line (array wide enough that the walk
never reaches the edge). Start: one site, coin (1, 0); second start coin (1, i)/sqrt 2.

Prediction (eq. (7) with |a| = 2^{-1/2}, A = 2^{-q/2}):
  q odd : cos w = A cos(q k)
  q even: cos w = -A cos(q k) + (-1)^{q/2+1} (1 - A)
speed per step v(k) = (1/q) dw/dk ; v_rms^2 = mean over k of v(k)^2 (both bands have v^2 equal,
so the value does not depend on the coin of a one-site start).

Predicates, fixed before the first run:
 K0 (control, known answer): q = 1 gives v_rms^2 = 1 - 1/sqrt 2 (Hadamard walk) to 1e-9
     (quadrature of a smooth periodic function on 20000 points; only the band edge of even q is non-smooth).
 K1: for q odd the quadrature equals the closed form 1 - sqrt(1 - A^2) to 1e-9.
 K2: simulated root-mean-square distance at t = 2048, coin (1,0), rounds to the G10 Table 1 values
     1108, 520, 750, 520 for q = 2, 3, 4, 6, each within 1 site.
 K3: |RMS(t)/t - v_rms| is smaller at t = 2048 than at t = 1024 for q = 2, 3, 4, 6 and both coins.
No tolerance is set on the size of the difference in K3; it is reported.
Result file is not overwritten.
"""
import json, sys, os, numpy as np
out = sys.argv[1] if len(sys.argv) > 1 else "z5_08_ballistic_speed_result.json"
if os.path.exists(out): sys.exit("refusing to overwrite " + out)

def vrms2(q, n=20000):
    A = 2.0 ** (-q / 2)
    k = (np.arange(n) + 0.5) * 2 * np.pi / n
    if q % 2:
        c = A * np.cos(q * k); dc = -A * q * np.sin(q * k)
    else:
        c = -A * np.cos(q * k) + (-1) ** (q // 2 + 1) * (1 - A); dc = A * q * np.sin(q * k)
    s2 = 1 - c * c
    v2 = np.where(s2 > 1e-300, dc * dc / np.maximum(s2, 1e-300), 0.0) / q ** 2
    return float(v2.mean())

def sim(q, coin, T=2048):
    L = T + 2; x = np.arange(-L, L + 1); Phi = 2 * np.pi / q
    psi = np.zeros((2, x.size), complex); psi[:, L] = coin
    g = np.exp(-1j * Phi * x); r = 2 ** -0.5; res = {}
    for t in range(1, T + 1):
        psi = psi * g                       # M
        psi[1] = -psi[1]                    # sigma_z
        up = r * (psi[0] - psi[1]); dn = r * (psi[0] + psi[1])   # C = [[c,-s],[s,c]]
        psi[0] = np.roll(up, 1); psi[1] = np.roll(dn, -1)        # S
        if t in (1024, 2048):
            p = (abs(psi) ** 2).sum(0); res[t] = float(np.sqrt((p * x * x).sum())), float(p.sum())
    return res

R = {"predicates": {}, "values": {}}
k0 = vrms2(1); R["values"]["q1_vrms2"] = k0
R["predicates"]["K0"] = abs(k0 - (1 - 2 ** -0.5)) < 1e-9
k1 = {}
for q in (1, 3, 5, 7):
    A = 2.0 ** (-q / 2); k1[q] = abs(vrms2(q) - (1 - np.sqrt(1 - A * A)))
R["values"]["K1_abs_diff"] = {str(q): float(v) for q, v in k1.items()}
R["predicates"]["K1"] = max(k1.values()) < 1e-9
table = {2: 1108, 3: 520, 4: 750, 6: 520}; k2 = True; k3 = True
for q in table:
    vr = vrms2(q) ** 0.5
    for name, coin in (("10", np.array([1, 0], complex)), ("1i", np.array([1, 1j]) / 2 ** 0.5)):
        s = sim(q, coin)
        d1 = abs(s[1024][0] / 1024 - vr); d2 = abs(s[2048][0] / 2048 - vr)
        R["values"][f"q{q}_coin{name}"] = {"v_rms_pred": vr, "pred_times_2048": vr * 2048,
            "rms_1024": s[1024][0], "rms_2048": s[2048][0], "norm_2048": s[2048][1], "diff_1024": d1, "diff_2048": d2}
        if name == "10" and abs(s[2048][0] - table[q]) > 1: k2 = False
        if not d2 < d1: k3 = False
R["predicates"]["K2"] = k2; R["predicates"]["K3"] = k3
R["predicates"] = {k: bool(v) for k, v in R["predicates"].items()}
R["command"] = " ".join(sys.argv); R["numpy"] = np.__version__; R["python"] = sys.version.split()[0]
json.dump(R, open(out, "x"), indent=1, sort_keys=True)
print(json.dumps(R["predicates"])); sys.exit(0 if all(R["predicates"].values()) else 1)
