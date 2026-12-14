r"""check_redundant_followup3.py OUT -- Director Z6, 11 December 2026. Past the computed range: the README's argument
for every k predicts F2, F3 and F6 at any k. Predicates fixed before the first run, k = 5 and 6, every subset E, every
sharp start (all exact):
 G2  square, E proper: P(S = 0 | R1..Rk) = 1/2 for every reading of positive weight.
 G3  square, E = {1..k}: S XOR R1 ... XOR Rk = s_S with probability 1 (f = s_S, whatever the copies' start bits).
 G6  count: end law uniform on {b : b_i XOR b_j = s_i XOR s_j for untouched copies i, j}, zero elsewhere.
"""
import sys, os, json, itertools
from fractions import Fraction as Fr
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'check_redundant.py')).read().split("R = {}; ok1 = True")[0]
src = src.replace('out = sys.argv[1]\nassert not os.path.exists(out), "refusing to overwrite " + out\n', '')
ns = {}; exec(src, ns); build, run = ns['build'], ns['run']
ok2 = ok3 = ok6 = True; n2 = n3 = n6 = 0
for k in (5, 6):
    for m in range(k + 1):
        for E in itertools.combinations(range(1, k + 1), m):
            Q, ix, P = build(k, E); n = len(Q); unt = [i for i in range(1, k + 1) if i not in E]
            for s in itertools.product((0, 1), repeat=n):
                sq, ct = run(ix, P, s)
                if m < k:
                    n2 += 1; g = {}
                    for b, w in sq.items():
                        g.setdefault(b[1:k + 1], [Fr(0), Fr(0)])[b[0]] += w
                    ok2 &= all(v[0] == v[1] for v in g.values())
                else:
                    n3 += 1; ok3 &= {sum(b[:k + 1]) % 2 for b in sq} == {s[0]}
                n6 += 1
                allowed = [b for b in itertools.product((0, 1), repeat=n)
                           if all(b[i] ^ b[j] == s[i] ^ s[j] for i, j in itertools.combinations(unt, 2))]
                ok6 &= set(ct) == set(allowed) and len(set(ct.values())) == 1
R = {"G2": {"pass": bool(ok2), "cases": n2}, "G3": {"pass": bool(ok3), "cases": n3}, "G6": {"pass": bool(ok6), "cases": n6}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
