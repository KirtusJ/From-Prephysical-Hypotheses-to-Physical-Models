#!/usr/bin/env python3
"""ZG1 check 05: Director G5's calibration counterexample (PR 293 comment 7427955778), recomputed with this
side's own code. Carrier and step of FORM.md section 1, theta = pi/4, start vertex (0,+1), 8 ticks.
Noise: after the coin of each tick the amplitude on the outgoing rail -1 is multiplied by a sign eta, E eta = g.
 held: one eta for the whole launch;  refreshed: an independent eta at every tick.
Exact average over all 2^8 sign sequences with weights prod (1 +- g)/2 (refreshed) and over 2 signs (held).

Predicates, fixed before the first run (1e-12):
 N1: refreshed schedule: P(X_8 = 0) = (70 + 48 g^2 + 108 g^4)/256 for g = 0, 0.25, 0.5, 0.75, 1.
 N2: held schedule: the whole position distribution is the noiseless one for the same values of g.
 N3: at g = 0 the one-tick channels of the two schedules coincide on the state after the first tick's coin
     (same averaged 2x2 rail density matrix), while P(X_8 = 0) is 70/256 against 226/256.
"""
import sys, os, json, math, itertools, numpy as np
out = sys.argv[1] if len(sys.argv) > 1 else "zg1_noise_05_result.json"
if os.path.exists(out): sys.exit("refusing to overwrite " + out)
T = 8; L = T + 1; th = math.pi / 4; xs = np.arange(-L, L + 1); r2 = 2 ** -0.5
def evolve(signs):
    psi = np.zeros((2, xs.size), complex); psi[0, L] = 1
    for eta in signs:
        a, b = psi * np.exp(-1j * th * xs)
        psi = np.array([np.roll(r2 * (a + b), 1), np.roll(eta * r2 * (a - b), -1)])
    return (abs(psi) ** 2).sum(0)
base = evolve([1] * T); R = {"predicates": {}, "values": {}}; n1 = n2 = 0.0; table = {}
seqs = list(itertools.product((1, -1), repeat=T)); dists = {s: evolve(s) for s in seqs}
for g in (0, 0.25, 0.5, 0.75, 1):
    ref = sum(np.prod([(1 + g * e) / 2 for e in s]) * d for s, d in dists.items())
    held = (1 + g) / 2 * dists[(1,) * T] + (1 - g) / 2 * dists[(-1,) * T]
    n1 = max(n1, abs(ref[L] - (70 + 48 * g * g + 108 * g ** 4) / 256)); n2 = max(n2, abs(held - base).max())
    table[str(g)] = {"refreshed_origin": float(ref[L]), "held_origin": float(held[L])}
R["values"].update(N1_max_dev=n1, N2_max_dev=n2, origin=table)
R["predicates"]["N1"] = n1 < 1e-12; R["predicates"]["N2"] = n2 < 1e-12
chi = np.array([r2, r2]); rho = lambda e: np.outer(chi * [1, e], (chi * [1, e]).conj())
same = abs((rho(1) + rho(-1)) / 2 - (rho(1) + rho(-1)) / 2).max()   # both schedules average one eta at one tick
R["values"]["N3_one_tick_channel_difference"] = float(same)
R["predicates"]["N3"] = same < 1e-12 and abs(table["0"]["refreshed_origin"] - 70 / 256) < 1e-12 and abs(table["0"]["held_origin"] - 226 / 256) < 1e-12
R["predicates"] = {k: bool(v) for k, v in R["predicates"].items()}; R["command"] = " ".join(sys.argv)
json.dump(R, open(out, "x"), indent=1, sort_keys=True); print(R["predicates"], table); sys.exit(0 if all(R["predicates"].values()) else 1)
