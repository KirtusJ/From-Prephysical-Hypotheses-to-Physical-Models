r"""check_redundant_followup2.py OUT -- Director Z6, 11 December 2026. Second follow-up to check_redundant.py.
Written after reading run1 back, for two reasons found in that readback:
 (i) the docstring of check_redundant.py advertises "every sharp start", but its F5 loop uses only the all-zero start;
 (ii) F4' shows the count's support depends on the number u of untouched copies, so "the count sees nothing" would be
     a sentence without a test. Both predicates below are written before this program's first run.

 F5' (exact) for k = 1..4, every E in {1..k}, every sharp start s of C(k, E) and every start bit e of one extra copy
     R_{k+1} that no phase acts on (C(k+1, E), start (s, e) with A last): the total variation between the square end
     laws of (S, R1..Rk) in C(k, E) and in C(k+1, E) is 0 when E is a proper subset and 1/2 when E = {1..k}.
 F6  (exact) count, every C(k, E) and sharp start: the end law of all bits is uniform on the set
     {b : b_i XOR b_j = start_i XOR start_j for every pair i, j of untouched copies} and zero off it.
"""
import sys, os, json, itertools
from fractions import Fraction as Fr
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'check_redundant.py')).read().split("R = {}; ok1 = True")[0]
src = src.replace('out = sys.argv[1]\nassert not os.path.exists(out), "refusing to overwrite " + out\n', '')
ns = {}; exec(src, ns); build, run = ns['build'], ns['run']
def marg(law, idx):
    m = {}
    for b, w in law.items():
        key = tuple(b[i] for i in idx); m[key] = m.get(key, Fr(0)) + w
    return m
ok5 = True; ok6 = True; n5 = 0; n6 = 0; tvs = {}; fails = []
for k in range(1, 5):
    for m in range(k + 1):
        for E in itertools.combinations(range(1, k + 1), m):
            Q, ix, P = build(k, E); Q2, ix2, P2 = build(k + 1, E); n = len(Q)
            unt = [i for i in range(1, k + 1) if i not in E]
            for s in itertools.product((0, 1), repeat=n):
                a = marg(run(ix, P, s)[0], list(range(k + 1)))
                for e in (0, 1):
                    s2 = s[:k + 1] + (e,) + s[k + 1:]
                    b = marg(run(ix2, P2, s2)[0], list(range(k + 1)))
                    d = sum(abs(a.get(x, Fr(0)) - b.get(x, Fr(0))) for x in set(a) | set(b)) / 2
                    want = Fr(1, 2) if m == k else Fr(0)
                    n5 += 1; tvs[str(d)] = tvs.get(str(d), 0) + 1
                    if d != want: ok5 = False; fails.append(("F5'", k, E, s, e, str(d)))
                ct = run(ix, P, s)[1]; n6 += 1
                allowed = [b for b in itertools.product((0, 1), repeat=n)
                           if all(b[i] ^ b[j] == s[i] ^ s[j] for i, j in itertools.combinations(unt, 2))]
                w = Fr(1, len(allowed))
                if set(ct) != set(allowed) or any(ct[b] != w for b in allowed):
                    ok6 = False; fails.append(("F6", k, E, s))
R = {"F5'": {"pass": bool(ok5), "value": {"cases (carrier, start, e)": n5, "TV values with counts": tvs}},
     "F6": {"pass": bool(ok6), "value": {"cases (carrier, start)": n6}},
     "failures (first 20)": [str(x) for x in fails[:20]]}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
