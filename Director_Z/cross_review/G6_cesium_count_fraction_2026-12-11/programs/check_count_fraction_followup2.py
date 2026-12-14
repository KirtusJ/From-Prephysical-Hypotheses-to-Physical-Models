r"""check_count_fraction_followup2.py OUT -- Director Z6, 11 December 2026. A question G's note does not print, written
before this program's first run: is the pure square (alpha = 0, Theta = 25) compatible with the same table under the
same exact conditional law (margins 166, 142, column 158, observed X = 131)?
 Y6 reported, not decided by a threshold: the lower tail P(X <= 131; Theta = 25); the two-sided equal-tail 95% interval
    for Theta (0.025 in each tail); the interval for alpha it maps to through Theta(alpha) = (10-6a)(5-2a)/(2+2a)
    (alpha = 0 is excluded at that level exactly when the upper Theta limit is below 25).
"""
import sys, os, json
from math import comb
import mpmath as mp
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
mp.mp.dps = 50
nA, nC, m, k = 166, 142, 158, 131
lo, hi = max(0, m - nC), min(nA, m)
def law(theta):
    w = [mp.mpf(comb(nA, x) * comb(nC, m - x)) * mp.mpf(theta) ** x for x in range(lo, hi + 1)]
    s = sum(w); return [v / s for v in w]
low = lambda th: sum(law(th)[:k - lo + 1]); upp = lambda th: sum(law(th)[k - lo:])
def solve(f, level, a, b, increasing):
    for _ in range(200):
        c = (a + b) / 2
        if (f(c) < level) == increasing: a = c
        else: b = c
    return (a + b) / 2
th_lo = solve(upp, mp.mpf('0.025'), mp.mpf(1), mp.mpf(200), True)     # upper tail increases with theta
th_hi = solve(low, mp.mpf('0.025'), mp.mpf(1), mp.mpf(200), False)    # lower tail decreases with theta
Th = lambda a: (10 - 6 * a) * (5 - 2 * a) / (2 + 2 * a)
inv = lambda t: solve(lambda a: -Th(a), -t, mp.mpf(0), mp.mpf(1), True)
R = {'Y6': {'P(X <= 131; Theta = 25)': mp.nstr(low(25), 6), 'Theta 95% two-sided': [mp.nstr(th_lo, 8), mp.nstr(th_hi, 8)],
            'alpha interval': [mp.nstr(inv(th_hi), 6) if th_hi < 25 else '0', mp.nstr(inv(th_lo), 6)],
            'sample odds': mp.nstr(mp.mpf(131 * 115) / (35 * 27), 8)}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
