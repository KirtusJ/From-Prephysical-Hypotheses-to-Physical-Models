#!/usr/bin/env python3
"""ZG1 attack 01b (director's own), after P7 of attack 01 failed.

Why P7 failed, stated before this run: at Phi = 2 pi / 8, 3 Phi = pi - Phi; adding pi to the field is a gauge
((-1)^x), and Phi -> -Phi is the reflection x -> -x with the two arc components exchanged up to signs, so from a
one-arc start the two position distributions can coincide. The instance was badly chosen; the failure is kept.

Predicates, fixed before the first run (same carrier and conventions as zg1_attack_01.py; its two functions are copied):
 Q1 (S3 ATTACK, generic field): at Phi = 2 pi / 5, class 3 and class 1 give position distributions at t = 10
     differing in total variation by more than 1e-6 (class 3 is field 6 pi / 5 = pi + pi/5, gauge-equal to pi/5).
 Q2 (which classes are admissible): for n = 1..8 at Phi = 2 pi / 5 the total weight at t = 6 equals 1 to 1e-12
     exactly for odd n and differs from 1 by more than 0.01 for even n.
 Q3 (control, the 01 coincidence): at Phi = 2 pi / 8 and t = 10 class 1 and class 3 agree to 1e-12.
"""
import sys, os, json, math
import itertools, numpy as np
def paths(t, Phi, n=1):   # copied unchanged from zg1_attack_01.py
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
out = sys.argv[1] if len(sys.argv) > 1 else "zg1_attack_01b_result.json"
if os.path.exists(out): sys.exit("refusing to overwrite " + out)
tv = lambda a, b: 0.5 * sum(abs(a.get(y, 0) - b.get(y, 0)) for y in set(a) | set(b))
Phi = 2 * math.pi / 5; R = {"predicates": {}, "values": {}}
a, b = dist(10, Phi, 1), dist(10, Phi, 3)
R["values"]["tv_class1_class3_phi5_t10"] = float(tv(a, b)); R["predicates"]["Q1"] = bool(tv(a, b) > 1e-6)
tot = {n: float(sum(dist(6, Phi, n).values())) for n in range(1, 9)}; R["values"]["total_weight_t6_by_class"] = {str(k): v for k, v in tot.items()}
R["predicates"]["Q2"] = bool(all((abs(v - 1) < 1e-12) if n % 2 else (abs(v - 1) > 0.01) for n, v in tot.items()))
c = tv(dist(10, 2 * math.pi / 8, 1), dist(10, 2 * math.pi / 8, 3)); R["values"]["tv_phi8_t10"] = float(c); R["predicates"]["Q3"] = bool(c < 1e-12)
R["values"]["dist_class1"] = {str(k): float(v) for k, v in sorted(a.items())}; R["values"]["dist_class3"] = {str(k): float(v) for k, v in sorted(b.items())}
R["command"] = " ".join(sys.argv); json.dump(R, open(out, "x"), indent=1, sort_keys=True)
print(R["predicates"], R["values"]["tv_class1_class3_phi5_t10"], tot, c)
sys.exit(0 if all(R["predicates"].values()) else 1)
