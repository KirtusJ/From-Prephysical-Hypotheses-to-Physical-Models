r"""check_eraser_followup2.py OUT -- Director Z6, 11 December 2026. Follow-up to E9 of check_eraser_followup.py,
which FAILED and is kept: it guessed that the end law shifts as (S XOR s0, R XOR r0); the printed laws show it does
not (the record is read through H_R, which does not commute with flipping R). Written AFTER the laws were printed:

 E9' (exact) variant b (qubits S R A), one period from each of the 8 sharp starts (s0, r0, a0) at phase 0:
     P(S XOR R = s0) = 1 and P(S = 0) = 1/2 under the square; under the count every end vertex has weight 1/8.
 E10 (exact) the same for variant d with R2 (16 starts): P(S XOR R XOR R2 = s0) = 1 under the square.
"""
import sys, os, json, itertools, importlib.util
from fractions import Fraction as F
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'check_eraser_followup.py')).read().split("R = {}; e1 = {}; ok = True")[0]
src = src.replace('out = sys.argv[1]\nassert not os.path.exists(out), "refusing to overwrite " + out\n', '')
ns = {}; exec(src, ns); V, succ = ns['V'], ns['succ']
def run(Qs, P, start):
    st = {(0, start): (1, 1)}
    for _ in range(len(P)):
        new = {}
        for (kk, b), (amp, n) in st.items():
            for k2, b2, g in succ(Qs, P, kk, b):
                a0, n0 = new.get((k2, b2), (0, 0)); new[(k2, b2)] = (a0 + g * amp, n0 + n)
        st = new
    T = len(P)
    return {v[1]: F(a * a, 2**T) for v, (a, n) in st.items()}, {v[1]: F(n, 2**T) for v, (a, n) in st.items()}
R = {}; ok = True; bad = []
for st0 in itertools.product((0, 1), repeat=3):
    sq, ct = run(*V['b'], st0)
    par = sum(w for b, w in sq.items() if (b[0] ^ b[1]) == st0[0]); s0m = sum(w for b, w in sq.items() if b[0] == 0)
    good = par == 1 and s0m == F(1, 2) and set(ct.values()) == {F(1, 8)} and len(ct) == 8
    ok &= good
    if not good: bad.append(st0)
R["E9'"] = {"pass": bool(ok), "value": {"starts": 8, "failing": [list(b) for b in bad]}}
ok = True; bad = []
for st0 in itertools.product((0, 1), repeat=4):
    sq, ct = run(*V['d'], st0)
    par = sum(w for b, w in sq.items() if (b[0] ^ b[1] ^ b[2]) == st0[0])
    if par != 1: ok = False; bad.append(st0)
R["E10"] = {"pass": bool(ok), "value": {"starts": 16, "failing": [list(b) for b in bad]}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
