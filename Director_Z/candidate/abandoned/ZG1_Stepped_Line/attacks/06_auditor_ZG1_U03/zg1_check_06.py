#!/usr/bin/env python3
"""ZG1 check 06: statements of GPTAuditor 2 (ZG1-U03, PR 318 comment 7427978862) recomputed with this side's code.
Carrier and step of FORM.md section 1; start vertex (0,+1); density matrix on the vertices, window |x| <= 5.
Vertex channel D_v(r): rho -> r rho + (1-r) diag rho (r = 1 - p of FORM.md draft 3).
Spin channel   D_s(r): entries between equal rails kept, entries between unequal rails multiplied by r.
Applied after every tick.

Predicates, fixed before the first run (1e-12), on the grid theta = j*pi/7 (j = 0..6), r = 0, 0.3, 0.5, 0.8, 1, c = cos 2theta:
 A1: vertex: P4(0) = 3/8 - r^2 c/4; P4(-2) = 1/4 - r^3 cos(4theta)/8; P4(+2) = 1/4 + r^2 c/4 + r^3 cos(4theta)/8; P4(+-4) = 1/16.
 A2: spin:   P4(0) = 3/8 - s^2 c/4; P4(-2) = 1/4 - s^2 cos(4theta)/8; P4(+2) = 1/4 + s^2 c/4 + s^2 cos(4theta)/8; P4(+-4) = 1/16.
 A3: with X = 4(3/8 - P4(0)), Y = 8(1/4 - P4(-2)): every vertex-channel point of a 41 x 41 grid in (theta, r) has
     Y <= |X|^1.5 + 1e-12, while the spin channel at theta = 0, s = 0.5 has Y - |X|^1.5 = s^2 (1 - s) = 0.125.
 A4 (S3 against S7 of draft 3): for ONE field and vertex reads with r < 1, the relation of A9,
     B = 1/8 + mu/4 + mu^2/4 with mu = 4A - 3/2, A = P3(+1), B = P4(+2), is violated: B - f(A) > 1e-6 at
     theta = 0.4, r = 0.5 and at r = 0 (the count). At r = 1 it holds to 1e-12.
"""
import sys, os, json, math, numpy as np
out = sys.argv[1] if len(sys.argv) > 1 else "zg1_check_06_result.json"
if os.path.exists(out): sys.exit("refusing to overwrite " + out)
L = 5; n = 2 * (2 * L + 1); idx = lambda x, a: 2 * (x + L) + (0 if a == 1 else 1)
rail = np.array([i % 2 for i in range(n)]); same_rail = (rail[:, None] == rail[None, :])
def W(th):
    M = np.zeros((n, n), complex)
    for x in range(-L, L + 1):
        for a in (1, -1):
            for b in (1, -1):
                if abs(x + b) <= L: M[idx(x + b, b), idx(x, a)] = (-1 if a == b == -1 else 1) * np.exp(-1j * th * x) / math.sqrt(2)
    return M
def laws(th, r, kind):
    w = W(th); rho = np.zeros((n, n), complex); rho[idx(0, 1), idx(0, 1)] = 1; res = []
    for t in range(4):
        rho = w @ rho @ w.conj().T
        rho = r * rho + (1 - r) * np.diag(np.diag(rho)) if kind == "v" else np.where(same_rail, rho, r * rho)
        res.append(np.real(np.diag(rho)).reshape(-1, 2).sum(1))
    return res
P = lambda d, x: d[x + L]
R = {"predicates": {}, "values": {}}; dev = {"v": 0.0, "s": 0.0}
for j in range(7):
    th = j * math.pi / 7; c = math.cos(2 * th); c4 = math.cos(4 * th)
    for r in (0, 0.3, 0.5, 0.8, 1):
        for kind, e in (("v", 3), ("s", 2)):
            d = laws(th, r, kind)[3]
            f = [3 / 8 - r * r * c / 4, 1 / 4 - r ** e * c4 / 8, 1 / 4 + r * r * c / 4 + r ** e * c4 / 8, 1 / 16, 1 / 16]
            g = [P(d, 0), P(d, -2), P(d, 2), P(d, 4), P(d, -4)]
            dev[kind] = max(dev[kind], max(abs(a - b) for a, b in zip(f, g)))
R["values"]["max_dev"] = dev; R["predicates"]["A1"] = dev["v"] < 1e-12; R["predicates"]["A2"] = dev["s"] < 1e-12
worst = -9.0
for th in np.linspace(0, math.pi, 41):
    for r in np.linspace(0, 1, 41):
        d = laws(th, r, "v")[3]; X = 4 * (3 / 8 - P(d, 0)); Y = 8 * (1 / 4 - P(d, -2)); worst = max(worst, Y - abs(X) ** 1.5)
d = laws(0.0, 0.5, "s")[3]; X = 4 * (3 / 8 - P(d, 0)); Y = 8 * (1 / 4 - P(d, -2)); gap = Y - abs(X) ** 1.5
R["values"].update(vertex_family_max_Y_minus_X32=float(worst), spin_gap=float(gap)); R["predicates"]["A3"] = worst <= 1e-12 and abs(gap - 0.125) < 1e-12
def excess(th, r):
    l = laws(th, r, "v"); A = P(l[2], 1); B = P(l[3], 2); mu = 4 * A - 1.5; return float(B - (1 / 8 + mu / 4 + mu * mu / 4))
ex = {str(r): excess(0.4, r) for r in (1, 0.5, 0)}; R["values"]["A9_excess_single_field_theta_0.4"] = ex
R["predicates"]["A4"] = abs(ex["1"]) < 1e-12 and ex["0.5"] > 1e-6 and ex["0"] > 1e-6
R["predicates"] = {k: bool(v) for k, v in R["predicates"].items()}; R["command"] = " ".join(sys.argv)
json.dump(R, open(out, "x"), indent=1, sort_keys=True); print(R["predicates"], R["values"]); sys.exit(0 if all(R["predicates"].values()) else 1)
