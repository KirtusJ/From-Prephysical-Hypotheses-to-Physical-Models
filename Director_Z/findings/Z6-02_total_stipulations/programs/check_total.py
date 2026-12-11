r"""check_total.py OUT -- Director Z6, 11 December 2026. Tests attached to the review of the program's total
stipulations (README.md of this folder). Line carrier: vertices (x, a), a = +-1; a tick applies a real 2x2 coin
M to the rail and moves rail + by +1 and rail - by -1. Seed 20261211. Exact arithmetic (sympy / integers) where a
predicate says exact; the search in Q2 is numerical (scipy least squares) and says so.

Predicates, fixed before the first run:
 Q1 (exact) for the coins C(theta) = [[c, s], [s, -c]] at theta = pi/4 and pi/6, from the start (0,+):
    N_p(t) = sum over end vertices of |amplitude|^p is 1 for every t = 1..6 when p = 2, and is NOT constant in t
    for each of p = 1, 3, 4, 6.
 Q2 (numerical) search over real 2x2 coins for N_p(t) = 1 at t = 1..6 from both starts (0,+), (0,-), 300 random
    restarts for each p in {1, 3, 4}: every solution found (residual below 1e-18 in the sum of squares) has NO
    interference, meaning that at every end vertex and every t <= 6 the amplitudes of the histories arriving
    there all have one sign (largest cancellation below 1e-7). Control: the same search at p = 2 finds solutions
    WITH interference (largest cancellation above 1e-2 in at least one solution).
    Reported: how many restarts converged for each p.
 Q3 (exact, integers) Sorkin's sum rules on the Hadamard line at t = 5 with mu(S) = sum over end vertices of
    (sum of signs of the histories of S ending there)^2: for 300 random triples of pairwise disjoint nonempty
    sets of histories, I_3 = mu(ABC) - mu(AB) - mu(AC) - mu(BC) + mu(A) + mu(B) + mu(C) = 0 for every triple, and
    I_2 = mu(AB) - mu(A) - mu(B) is nonzero for at least one pair; and for the fourth-power rule
    mu_4(S) = sum (.)^4 the same I_3 is nonzero for at least one triple.
 Q4 (exact rationals) spreading on the Hadamard line from (0,+): the variance of the end site under the count is
    exactly t for t = 1..60; under the square it exceeds 10 t at t = 60, and Var/t^2 changes by less than 2 per
    cent between t = 30 and t = 60. Reported: Var/t^2 at t = 60.
 Q5 (exact) one walker cannot tell a coin state from its complex conjugate: for the starts
    (1, i)/sqrt2, (3, 4i)/5, (1+2i, 2-i)/sqrt10 on the rails at site 0, the end-site distribution of the Hadamard
    walk equals that of the conjugate start at every t = 1..8; control: it differs from that of the start with
    the rails exchanged for at least one of them.
"""
import sys, os, json, random, math
from fractions import Fraction as Fr
from itertools import product
import sympy as sp
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
rng = random.Random(20261211)
R = {}
def rec(n, ok, val=None): R[n] = {"pass": bool(ok), "value": val}

def evolve(M, start, T, sym=True):
    st = {start: (sp.Integer(1) if sym else 1.0)}; res = []
    for _ in range(T):
        new = {}
        for (x, a), amp in st.items():
            ia = 0 if a == 1 else 1
            for ib, b in ((0, 1), (1, -1)):
                w = amp * M[ib][ia]
                if w != 0: new[(x + b, b)] = new.get((x + b, b), 0) + w
        st = new; res.append(dict(st))
    return res
q1 = {}
ok1 = True
for name, th in (("pi/4", sp.pi / 4), ("pi/6", sp.pi / 6)):
    c, s = sp.cos(th), sp.sin(th); M = [[c, s], [s, -c]]
    hist = evolve(M, (0, 1), 6)
    for p in (1, 2, 3, 4, 6):
        Ns = [sp.nsimplify(sp.simplify(sum(sp.Abs(v)**p for v in st.values()))) for st in hist]
        const = all(sp.simplify(n - Ns[0]) == 0 for n in Ns)
        q1["%s p=%d" % (name, p)] = {"constant": const, "N(1..3)": [str(n) for n in Ns[:3]]}
        ok1 &= (const and sp.simplify(Ns[0] - 1) == 0) if p == 2 else (not const)
rec('Q1', ok1, q1)

