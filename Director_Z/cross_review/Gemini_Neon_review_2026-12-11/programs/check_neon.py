"""Check of the relayed review "Gemini Neon" (received through the principal,
11 December 2026) against own computation. The review is data; nothing in it
is taken as given. Floats are used where stated; exact where stated.

Walk convention (the review names none): coin C = [[a,b],[c,d]] acts on the
rail, column j is the image of rail j; then rail 0 moves x -> x+1 and rail 1
moves x -> x-1. N_p(n) = sum over (x, rail) of |amplitude|^p, columns of C
normalized in the p-norm. Start rail 0 unless said.

Predicates, fixed before the first run:
 A1 (mpmath, 30 digits) W(t) = t^4 - 4t^2 + 12t - 5 has one root in (0,1),
    equal to 0.4926629843 to ten places; it rounds to 0.4927 at four places.
 A2 (mpmath) with T = 1/atanh(t): T(t*) = 1.853325, T(sqrt2 - 1) = 2.269185,
    T(1/2) = 1.820478 to six places; T(t*)/Tc = 81.6736 per cent and the
    complement 18.3264 per cent to four places; (T(t*) - T(1/2))/T(1/2) =
    1.8043 per cent to four places.
 B1 (float, 1e-12) tick-3 identity, 1000 random complex coins with
    p-normalized columns for each p in {1.25, 1.5, 3, 4, 6}:
    N_p(3) - 1 = |c|^p (|2ab|^p + |ad+bc|^p - |a|^p - |b|^p)  from rail 0, and
    N_p(3) - 1 = |b|^p (|2cd|^p + |ad+bc|^p - |c|^p - |d|^p)  from rail 1.
 B2 (float, 1e-9) for symmetric magnitudes a = u s, b = c = s, d = u s e^{i th}
    with cos th given by the review's formula, N_p(3) = 1 from both rails, on
    the eight table rows.
 B3 (float) the eight table rows: N_p(4) = 1 to 1e-6 at the printed u*, the
    formula's cos th equals the printed value to 2e-7, and N_p(5) - 1 equals
    the printed value to 2e-7 relative or 2e-8 absolute, from rail 0; and the
    same N_p(4), N_p(5) from rail 1 (reported).
 B4 (float; a grid, not a proof) for p = 1.1, 1.2, ..., 8.0 without 2.0:
    the number of sign changes of N_p(4) - 1 along the tick-3 curve on a
    grid of 40,000 values of u, log-spaced in [1e-3, 1e2], excluding points
    where the formula gives |cos th| > 1 or a negative base. Predicate as
    the review words it: exactly one for every p, and N_p(5) > 1 there.
 C1 (exact, sympy) D = XZ + ZX: D^2 = 2I + 2 YY; (I + D + YY)/4 is a rank-one
    projector whose reduced state is I/2; its expectation in rho(t) =
    (I + t XZ + t ZX + t^2 YY)/4 is (1+t)^2/4.
 C2 (exact) eigenvalue table of W_op = K - V + 2(D1 + D2) - 4 with
    K = C1 C2, V = (D1 - I)(D2 - I), C = YY (this side's record of G6's
    score): on the joint spectral projectors it is 4, 0, 0, 0, -4, -12, 0,
    -12, -20 for (d1,d2) = ++, +0, +-, 0+, 00, 0-, -+, -0, --; and for two
    independent copies of rho(t) its expectation is t^4 - 4t^2 + 12t - 5.
 C3 (linear program, scipy HiGHS; feasibility decided by the solver) the
    review's optimality claim, in the form: for t in {0.42, 0.45, 0.48,
    0.4926} there is a distribution on the nine cells with every marginal
    weight of + and of - at most 1/2 that has the same <K>, <V>, <D1 + D2>
    as two independent copies of rho(t); for t in {0.4928, 0.5, 0.6} there
    is none.
 E1 (exact, sympy) T(z) = 1/(z - i): T(T(T(z))) = z; fixed points (i +-
    sqrt 3)/2.
"""
import sys, json, itertools
import numpy as np, mpmath as mp, sympy as sp
from scipy.optimize import linprog, brentq
out = sys.argv[1]; fh = open(out, 'x'); R = {}
mp.mp.dps = 30
W = lambda t: t**4 - 4*t**2 + 12*t - 5
ts = mp.findroot(W, 0.49); roots = [r for r in mp.polyroots([1, 0, -4, 12, -5]) if abs(mp.im(r)) < 1e-20 and 0 < mp.re(r) < 1]
R['A1'] = bool(len(roots) == 1 and mp.nstr(ts, 10) == '0.4926629843' and round(float(ts), 4) == 0.4927); R['tstar'] = mp.nstr(ts, 15)
Tf = lambda t: 1 / mp.atanh(t); Tc = Tf(mp.sqrt(2) - 1)
vals = dict(Tstar=Tf(ts), Tc=Tc, Thalf=Tf(mp.mpf(1)/2), kept=100*Tf(ts)/Tc, missed=100*(1 - Tf(ts)/Tc), shift=100*(Tf(ts) - Tf(mp.mpf(1)/2))/Tf(mp.mpf(1)/2))
R['A2_values'] = {k: mp.nstr(v, 10) for k, v in vals.items()}
R['A2'] = bool(mp.nstr(vals['Tstar'], 7) == '1.853325' and mp.nstr(vals['Tc'], 7) == '2.269185' and mp.nstr(vals['Thalf'], 7) == '1.820478'
               and mp.nstr(vals['kept'], 6) == '81.6736' and mp.nstr(vals['missed'], 6) == '18.3264' and mp.nstr(vals['shift'], 5) == '1.8043')
