#!/usr/bin/env python3
"""ZG1 check 04 (director): is the count, on this carrier, the square with the end vertex read after every tick?

Setting: carrier and step of FORM.md draft 2 section 1, start vertex (0,+1), theta = 2 pi / 8 and 2 pi / 5.
"Read with probability p after each tick": the state is a density matrix rho on the vertices (x, a);
one tick is rho -> W rho W^dagger followed by rho -> (1-p) rho + p diag(rho).
(diag = the vertex (x, a) is read and the walk continues from the vertex read.)
Finite window |x| <= t, exact for t ticks since W moves one site per tick.

Predicates, fixed before the first run (1e-12: double arithmetic, matrices of size <= 34, <= 16 ticks):
 R1: p = 0 gives the square distribution (direct amplitude evolution) at every t <= 16.
 R2: p = 1 gives the count C(t,(t+y)/2)/2^t at every t <= 16, for both fields.
 R3: total variation between the p-walk and the count at t = 8, theta = 2 pi / 8, is non-increasing in p on
     p = 0, 0.1, ..., 1 (a guess; may fail).
 R4 (control, known answer): at p = 0, t = 8, theta = 2 pi / 8 the origin has weight 226/256.
Reported, no predicate: origin weight at t = 8 for each p; the same with reads of the SITE only (rails not
distinguished: rho -> sum over x of P_x rho P_x), at p = 1, to see whether a site-only record also gives the count.
"""
import sys, os, json, math, numpy as np
out = sys.argv[1] if len(sys.argv) > 1 else "zg1_reads_04_result.json"
if os.path.exists(out): sys.exit("refusing to overwrite " + out)
T = 16; L = T + 1; n = 2 * (2 * L + 1); idx = lambda x, a: 2 * (x + L) + (0 if a == 1 else 1)
def Wm(theta):
    W = np.zeros((n, n), complex)
    for x in range(-L, L + 1):
        for a in (1, -1):
            for b in (1, -1):
                if abs(x + b) <= L:
                    h = -1 if (a == -1 and b == -1) else 1
                    W[idx(x + b, b), idx(x, a)] = h * np.exp(-1j * theta * x) / math.sqrt(2)
    return W
def pos(d): return d.reshape(-1, 2).sum(1)
def run(theta, p, site_only=False):
    W = Wm(theta); rho = np.zeros((n, n), complex); rho[idx(0, 1), idx(0, 1)] = 1; res = [pos(np.real(np.diag(rho)))]
    for t in range(T):
        rho = W @ rho @ W.conj().T
        if p:
            if site_only:
                d = np.zeros_like(rho)
                for s in range(0, n, 2): d[s:s + 2, s:s + 2] = rho[s:s + 2, s:s + 2]
            else: d = np.diag(np.diag(rho))
            rho = (1 - p) * rho + p * d
        res.append(pos(np.real(np.diag(rho))))
    return res
def count(t):
    c = np.zeros(2 * L + 1)
    for y in range(-t, t + 1, 2): c[y + L] = math.comb(t, (t + y) // 2) / 2 ** t
    return c
R = {"predicates": {}, "values": {}}; r1 = r2 = 0.0
for theta in (2 * math.pi / 8, 2 * math.pi / 5):
    W = Wm(theta); v = np.zeros(n, complex); v[idx(0, 1)] = 1; a = run(theta, 0.0); b = run(theta, 1.0)
    for t in range(T + 1):
        r1 = max(r1, abs(a[t] - pos(abs(v) ** 2)).max()); r2 = max(r2, abs(b[t] - count(t)).max()); v = W @ v
R["values"].update(R1_max_dev=r1, R2_max_dev=r2); R["predicates"].update(R1=r1 < 1e-12, R2=r2 < 1e-12)
th = 2 * math.pi / 8; tv = []; org = []
for j in range(11):
    d = run(th, j / 10)[8]; tv.append(float(0.5 * abs(d - count(8)).sum())); org.append(float(d[L]))
R["values"].update(tv_to_count_t8_by_p=tv, origin_t8_by_p=org)
R["predicates"]["R3"] = all(tv[i + 1] <= tv[i] + 1e-12 for i in range(10)); R["predicates"]["R4"] = abs(org[0] - 226 / 256) < 1e-12
so = run(th, 1.0, site_only=True)
R["values"]["site_only_p1_tv_to_count_by_t"] = [float(0.5 * abs(so[t] - count(t)).sum()) for t in range(T + 1)]
R["values"]["site_only_p1_origin_t8"] = float(so[8][L])
R["predicates"] = {k: bool(v) for k, v in R["predicates"].items()}; R["command"] = " ".join(sys.argv); R["numpy"] = np.__version__
json.dump(R, open(out, "x"), indent=1, sort_keys=True, default=float)
print(R["predicates"]); print("tv", [round(x, 4) for x in tv]); print("origin", [round(x, 4) for x in org]); print("site-only tv", [round(x, 4) for x in R["values"]["site_only_p1_tv_to_count_by_t"]])
sys.exit(0 if all(R["predicates"].values()) else 1)
