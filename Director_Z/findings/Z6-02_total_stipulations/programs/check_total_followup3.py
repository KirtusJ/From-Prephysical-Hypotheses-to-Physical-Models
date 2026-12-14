r"""check_total_followup3.py OUT -- Director Z6, 11 December 2026. Third follow-up on Q2 of check_total.py.
Q2'' FAILED at p = 3 and is kept: its bound kappa <= 10 * rho^(1/p) carried a constant 10 with no basis.
This run replaces the constant with an exact finite list and a measured separation.

 L = the 2x2 real matrices with entries in {0, 1, -1} that are either generalized permutations (8 matrices) or
     row funnels (one zero row, the other row with entries +1 or -1; 8 matrices).
 Q2a (exact, integers) every member of L has N_p = 1 for both sharp starts and t <= 6 (p-independent: every end
     vertex receives amplitudes whose sum is 0, 1 or -1 and exactly one is nonzero) and cancellation 0.
 Q2b (numerical, separation) solutions as in follow-up 2 (300 restarts per p, same seed). D = largest entrywise
     distance to the nearest member of L. For p = 3 and p = 4: the largest D over all solutions is at least 100
     times smaller than the smallest D over the p = 2 solutions that have kappa > 0.3. The factor 100 is the
     claim tested; both numbers are printed.
 Q2c (numerical, report with one predicate) p = 1: every solution has kappa < 1e-9 (as in follow-up 2) and the
     number whose columns have entries of one sign with absolute column sums within 1e-6 of 1 is reported;
     predicate: that number plus the number within 1e-6 of L equals the number of solutions.
"""
import sys, os, json, itertools
import numpy as np
from scipy.optimize import least_squares
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
def hist_amps(M, start, T):
    st = {start: [1]}; res = []
    for _ in range(T):
        new = {}
        for (x, a), amps in st.items():
            ia = 0 if a == 1 else 1
            for ib, b in ((0, 1), (1, -1)):
                new.setdefault((x + b, b), []).extend([w * M[ib][ia] for w in amps])
        st = new; res.append(st)
    return res
L = []
for s1 in (1, -1):
    for s2 in (1, -1):
        L += [(s1, 0, 0, s2), (0, s1, s2, 0), (s1, s2, 0, 0), (0, 0, s1, s2)]
assert len(set(L)) == 16
bad = []
for g in L:
    M = [[g[0], g[1]], [g[2], g[3]]]
    for start in ((0, 1), (0, -1)):
        for st in hist_amps(M, start, 6):
            sums = [sum(a) for a in st.values()]
            canc = max(sum(abs(x) for x in a) - abs(sum(a)) for a in st.values())
            if sorted(abs(s) for s in sums)[-1] != 1 or sum(1 for s in sums if s != 0) != 1 or canc != 0: bad.append(g)
R["Q2a"] = {"pass": not bad, "value": {"members": len(L), "failing": [list(b) for b in bad]}}
def resid(v, p):
    M = [[v[0], v[1]], [v[2], v[3]]]; r = []
    for start in ((0, 1), (0, -1)):
        for st in hist_amps(M, start, 6): r.append(sum(abs(sum(a))**p for a in st.values()) - 1.0)
    return np.array(r)
def cancellation(v):
    M = [[v[0], v[1]], [v[2], v[3]]]; worst = 0.0
    for start in ((0, 1), (0, -1)):
        for st in hist_amps(M, start, 6):
            for a in st.values(): worst = max(worst, sum(abs(x) for x in a) - abs(sum(a)))
    return worst
def D(v): return min(max(abs(v[k] - g[k]) for k in range(4)) for g in L)
nrng = np.random.default_rng(20261211); S = {}
for p in (1, 3, 4, 2):
    sols = []
    for _ in range(300):
        v0 = nrng.uniform(-1.2, 1.2, 4)
        try: sol = least_squares(resid, v0, args=(p,), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        except Exception: continue
        if 2 * sol.cost < 1e-18: sols.append((sol.x.copy(), D(sol.x), cancellation(sol.x)))
    S[p] = sols
ref = [d for _, d, c in S[2] if c > 0.3]
q2b = {"p=2 solutions with kappa > 0.3": len(ref), "smallest D among them": min(ref)}
ok = True
for p in (3, 4):
    big = max(d for _, d, _ in S[p]); q2b["p=%d" % p] = {"solutions": len(S[p]), "largest D": big, "ratio": min(ref) / big}
    ok &= 100 * big <= min(ref)
R["Q2b"] = {"pass": bool(ok), "value": q2b}
st = 0; inL = 0; kmax = 0.0
for x, d, c in S[1]:
    kmax = max(kmax, c)
    if d < 1e-6: inL += 1; continue
    cols = [(x[0], x[2]), (x[1], x[3])]
    if all((min(col) >= -1e-9 or max(col) <= 1e-9) and abs(abs(col[0]) + abs(col[1]) - 1) < 1e-6 for col in cols): st += 1
R["Q2c"] = {"pass": bool(kmax < 1e-9 and st + inL == len(S[1])), "value": {"solutions": len(S[1]), "within 1e-6 of L": inL, "one-signed columns with absolute sum 1": st, "largest kappa": kmax}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