def walk(C, n, rail, p):
    st = {(0, rail): 1 + 0j}; res = []
    for _ in range(n):
        new = {}
        for (x, r), am in st.items():
            for r2 in (0, 1):
                key = (x + (1 if r2 == 0 else -1), r2); new[key] = new.get(key, 0) + C[r2][r] * am
        st = new; res.append(sum(abs(v) ** p for v in st.values()))
    return res
rng = np.random.default_rng(1); b1 = True; worst = 0
for p in (1.25, 1.5, 3, 4, 6):
    for _ in range(1000):
        z = rng.normal(size=4) + 1j * rng.normal(size=4); a, b, c, d = z
        n0 = (abs(a)**p + abs(c)**p) ** (1/p); n1 = (abs(b)**p + abs(d)**p) ** (1/p); a, c, b, d = a/n0, c/n0, b/n1, d/n1
        C = [[a, b], [c, d]]
        e0 = walk(C, 3, 0, p)[2] - 1 - abs(c)**p * (abs(2*a*b)**p + abs(a*d+b*c)**p - abs(a)**p - abs(b)**p)
        e1 = walk(C, 3, 1, p)[2] - 1 - abs(b)**p * (abs(2*c*d)**p + abs(a*d+b*c)**p - abs(c)**p - abs(d)**p)
        worst = max(worst, abs(e0), abs(e1))
R['B1'] = bool(worst < 1e-12); R['B1_worst'] = worst
def cosf(u, p):
    base = (1 + u**p)**2 - 2**p * u**p
    return ((base) ** (2/p) - 1 - u**4) / (2 * u**2) if base >= 0 else None
def coin(u, p, ct):
    s = (1 + u**p) ** (-1/p); th = np.arccos(ct)
    return [[u*s, s], [s, u*s*np.exp(1j*th)]]
table = [(1.25, 1.9655516, -0.0608905, 0.00712965), (1.5, 1.7356567, -0.4992847, 0.01723103), (1.75, 1.5887126, -0.7678123, 0.02206586),
         (2.5, 0.3826782, -0.9886957, 0.09447620), (3.0, 0.4162303, -0.9827392, 0.23849389), (4.0, 0.4422116, -0.9090355, 0.62799372),
         (6.0, 0.4585972, -0.6974416, 2.18153000), (8.0, 0.4687547, -0.5668592, 5.69048412)]
b2 = True; b3 = True; rows = []
for p, u, ct, ex in table:
    cf = cosf(u, p); C = coin(u, p, cf); w0 = walk(C, 5, 0, p); w1 = walk(C, 5, 1, p)
    b2 &= abs(w0[2] - 1) < 1e-9 and abs(w1[2] - 1) < 1e-9
    ok = abs(w0[3] - 1) < 1e-6 and abs(cf - ct) < 2e-7 and (abs(w0[4] - 1 - ex) < max(2e-7 * abs(ex), 2e-8))
    b3 &= ok; rows.append([p, u, cf, ct, w0[3] - 1, w0[4] - 1, ex, w1[3] - 1, w1[4] - 1, bool(ok)])
R['B2'] = bool(b2); R['B3'] = bool(b3); R['B3_rows'] = rows
us = np.logspace(-3, 2, 40000); b4 = True; scan = []
for pi in range(11, 81):
    if pi == 20: continue
    p = pi / 10; f = []
    for u in us:
        ct = cosf(u, p)
        f.append(None if (ct is None or abs(ct) > 1) else walk(coin(u, p, ct), 4, 0, p)[3] - 1)
    rts = []
    for i in range(len(us) - 1):
        if f[i] is not None and f[i+1] is not None and f[i] * f[i+1] < 0:
            g = lambda u: walk(coin(u, p, cosf(u, p)), 4, 0, p)[3] - 1
            r = brentq(g, us[i], us[i+1], xtol=1e-13); n5 = walk(coin(r, p, cosf(r, p)), 5, 0, p)[4] - 1
            rts.append([r, cosf(r, p), n5])
    nadm = sum(1 for v in f if v is not None)
    scan.append([p, nadm, rts]); b4 &= (len(rts) == 1 and rts[0][2] > 0)
