"""Follow-up to check_neon.py after B3 and B4 failed. Both failures are
examined as possible faults of the checker; the first run is kept.

 B3: at p = 8 the formula's cos th at the PRINTED u* differed from the
     printed cos th by 3.1e-7 against my tolerance 2e-7. The tolerance did
     not allow for the rounding of u* to seven digits.
 B4: the scan counted hundreds of sign changes for p >= 3.9. Suspected:
     floating noise where N_p(4) - 1 is zero to rounding.

Predicates, fixed before this run:
 B3' for each table row, solve N_p(4) = 1 on the tick-3 curve myself
     (brentq, xtol 1e-14) starting from a bracket of +-1e-3 around the
     printed u*; then the root, the formula's cos th at the root and
     N_p(5) - 1 at the root each equal the printed value when rounded to the
     number of decimals printed (7, 7 and 8).
 B4' the scan of check_neon.py with a sign change counted only if both
     neighbouring values exceed 1e-9 in modulus (far above the rounding
     noise of a sum of at most 10 terms of order one, about 1e-15, and far
     below any printed excess). Predicate as the review words it: exactly
     one root for every p in 1.1 .. 8.0 without 2.0, with N_p(5) > 1 there.
     Reported: for each p the number of discarded small sign changes and
     the range of u where they sit; and the root for each p.
 B5  reported, not predicted: the same count from rail 1 at five p values.
"""
import sys, json
import numpy as np
from scipy.optimize import brentq
out = sys.argv[1]; fh = open(out, 'x'); R = {}
def walk(C, n, rail, p):
    st = {(0, rail): 1 + 0j}; res = []
    for _ in range(n):
        new = {}
        for (x, r), am in st.items():
            for r2 in (0, 1):
                key = (x + (1 if r2 == 0 else -1), r2); new[key] = new.get(key, 0) + C[r2][r] * am
        st = new; res.append(sum(abs(v) ** p for v in st.values()))
    return res
def cosf(u, p):
    base = (1 + u**p)**2 - 2**p * u**p
    return ((base) ** (2/p) - 1 - u**4) / (2 * u**2) if base >= 0 else None
def coin(u, p, ct):
    s = (1 + u**p) ** (-1/p); th = np.arccos(ct)
    return [[u*s, s], [s, u*s*np.exp(1j*th)]]
g = lambda u, p, rail=0, n=4: walk(coin(u, p, cosf(u, p)), n, rail, p)[n-1] - 1
table = [(1.25, 1.9655516, -0.0608905, 0.00712965), (1.5, 1.7356567, -0.4992847, 0.01723103), (1.75, 1.5887126, -0.7678123, 0.02206586),
         (2.5, 0.3826782, -0.9886957, 0.09447620), (3.0, 0.4162303, -0.9827392, 0.23849389), (4.0, 0.4422116, -0.9090355, 0.62799372),
         (6.0, 0.4585972, -0.6974416, 2.18153000), (8.0, 0.4687547, -0.5668592, 5.69048412)]
b3 = True; rows = []
for p, u, ct, ex in table:
    r = brentq(lambda v: g(v, p), u - 1e-3, u + 1e-3, xtol=1e-14); c = cosf(r, p); n5 = g(r, p, 0, 5)
    ok = round(r, 7) == u and round(c, 7) == ct and round(n5, 8) == ex
    b3 &= ok; rows.append([p, r, c, n5, bool(ok)])
R['B3p'] = bool(b3); R['B3p_rows'] = rows
us = np.logspace(-3, 2, 40000); b4 = True; scan = []
def count(p, rail):
    f = []
    for u in us:
        ct = cosf(u, p); f.append(None if (ct is None or abs(ct) > 1) else g(u, p, rail))
    rts = []; small = []
    for i in range(len(us) - 1):
        if f[i] is not None and f[i+1] is not None and f[i] * f[i+1] < 0:
            if abs(f[i]) > 1e-9 and abs(f[i+1]) > 1e-9:
                r = brentq(lambda v: g(v, p, rail), us[i], us[i+1], xtol=1e-13); rts.append([r, cosf(r, p), g(r, p, rail, 5)])
            else: small.append(us[i])
    adm = [us[i] for i in range(len(us)) if f[i] is not None]
    return rts, small, (min(adm), max(adm)) if adm else None
for pi in range(11, 81):
    if pi == 20: continue
    p = pi / 10; rts, small, adm = count(p, 0)
    scan.append([p, rts, len(small), [min(small), max(small)] if small else None, adm]); b4 &= (len(rts) == 1 and rts[0][2] > 0)
R['B4p'] = bool(b4); R['B4p_scan'] = scan
R['B5'] = [[p, [x[:1] for x in count(p, 1)[0]]] for p in (1.5, 3.0, 4.0, 6.0, 8.0)]
json.dump(R, fh, indent=1, default=float); fh.close()
print('B3p', R['B3p'], 'B4p', R['B4p']); 
for r in rows: print(r)
print('not exactly one:', [(s[0], len(s[1])) for s in scan if len(s[1]) != 1])
print('roots sample:', [(s[0], round(s[1][0][0], 6), round(s[1][0][2], 5)) for s in scan if len(s[1]) == 1][::6])
print('small crossings:', [(s[0], s[2], s[3]) for s in scan if s[2]][:8]); print('admissible u range sample:', [(s[0], s[4]) for s in scan][::12]); print('B5', R['B5'])