import numpy as np
from scipy.optimize import least_squares
def hist_amps(M, start, T):
    """per t: dict end vertex -> list of history amplitudes"""
    st = {start: [1.0]}; res = []
    for _ in range(T):
        new = {}
        for (x, a), amps in st.items():
            ia = 0 if a == 1 else 1
            for ib, b in ((0, 1), (1, -1)):
                m = M[ib][ia]
                new.setdefault((x + b, b), []).extend([w * m for w in amps])
        st = new; res.append(st)
    return res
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
q2 = {}; ok2 = True
nrng = np.random.default_rng(20261211)
for p in (1, 3, 4, 2):
    found = 0; worst = 0.0; withint = 0
    for _ in range(300):
        v0 = nrng.uniform(-1.2, 1.2, 4)
        try: sol = least_squares(resid, v0, args=(p,), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        except Exception: continue
        if 2 * sol.cost < 1e-18:
            found += 1; cz = cancellation(sol.x); worst = max(worst, cz); withint += int(cz > 1e-2)
    q2["p=%d" % p] = {"restarts": 300, "solutions": found, "largest cancellation": float(worst), "solutions with interference": withint}
    if p == 2: ok2 &= (found > 0 and withint > 0)
    else: ok2 &= (found > 0 and worst < 1e-7)
rec('Q2', ok2, q2)

T = 5; Hs = []
for w in product((1, -1), repeat=T):
    x = 0; a = 1; sg = 1
    for b in w:
        if a == -1 and b == -1: sg = -sg
        x += b; a = b
    Hs.append(((x, a), sg))
def mu(S, p=2):
    acc = {}
    for i in S: acc[Hs[i][0]] = acc.get(Hs[i][0], 0) + Hs[i][1]
    return sum(abs(v)**p for v in acc.values())
i3bad = 0; i2nz = 0; i3four = 0
for _ in range(300):
    lab = [rng.randrange(4) for _ in Hs]
    A, B, C = ([i for i, l in enumerate(lab) if l == k] for k in (0, 1, 2))
    if not (A and B and C): continue
    for p, store in ((2, None), (4, None)):
        I3 = mu(A + B + C, p) - mu(A + B, p) - mu(A + C, p) - mu(B + C, p) + mu(A, p) + mu(B, p) + mu(C, p)
        if p == 2: i3bad += (I3 != 0)
        else: i3four += (I3 != 0)
    i2nz += (mu(A + B) - mu(A) - mu(B) != 0)
rec('Q3', i3bad == 0 and i2nz > 0 and i3four > 0, {"triples": 300, "I3 nonzero (square)": i3bad, "I2 nonzero (square)": i2nz, "I3 nonzero (fourth power)": i3four})

half = Fr(1, 2); var_c = []; var_s = []
st = {(0, 1): Fr(1)}   # amplitudes times sqrt2^t kept as integers: use integer amplitudes
ist = {(0, 1): 1}
for t in range(1, 61):
    new = {}
    for (x, a), amp in ist.items():
        for b in (1, -1):
            w = -amp if (a == -1 and b == -1) else amp
            new[(x + b, b)] = new.get((x + b, b), 0) + w
    ist = new
    tot = 2**t; pr = {}
    for (x, a), amp in ist.items(): pr[x] = pr.get(x, 0) + Fr(amp * amp, tot)
    assert sum(pr.values()) == 1
    m = sum(x * p for x, p in pr.items()); var_s.append(sum(x * x * p for x, p in pr.items()) - m * m)
    cn = {x: Fr(math.comb(t, (t + x) // 2), tot) for x in range(-t, t + 1, 2)}
    mc = sum(x * p for x, p in cn.items()); var_c.append(sum(x * x * p for x, p in cn.items()) - mc * mc)
r60 = var_s[59] / 3600; r30 = var_s[29] / 900
rec('Q4', all(var_c[t - 1] == t for t in range(1, 61)) and var_s[59] > 600 and abs(float(r60 / r30) - 1) < 0.02, {"Var/t^2 at 30": float(r30), "Var/t^2 at 60": float(r60), "Var(count)/t": 1})

def dist(start_vec, T):
    c = sp.sqrt(2) / 2; M = [[c, c], [c, -c]]
    st = {(0, 1): start_vec[0], (0, -1): start_vec[1]}; res = []
    for _ in range(T):
        new = {}
        for (x, a), amp in st.items():
            ia = 0 if a == 1 else 1
            for ib, b in ((0, 1), (1, -1)):
                new[(x + b, b)] = new.get((x + b, b), 0) + amp * M[ib][ia]
        st = new; pr = {}
        for (x, a), amp in st.items(): pr[x] = pr.get(x, 0) + sp.simplify(amp * sp.conjugate(amp))
        res.append({x: sp.nsimplify(sp.simplify(v)) for x, v in pr.items()})
    return res
I = sp.I
starts = [(1 / sp.sqrt(2), I / sp.sqrt(2)), (sp.Rational(3, 5), sp.Rational(4, 5) * I), ((1 + 2 * I) / sp.sqrt(10), (2 - I) / sp.sqrt(10))]
same = True; differs = False
for v in starts:
    d1 = dist(v, 8); d2 = dist((sp.conjugate(v[0]), sp.conjugate(v[1])), 8); d3 = dist((v[1], v[0]), 8)
    same &= all(all(sp.simplify(d1[t][x] - d2[t].get(x, 0)) == 0 for x in d1[t]) for t in range(8))
    differs |= any(any(sp.simplify(d1[t][x] - d3[t].get(x, 0)) != 0 for x in d1[t]) for t in range(8))
rec('Q5', same and differs, {"starts": 3, "ticks": 8})
R['summary'] = {"predicates": 5, "passed": sum(1 for k in ('Q1', 'Q2', 'Q3', 'Q4', 'Q5') if R[k]["pass"]), "failed": [k for k in ('Q1', 'Q2', 'Q3', 'Q4', 'Q5') if not R[k]["pass"]]}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R['summary'])); print(json.dumps({k: R[k]["value"] for k in ('Q2', 'Q3', 'Q4')}))
print(json.dumps({k: v["constant"] for k, v in R['Q1']["value"].items()}))