R['B4'] = bool(b4); R['B4_scan'] = scan
I2 = sp.eye(2); X = sp.Matrix([[0, 1], [1, 0]]); Y = sp.Matrix([[0, -sp.I], [sp.I, 0]]); Z = sp.Matrix([[1, 0], [0, -1]])
kp = sp.kronecker_product; A = kp(X, Z); B = kp(Z, X); Cc = kp(Y, Y); Dm = A + B; t = sp.symbols('t', real=True)
Pp = (sp.eye(4) + Dm + Cc) / 4; rho = (sp.eye(4) + t*A + t*B + t**2*Cc) / 4
red = sp.Matrix(2, 2, lambda i, j: sum(Pp[2*i + k, 2*j + k] for k in range(2)))
R['C1'] = bool(Dm**2 == 2*sp.eye(4) + 2*Cc and Pp**2 == Pp and Pp.rank() == 1 and red == I2/2 and sp.expand((rho*Pp).trace() - (1 + t)**2/4) == 0)
P0 = (sp.eye(4) - Cc) / 2; Pm = (sp.eye(4) - Dm + Cc) / 4; proj = {'+': Pp, '0': P0, '-': Pm}
I4 = sp.eye(4); Wop = kp(Cc, Cc) - kp(Dm - I4, Dm - I4) + 2*(kp(Dm, I4) + kp(I4, Dm)) - 4*sp.eye(16)
exp_tab = {'++': 4, '+0': 0, '+-': 0, '0+': 0, '00': -4, '0-': -12, '-+': 0, '-0': -12, '--': -20}
c2 = all(Wop * kp(proj[k[0]], proj[k[1]]) == v * kp(proj[k[0]], proj[k[1]]) for k, v in exp_tab.items())
c2 &= sp.expand((Wop * kp(rho, rho)).trace() - (t**4 - 4*t**2 + 12*t - 5)) == 0
R['C2'] = bool(c2)
dv = {'+': 2, '0': 0, '-': -2}; cv = {'+': 1, '0': -1, '-': 1}; cells = [a + b for a in '+0-' for b in '+0-']
def feas(tv):
    pm = {'+': (1 + tv)**2 / 4, '0': (1 - tv**2) / 2, '-': (1 - tv)**2 / 4}
    q = np.array([pm[k[0]] * pm[k[1]] for k in cells])
    rowsA = [[1]*9, [cv[k[0]]*cv[k[1]] for k in cells], [(dv[k[0]] - 1)*(dv[k[1]] - 1) for k in cells], [dv[k[0]] + dv[k[1]] for k in cells]]
    beq = [float(np.dot(r, q)) for r in rowsA]
    Aub = [[1 if k[0] == s else 0 for k in cells] for s in '+-'] + [[1 if k[1] == s else 0 for k in cells] for s in '+-']
    r = linprog(np.zeros(9), A_ub=Aub, b_ub=[0.5]*4, A_eq=rowsA, b_eq=beq, bounds=[(0, 1)]*9, method='highs')
    return r.status == 0
fz = {str(tv): bool(feas(tv)) for tv in (0.42, 0.45, 0.48, 0.4926, 0.4928, 0.5, 0.6)}
R['C3_feasible'] = fz; R['C3'] = bool(all(fz[k] for k in ('0.42', '0.45', '0.48', '0.4926')) and not any(fz[k] for k in ('0.4928', '0.5', '0.6')))
z = sp.symbols('z'); Tm = lambda w: 1 / (w - sp.I)
R['E1'] = bool(sp.simplify(Tm(Tm(Tm(z))) - z) == 0 and all(sp.simplify(Tm(w) - w) == 0 for w in ((sp.I + sp.sqrt(3))/2, (sp.I - sp.sqrt(3))/2)))
json.dump(R, fh, indent=1, default=float); fh.close()
for k in ('A1', 'A2', 'B1', 'B2', 'B3', 'B4', 'C1', 'C2', 'C3', 'E1'): print(k, R[k])
print(R['tstar'], R['A2_values']); print(R['C3_feasible'])
for r in rows: print(r)
bad = [s for s in scan if len(s[2]) != 1]; print('scan p count', len(scan), 'not exactly one root:', [(s[0], len(s[2])) for s in bad][:40])
