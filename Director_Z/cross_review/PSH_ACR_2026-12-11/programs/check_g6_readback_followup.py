"""Follow-up to runs/g6_readback_run1, where G1c FAILED: the value came back as
tanh(log 2), which the program compared with 3/5 by structure and not by value
(a checker defect; the failed run is kept).

Usage: python3 check_g6_readback_followup.py <new result.json>   (refuses to overwrite)

Predicate, fixed before the run:
G1c'  With exact rational weights 2^M (h = log 2, beta = 1), uniform microstates M=(-1,1) and
      M=(-2,0,0,0,0,0,0,2) give <M> = 3/5 and 30/41; and Var(M) at h=0 is 1 for both.
"""
import sys, os, json
from fractions import Fraction as F
out = sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
res = []
for vals in ([-1, 1], [-2, 0, 0, 0, 0, 0, 0, 2]):
    w = [F(2)**v for v in vals]
    mean = sum(v*wi for v, wi in zip(vals, w))/sum(w)
    var0 = F(sum(v*v for v in vals), len(vals)) - F(sum(vals), len(vals))**2
    res.append((mean, var0))
ok = res == [(F(3, 5), 1), (F(30, 41), 1)]
R = {"G1c'": {"result": "PASS" if ok else "FAIL", "value": str(res)}}
with open(out, "x") as fh: json.dump(R, fh, indent=1)
print(R)
