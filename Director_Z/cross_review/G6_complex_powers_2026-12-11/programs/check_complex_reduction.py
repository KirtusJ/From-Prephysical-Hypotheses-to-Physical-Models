r"""check_complex_reduction.py OUT -- Director Z6, 11 December 2026. Follow-up to check_complex_own.py (all six passed at
the first run, which by itself is weak evidence). That program checked only the canonical form [[t, w], [w, t]]. This
one tests G6's reduction: every full-support complex coin [[a, c], [b, d]] with column p-weights 1 that conserves both
sharp-start totals at tick 3 has |a| = |d| and |b| = |c| (p > 1, p != 2).

 K7 (numerical search, reported as a measurement, not a proof) p in {3/2, 3, 4}: 60 restarts each of a least-squares
    solve of the two tick-3 equations in (|a|, |c|, phi) with |b| = (1 - |a|^p)^(1/p), |d| = (1 - |c|^p)^(1/p),
    a = |a|, b = |b|, c = |c|, d = |d| e^{i phi} (row and column phases fixed, which the note shows is no loss).
    Reported: number of solutions with residual below 1e-24 and |a|, |c| in (0.01, 0.99); for those, the largest
    ||a| - |d|| and ||b| - |c||, and the spread (max - min) of |a| among them, so the size of the first is read against
    the second. Predicate: the largest ||a| - |d|| is below 1e-6 times the spread of |a|.
"""
import sys, os, json
import numpy as np
from scipy.optimize import least_squares
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
def N3(C, start, p):
    st = {(0, start): 1 + 0j}
    for _ in range(3):
        new = {}
        for (x, r), a in st.items():
            for o in (0, 1):
                key = (x + (1 if o == 0 else -1), o); new[key] = new.get(key, 0) + C[o][r] * a
        st = new
    return sum(abs(v) ** p for v in st.values())
def coin(v, p):
    A, Cc, ph = v
    B = (1 - A ** p) ** (1 / p); Dd = (1 - Cc ** p) ** (1 / p)
    return [[A, Cc], [B, Dd * np.exp(1j * ph)]], B, Dd
rng = np.random.default_rng(20261211)
R = {}; ok = True
for p in (1.5, 3.0, 4.0):
    sols = []
    for _ in range(60):
        x0 = [rng.uniform(0.05, 0.95), rng.uniform(0.05, 0.95), rng.uniform(-np.pi, np.pi)]
        f = lambda v: [N3(coin(v, p)[0], 0, p) - 1, N3(coin(v, p)[0], 1, p) - 1]
        r = least_squares(f, x0, bounds=([0.01, 0.01, -4], [0.99, 0.99, 4]), xtol=1e-15, ftol=1e-15, gtol=1e-15)
        if sum(e * e for e in r.fun) < 1e-24 and 0.01 < r.x[0] < 0.99 and 0.01 < r.x[1] < 0.99:
            C, B, Dd = coin(r.x, p); sols.append((r.x[0], B, r.x[1], Dd))
    if sols:
        dad = max(abs(s[0] - s[3]) for s in sols); dbc = max(abs(s[1] - s[2]) for s in sols)
        spread = max(s[0] for s in sols) - min(s[0] for s in sols)
        ok &= dad < 1e-6 * spread and dbc < 1e-6 * spread
    else:
        dad = dbc = spread = None; ok = False
    R[str(p)] = {'solutions': len(sols), 'max ||a|-|d||': dad, 'max ||b|-|c||': dbc, 'spread of |a|': spread}
R = {'K7': {'pass': bool(ok), 'value': R}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
