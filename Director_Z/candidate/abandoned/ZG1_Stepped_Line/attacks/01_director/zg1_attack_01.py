#!/usr/bin/env python3
"""ZG1 attack 01 (director's own): C1, C4 and stipulation S3 of FORM.md draft 0.

Carrier: arcs (x, a), a = +1 / -1. One tick: arc (x, a) -> (x + b, b) with gain
  g(x, a, b) = h(b, a) * exp(-i Phi x),  h = +1 except h(-1, -1) = -1,
and weight 2^(-1/2) per tick (the step W = S H M with H the Hadamard matrix = C sigma_z of G9).
Class n: every gain g replaced by g^n.

Predicates, fixed before the first run:
 P1 (C1, by enumeration): for t <= 12, Phi = 2 pi / 8 and 2 pi / 5, start arc (0,+1): the sum over end arcs of
     |sum over histories of the product of gains|^2 / 2^t equals 1 to 1e-12.
 P2 (path sum = operator): the same path sums equal the entries of W^t applied to the start vector to 1e-12
     (W built as a matrix on a ring of 64 sites, t <= 12 so nothing wraps).
 P3 (C4, by enumeration): the number of histories from the start to end vertex y, summed over the end arc,
     is binomial(t, (t+y)/2) for every t <= 12, the same for every Phi.
 P4 (C4, content): at Phi = 2 pi / 8, t = 8 the square gives weight at the origin above 0.5 (revival: A5 gives
     ||W^8 + 1|| = 1/2, hence at least (1 - 1/2)^2 = 0.25 is guaranteed; 0.5 is this predicate's stronger guess and may fail)
     while the count gives binomial(8,4)/256 = 0.2734.
 P5 (S3, class 2 not admissible): with n = 2 the total weight at t = 4 differs from 1 by more than 0.01.
 P6 (S3, class 3 = field 3 Phi): with n = 3 at Phi the position distribution equals class 1 at 3 Phi to 1e-12, t <= 12.
 P7 (S3 ATTACK): class 3 and class 1 at the same Phi = 2 pi / 8 give position distributions at t = 8 differing in
     total variation by more than 1e-6. If P7 holds, S3's choice has content as FORM.md draft 0 words its break condition.
Result file is not overwritten.
"""
import sys, os, json, itertools, math, numpy as np
out = sys.argv[1] if len(sys.argv) > 1 else "zg1_attack_01_result.json"
if os.path.exists(out): sys.exit("refusing to overwrite " + out)

def paths(t, Phi, n=1):
    """dict (y, b) -> (amplitude sum of gains^n, number of histories), start arc (0, +1)."""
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

def Wmat(Phi, N=64):
    W = np.zeros((2 * N, 2 * N), complex); idx = lambda x, a: 2 * (x % N) + (0 if a == 1 else 1)
    for x in range(-N // 2, N // 2):
        for a in (1, -1):
            for b in (1, -1):
                h = -1 if (a == -1 and b == -1) else 1
                W[idx(x + b, b), idx(x, a)] = h * np.exp(-1j * Phi * x) / math.sqrt(2)
    return W, idx

R = {"predicates": {}, "values": {}}
p1 = p2 = p3 = 0.0; ok3 = True
for Phi in (2 * math.pi / 8, 2 * math.pi / 5):
    W, idx = Wmat(Phi); v = np.zeros(128, complex); v[idx(0, 1)] = 1
    for t in range(1, 13):
        v = W @ v; amp, cnt = paths(t, Phi)
        p1 = max(p1, abs(sum(abs(z) ** 2 for z in amp.values()) / 2 ** t - 1))
        p2 = max(p2, max(abs(z / 2 ** (t / 2) - v[idx(y, b)]) for (y, b), z in amp.items()))
        tot = {}
        for (y, b), c in cnt.items(): tot[y] = tot.get(y, 0) + c
        for y, c in tot.items():
            if c != math.comb(t, (t + y) // 2): ok3 = False
        if sum(tot.values()) != 2 ** t: ok3 = False
R["values"].update(P1_max_dev=p1, P2_max_dev=p2)
R["predicates"].update(P1=p1 < 1e-12, P2=p2 < 1e-12, P3=ok3)
Phi = 2 * math.pi / 8
d1 = dist(8, Phi); R["values"]["square_origin_t8"] = d1.get(0, 0.0); R["values"]["count_origin_t8"] = math.comb(8, 4) / 256
R["predicates"]["P4"] = d1.get(0, 0.0) > 0.5
tot2 = sum(dist(4, Phi, 2).values()); R["values"]["class2_total_t4"] = tot2; R["predicates"]["P5"] = abs(tot2 - 1) > 0.01
p6 = 0.0
for t in range(1, 13):
    a, b = dist(t, Phi, 3), dist(t, 3 * Phi, 1)
    p6 = max(p6, max(abs(a.get(y, 0) - b.get(y, 0)) for y in set(a) | set(b)))
R["values"]["P6_max_dev"] = p6; R["predicates"]["P6"] = p6 < 1e-12
d3 = dist(8, Phi, 3); tv = 0.5 * sum(abs(d1.get(y, 0) - d3.get(y, 0)) for y in set(d1) | set(d3))
R["values"]["tv_class1_class3_t8"] = tv; R["predicates"]["P7"] = tv > 1e-6
R["values"]["dist_class1_t8"] = {str(k): v for k, v in sorted(d1.items())}
R["values"]["dist_class3_t8"] = {str(k): v for k, v in sorted(d3.items())}
R["predicates"] = {k: bool(v) for k, v in R["predicates"].items()}
R["command"] = " ".join(sys.argv); R["python"] = sys.version.split()[0]; R["numpy"] = np.__version__
json.dump(R, open(out, "x"), indent=1, sort_keys=True)
print(json.dumps(R["predicates"])); print({k: v for k, v in R["values"].items() if not k.startswith("dist")})
