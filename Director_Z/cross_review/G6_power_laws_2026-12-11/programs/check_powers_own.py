r"""check_powers_own.py OUT -- Director Z6, 11 December 2026. Own check of Director G6's note "Which power laws
survive a sharp start on a line?" (commit a90c765, copy in source/), written with this side's own walk code
(the convention of Z6-02: M[to][from], rail + first, rail + moves +1; the note's "first outgoing rail shifts right").

 W1 (exact) the coin (t,-1; 1,t): the tick-4 amplitudes from the rail-+ start, sorted by site then rail (+ before -?
    the note says "increasing site then rail order"; both rail orders are tried), equal the note's list
    t^3, -t^2, t^3-2t, 1-2t^2, t^3-2t, -3t^2, t^3, t^4 up to the order of rails within a site; reported which order.
 W2 (exact) p = 4: with q = t^2, the tick-3 defect numerator is proportional to g = q^2-5q+1 and the tick-4 defect
    numerator to q*F, F = 4q^4-35q^3+24q^2-13q+2; resultant(g, F) != 0; the two roots of g give normalized
    tick-4 excess (18 -+ 6 sqrt 21)/625.
 W3 (agreement with this side's earlier independent numbers) Z6-02 Q2e found N_p(4)-1 = -0.0017308138 (p=3),
    -0.015192727 (p=4), 0.00094035335 (p=3/2) for rotation-like coins consistent to tick 3; the note's values at
    p=4 ((18-6 sqrt21)/625) and p=3/2 (interval (0.00094034, 0.00094037)) contain them to the digits printed.
 W4 (exact) p = 1: 200 random column-normalized coins with integer-ratio entries (Fractions), abcd >= 0: N_1(h) = 1
    for h = 1..12 from both starts; 200 with abcd < 0: N_1(3) < 1 from at least one start.
 W5 (numerical, 50 digits) the all-time step: for the tick-3 survivors at p = 3 and p = 3/2 found in Z6-02 Q2e,
    |N_p(h)^(1/p) - ...| is not needed; checked instead: ||psi_h||_2 = lambda^h exactly up to rounding, and the
    Holder bound ||psi_h||_p >= m_h^(1/p-1/2) lambda^h (p=3) resp. <= (p=3/2) holds for h = 3..60, m_h = 2(h+1);
    and N_3(60) > 1.1, N_{3/2}(60) < 0.9 (the defect does not return to zero).
"""
import sys, os, json, random
from fractions import Fraction as Fr
import sympy as sp
from mpmath import mp, mpf, sqrt as msqrt
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
def walk(M, start, T, zero=0):
    st = {start: 1}; res = []
    for _ in range(T):
        new = {}
        for (x, a), amp in st.items():
            ia = 0 if a == 1 else 1
            for ib, b in ((0, 1), (1, -1)):
                new[(x + b, b)] = new.get((x + b, b), zero) + M[ib][ia] * amp
        st = new; res.append(st)
    return res
t = sp.Symbol('t', positive=True)
M = [[t, -1], [1, t]]
st4 = walk(M, (0, 1), 4)[-1]
want = [t**3, -t**2, t**3 - 2*t, 1 - 2*t**2, t**3 - 2*t, -3*t**2, t**3, t**4]
w1 = {}
for name, rk in (("rail + first", lambda a: -a), ("rail - first", lambda a: a)):
    keys = sorted(st4, key=lambda k: (k[0], rk(k[1])))
    vals = [sp.expand(st4[k]) for k in keys]
    full = []
    for x in range(-4, 5):
        for a in sorted((1, -1), key=rk):
            if any(k == (x, a) for k in st4): full.append(sp.expand(st4[(x, a)]))
    w1[name] = [str(v) for v in full]
    w1[name + " matches"] = len(full) == 8 and all(sp.expand(a - b) == 0 for a, b in zip(full, want))
R["W1"] = {"pass": bool(w1["rail + first matches"] or w1["rail - first matches"]), "value": w1}
q = sp.Symbol('q', positive=True)
def defect(T, p, startrail):
    stT = walk(M, (0, startrail), T)[-1]
    return sp.expand(sum(sp.expand(v)**p for v in stT.values()) - (1 + t**p)**T)
d3a = sp.factor(defect(3, 4, 1).subs(t, sp.sqrt(q))); d3b = sp.factor(defect(3, 4, -1).subs(t, sp.sqrt(q)))
d4 = sp.factor(defect(4, 4, 1).subs(t, sp.sqrt(q)))
g = q**2 - 5*q + 1; F = 4*q**4 - 35*q**3 + 24*q**2 - 13*q + 2
ok3 = sp.rem(sp.numer(sp.together(d3a)), g, q) == 0 and sp.rem(sp.numer(sp.together(d3b)), g, q) == 0
ok4 = sp.simplify(sp.numer(sp.together(d4)) / (q * F)).is_constant()
res = sp.resultant(g, F, q)
ex = []
for r in sp.solve(g, q):
    ex.append(sp.nsimplify(sp.simplify((defect(4, 4, 1) / (1 + t**4)**4).subs(t, sp.sqrt(r)))))
