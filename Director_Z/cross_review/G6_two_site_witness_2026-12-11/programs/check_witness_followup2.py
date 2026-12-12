"""Second follow-up: V3 of check_witness_followup.py FAILED (kept) because the bracket written into the predicate,
0.4924 < t* < 0.4926, was this reviewer's rough estimate and the root is 0.49266. The other parts of V3 are restated.

Usage: python3 check_witness_followup2.py <new result.json>     (refuses to overwrite)

Predicate, fixed before the first run (exact rational sign evaluations).
V3'  W(t) = t^4 - 4t^2 + 12t - 5 has W'(t) = 4t^3 - 8t + 12 >= 4 on [0, 1] (since 12 - 8t >= 4 there), W(0) = -5 < 0,
     W(1) = 4 > 0, so exactly one root t* in (0, 1); W(4926/10000) < 0 < W(4927/10000); W(1/2) = 1/16;
     and sqrt(2) - 1 < 4926/10000 (as 0.4926 + 1 squared exceeds 2).
"""
import sys, os, json
from fractions import Fraction as Fr
out = sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
W = lambda t: t**4 - 4 * t**2 + 12 * t - 5
lo, hi = Fr(4926, 10000), Fr(4927, 10000)
ok = W(Fr(0)) == -5 and W(Fr(1)) == 4 and W(lo) < 0 < W(hi) and W(Fr(1, 2)) == Fr(1, 16) and (lo + 1) ** 2 > 2 and all(12 - 8 * Fr(k, 100) >= 4 for k in range(101))
R = {"V3'": {"result": "PASS" if ok else "FAIL", "value": {"W(0.4926)": float(W(lo)), "W(0.4927)": float(W(hi)), "W(1/2)": str(W(Fr(1, 2)))}}}
with open(out, "x") as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
