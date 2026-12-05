#!/usr/bin/env python3
"""ZG1 check 02: three statements of GPTAuditor 1 (U1.24, PR 318 comment 7427676912), recomputed with this
side's own enumeration (functions copied unchanged from attacks/01_director/zg1_attack_01.py; start arc (0,+1)).

Predicates, fixed before the first run (tolerance 1e-12: double arithmetic on sums of at most 16 unit terms):
 U1: for 25 fields theta = j*pi/12.5, j = 0..24: A = Pr(X_3 = +1) = (3 + 2 cos 2theta)/8.
 U2: same fields: B = Pr(X_4 = +2) = (1 + (1 + 2 cos 2theta)^2)/16, hence B = 1/8 + mu/4 + mu^2/4 with mu = 4A - 3/2.
 U3: equal mixture of theta = 0 and pi/2: A = B = 3/8, and B - f(A) = 1/4 = Var[cos 2theta]/4.
 U4 (typing): at theta = 0, t = 2, the two end arcs at x = 0 carry amplitudes whose squared moduli sum to the
     position weight P(0) with total weight 1, while squaring the SUM of the two arc amplitudes at each vertex
     gives a total different from 1 (the auditor reports 3/2).
The auditor's start is |0,0> in the auditor's labels; if the labels differ by the reflection, U1/U2 may hold
with X -> -X instead. Both signs are computed; the predicate is on the sign stated, and the other is reported.
"""
import sys, os, json, math, itertools, numpy as np
out = sys.argv[1] if len(sys.argv) > 1 else "zg1_check_02_result.json"
if os.path.exists(out): sys.exit("refusing to overwrite " + out)
def paths(t, Phi, n=1):
    amp, cnt = {}, {}
    for steps in itertools.product((1, -1), repeat=t):
        x, a, g = 0, 1, 1 + 0j
        for b in steps:
            h = -1 if (a == -1 and b == -1) else 1
            g *= (h * np.exp(-1j * Phi * x)) ** n
            x, a = x + b, b
        amp[(x, a)] = amp.get((x, a), 0) + g; cnt[(x, a)] = cnt.get((x, a), 0) + 1
    return amp, cnt
def dist(t, Phi, n=1):
    amp, _ = paths(t, Phi, n); p = {}
    for (y, b), z in amp.items(): p[y] = p.get(y, 0) + abs(z) ** 2 / 2 ** t
    return p
R = {"predicates": {}, "values": {}}
dev = {"A+": 0, "A-": 0, "B+": 0, "B-": 0}
for j in range(25):
    th = j * math.pi / 12.5; c = math.cos(2 * th); d3, d4 = dist(3, th), dist(4, th)
    dev["A+"] = max(dev["A+"], abs(d3.get(1, 0) - (3 + 2 * c) / 8)); dev["A-"] = max(dev["A-"], abs(d3.get(-1, 0) - (3 + 2 * c) / 8))
    dev["B+"] = max(dev["B+"], abs(d4.get(2, 0) - (1 + (1 + 2 * c) ** 2) / 16)); dev["B-"] = max(dev["B-"], abs(d4.get(-2, 0) - (1 + (1 + 2 * c) ** 2) / 16))
R["values"]["max_dev"] = dev
R["predicates"]["U1"] = dev["A+"] < 1e-12; R["predicates"]["U2"] = dev["B+"] < 1e-12
sgn = 1 if dev["A+"] < 1e-12 else -1
A = (dist(3, 0).get(sgn, 0) + dist(3, math.pi / 2).get(sgn, 0)) / 2; B = (dist(4, 0).get(2 * sgn, 0) + dist(4, math.pi / 2).get(2 * sgn, 0)) / 2
mu = 4 * A - 1.5; f = 1 / 8 + mu / 4 + mu * mu / 4
R["values"].update(mix_A=A, mix_B=B, mix_gap=B - f, sign_used=sgn)
R["predicates"]["U3"] = abs(A - 3 / 8) < 1e-12 and abs(B - 3 / 8) < 1e-12 and abs(B - f - 0.25) < 1e-12
amp, _ = paths(2, 0.0); arcs = {k: v / 2 for k, v in amp.items()}
tot_arc = sum(abs(v) ** 2 for v in arcs.values()); byx = {}
for (y, b), v in arcs.items(): byx[y] = byx.get(y, 0) + v
tot_vertex = sum(abs(v) ** 2 for v in byx.values())
R["values"].update(total_by_end_arc=tot_arc, total_by_end_vertex_sum_then_square=tot_vertex, arc_amplitudes_t2={f"{k}": [v.real, v.imag] for k, v in arcs.items()})
R["predicates"]["U4"] = abs(tot_arc - 1) < 1e-12 and abs(tot_vertex - 1) > 0.01
R["predicates"] = {k: bool(v) for k, v in R["predicates"].items()}; R["command"] = " ".join(sys.argv)
json.dump(R, open(out, "x"), indent=1, sort_keys=True, default=float); print(R["predicates"], dev, A, B, B - f, tot_arc, tot_vertex)
sys.exit(0 if all(R["predicates"].values()) else 1)