want_ex = sorted([(18 - 6*sp.sqrt(21)) / 625, (18 + 6*sp.sqrt(21)) / 625], key=lambda z: float(z))
exs = sorted(ex, key=lambda z: float(z))
okex = all(sp.simplify(a - b) == 0 for a, b in zip(exs, want_ex))
R["W2"] = {"pass": bool(ok3 and ok4 and res != 0 and okex), "value": {"tick-3 defect divisible by g (both starts)": bool(ok3), "tick-4 numerator = const*q*F": bool(ok4), "resultant": str(res), "excesses": [str(e) for e in exs], "excesses equal note": bool(okex)}}
mine = {"p=3": -0.0017308138, "p=4": -0.015192727, "p=3/2": 0.00094035335}
note4 = float((18 - 6*sp.sqrt(21)) / 625)
R["W3"] = {"pass": bool(abs(note4 - mine["p=4"]) < 5e-10 and 0.00094034 < mine["p=3/2"] < 0.00094037), "value": {"note p=4": note4, "mine p=4": mine["p=4"], "note p=3/2 interval": [0.00094034, 0.00094037], "mine p=3/2": mine["p=3/2"], "p=3": "note gives no number (gcd certificate); not compared"}}
rng = random.Random(20261211); okpos = 0; okneg = 0
def col(u, v):
    s = abs(u) + abs(v); return Fr(u, s), Fr(v, s)
for _ in range(200):
    while True:
        a_, b_, c_, d_ = [rng.choice([-1, 1]) * rng.randint(1, 9) for _ in range(4)]
        if a_ * b_ * c_ * d_ > 0: break
    a, b = col(a_, b_); c, d = col(c_, d_); Mm = [[a, c], [b, d]]
    if all(sum(abs(v) for v in st.values()) == 1 for s0 in ((0, 1), (0, -1)) for st in walk(Mm, s0, 12, Fr(0))): okpos += 1
for _ in range(200):
    while True:
        a_, b_, c_, d_ = [rng.choice([-1, 1]) * rng.randint(1, 9) for _ in range(4)]
        if a_ * b_ * c_ * d_ < 0: break
    a, b = col(a_, b_); c, d = col(c_, d_); Mm = [[a, c], [b, d]]
    if any(sum(abs(v) for v in walk(Mm, s0, 3, Fr(0))[-1].values()) < 1 for s0 in ((0, 1), (0, -1))): okneg += 1
R["W4"] = {"pass": okpos == 200 and okneg == 200, "value": {"abcd>0 conserved to 12": okpos, "abcd<0 lose at 3": okneg, "of": 200}}
mp.dps = 50; w5 = {}; ok = True
for p, (A, B) in ((mpf(3), (mpf('0.411605833144'), mpf('0.976193061503'))), (mpf(3) / 2, (mpf('0.217722517909'), mpf('0.931070882967')))):
    # re-solve the tick-3 root to 50 digits from the Z6-02 equation, then build the coin
    from mpmath import findroot
    f = lambda x: abs(x**(2 / p) - (1 - x)**(2 / p))**p - x**2 - (1 - x)**2 + (2**p - 2) * x * (1 - x)
    x = findroot(f, (mpf('1e-6'), mpf('0.5')), solver='anderson'); A = x**(1 / p); B = (1 - x)**(1 / p)
    Mm = [[A, -B], [B, A]]; lam = msqrt(A**2 + B**2); good = True; Np = []
    for h, st in enumerate(walk(Mm, (0, 1), 60, mpf(0)), start=1):
        n2 = msqrt(sum(v**2 for v in st.values())); npn = sum(abs(v)**p for v in st.values())**(1 / p)
        if abs(n2 - lam**h) > mpf(10)**-30: good = False
        if h >= 3:
            bound = mpf(2 * (h + 1))**(1 / p - mpf(1) / 2) * lam**h
            if (p > 2 and npn < bound * (1 - mpf(10)**-30)) or (p < 2 and npn > bound * (1 + mpf(10)**-30)): good = False
        Np.append(npn**p)
    endok = Np[-1] > 1.1 if p > 2 else Np[-1] < 0.9
    ok &= bool(good and endok)
    w5["p=" + mp.nstr(p, 3)] = {"lambda": mp.nstr(lam, 12), "N_p(60)": mp.nstr(Np[-1], 10), "norms and bound hold": bool(good)}
R["W5"] = {"pass": bool(ok), "value": w5}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
