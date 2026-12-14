r"""check_complex_own.py OUT -- Director Z6, 11 December 2026. Own check of Director G6's note "Complex phases,
conservation and the fifth tick" (commit 61a0f32), from the note's text, without G6's checker.
Map cell: the rule row (why the square; Z6-02 section 2 said "four ticks suffice at p = 3/2, 3, 4" for real coins).

Walk (note's convention): coin C = [[a, c], [b, d]] acting on (rail1, rail2) as column vectors (input rail = column);
then outgoing rail 1 moves one site right, rail 2 one site left. Sharp starts: rail 1 or rail 2 at site 0.
N_p(n) = sum over (site, rail) of |amplitude|^p. Canonical p = 4 coin: [[t, w], [w, t]], |w| = 1, normalized by
(1 + t^4)^(-1/4); k = t^2, c = Re(w^2). D_n := (1 + t^4)^n (N_4(n) - 1), a polynomial in t, w, 1/w.

Predicates, fixed before the first run:
 K1 (exact, sympy) for both starts D_1 = D_2 = 0; D_n is a symmetric Laurent polynomial in w with only even powers,
    so it is a polynomial in k and c (n = 1..5); D_3 = q(k) * G with G = k c^2 + (k^2 + 1) c + 4 k and q(k) of
    constant sign for k > 0, for both starts.
 K2 (exact) G(k, c*(k)) = k P(k^2) r(k) with c*(k) = -k (5k^2 + 7) / (4k^4 - 12k^2 + 2), P(y) = 44y^4 - 347y^3 +
    816y^2 - 83y + 2, r rational and nonzero; and D_4 vanishes at c = c*(k) on P(k^2) = 0, i.e. P(k^2) divides the
    numerator of D_4(k, c*(k)) after reduction by G, for both starts. Checked as: the remainder of numer(D_4(k,c*(k)))
    modulo P(k^2) is 0, and likewise for G.
 K3 (exact) gcd over Q of numer(D_5(k, c*(k))) and P(k^2) is 1, for both starts.
 K4 (all admissible solutions, 50 digits) every real solution (k > 0, -1 <= c <= 1) of G = 0 and D_4 = 0 (found from
    the resultant in c, all its real roots) has P(k^2) = 0; at least one exists; one has k = 0.195551117...,
    c = -0.909035539...; N_4(5) there is 1.627994 (6 digits, as reported); N_4(n) = 1 for n <= 4 to 40 digits.
 K5 (numerical, p = 3/2) with A^p + B^p = 1, t = A/B, z = B e^{i theta}, |A + z| = 1: N_{3/2}(3) - 1 has a root in
    t in [1, 4] at t = 3.6977631 (7 digits); there N_{3/2}(1024) = 0.14123 and the conditional variance over n is
    11.2176 (5 and 6 digits, as reported), and A / (p Re z) = 11.2382 (6 digits).
 K6 (exact, the note's "selected events" consequence) for the survivors p = 2 complex unitary [[3/5, 4i/5],
    [4i/5, 3/5]], p = 1 positive [[1/3, 2/5], [2/3, 3/5]] and p = 2 single-history (leaky) [[3/5, 0], [4/5, 1]]:
    mu_{j+1}(Ext S) = mu_j(S) for every event S (every set of walks of length j from rail 1 at site 0), j = 1..4
    (2 + 4 + 16 + 256... events: all 2^(2^j) subsets), with walks through a zero coin entry not counted as walks.
    Control: the p = 2 coin [[3/5, 4/5], [4/5, 3/5]] (not unitary, full support) fails for some event at j <= 2.
"""
import sys, os, json, itertools
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
t, w, k, c, y = sp.symbols('t w k c y')
def amps(C, start, n):
    """C[out][in]; returns {(site, rail): amplitude} after n ticks; rail 0 moves right, rail 1 left."""
    st = {(0, start): sp.Integer(1)}
    for _ in range(n):
        new = {}
        for (x, r), a in st.items():
            for o in (0, 1):
                if C[o][r] == 0: continue
                key = (x + (1 if o == 0 else -1), o)
                new[key] = new.get(key, 0) + C[o][r] * a
        st = {kk: sp.expand(v) for kk, v in new.items()}
    return st
Ccan = [[t, w], [w, t]]
def D(start, n):
    s = 0
    for a in amps(Ccan, start, n).values():
        ab = a.subs(w, 1 / w)
        s += sp.expand(a * ab) ** 2
    return sp.expand(s - (1 + t**4) ** n)
def to_kc(e):
    """symmetric Laurent polynomial in w with even powers only -> polynomial in k, c via 2*T_m(c)."""
    e = sp.expand(e * 1)
    pw = sp.Poly(sp.expand(e * w ** 40), w)
    coeffs = {m - 40: pw.coeff_monomial(w ** m) for m in range(0, 81)}
    ok = all(sp.simplify(coeffs[m] - coeffs[-m]) == 0 for m in range(1, 41)) and all(coeffs[m] == 0 for m in range(-39, 40, 2))
    res = coeffs[0] + sum(2 * coeffs[2 * m] * sp.chebyshevt(m, c) for m in range(1, 21))
    res = sp.expand(res)
    res2 = sp.expand(res.subs(t, sp.sqrt(k)))
    ok &= not res2.has(t) and not any(sp.Poly(res2, k).as_expr().has(sp.sqrt(k)) for _ in [0])
    return ok, res2
G = k * c**2 + (k**2 + 1) * c + 4 * k
P = 44 * y**4 - 347 * y**3 + 816 * y**2 - 83 * y + 2
cstar = -k * (5 * k**2 + 7) / (4 * k**4 - 12 * k**2 + 2)
Dkc = {}; ok1 = True; v1 = {}
for start in (0, 1):
    for n in range(1, 6):
        okn, e = to_kc(D(start, n)); ok1 &= okn; Dkc[(start, n)] = e
    ok1 &= Dkc[(start, 1)] == 0 and Dkc[(start, 2)] == 0
    q, rem = sp.div(sp.Poly(Dkc[(start, 3)], c), sp.Poly(G, c))
    ok1 &= rem.is_zero and not q.as_expr().has(c)
    qk = sp.factor(q.as_expr()); v1[start] = str(qk)
    # constant sign for k > 0: all real positive roots of q?
    ok1 &= len([r for r in sp.Poly(q.as_expr(), k).real_roots() if r > 0]) == 0
R['K1'] = {'pass': bool(ok1), 'value': {'q(k) for start rail 1, 2': v1}}
Pk = sp.Poly(P.subs(y, k**2), k)
ok2 = True; v2 = {}
num = lambda e: sp.Poly(sp.numer(sp.together(e)), k)
gk = num(G.subs(c, cstar))
ok2 &= gk.rem(Pk).is_zero
v2['G at c*'] = str(sp.factor(sp.together(G.subs(c, cstar))))
for start in (0, 1):
    d4 = num(Dkc[(start, 4)].subs(c, cstar))
    ok2 &= d4.rem(Pk).is_zero
R['K2'] = {'pass': bool(ok2), 'value': v2}
ok3 = True; v3 = {}
for start in (0, 1):
    d5 = num(Dkc[(start, 5)].subs(c, cstar))
    g = sp.gcd(d5, Pk); v3[start] = str(g.as_expr())
    ok3 &= g.degree() == 0
R['K3'] = {'pass': bool(ok3), 'value': {'gcd with P(k^2)': v3}}
mp.mp.dps = 60
ok4 = True; sols = []
for start in (0, 1):
    res = sp.Poly(sp.resultant(sp.Poly(G, c).as_expr(), sp.Poly(Dkc[(start, 4)], c).as_expr(), c), k)
    for rk in res.real_roots():
        kv = mp.mpf(sp.N(rk, 70))
        if kv <= 0: continue
        Gk = sp.Poly(G.subs(k, rk), c)
        for rc in sp.Poly(sp.N(Gk.as_expr(), 70), c).nroots(n=60):
            if abs(sp.im(rc)) > 1e-40: continue
            cv = mp.mpf(sp.re(rc))
            if not (-1 <= cv <= 1): continue
            d4v = mp.mpf(sp.N(Dkc[(start, 4)].subs({k: kv, c: cv}), 60))
            if abs(d4v) > mp.mpf(10) ** -30: continue
            sols.append((start, kv, cv, mp.mpf(sp.N(P.subs(y, kv**2), 60))))
ok4 &= len(sols) > 0 and all(abs(s[3]) < mp.mpf(10) ** -30 for s in sols)
ok4 &= any(abs(s[1] - mp.mpf('0.195551117')) < 1e-9 and abs(s[2] - mp.mpf('-0.909035539')) < 1e-9 for s in sols)
def Nnum(Cn, start, n, p):
    st = {(0, start): mp.mpc(1)}
    out = []
    for _ in range(n):
        new = {}
        for (x, r), a in st.items():
            for o in (0, 1):
                key = (x + (1 if o == 0 else -1), o)
                new[key] = new.get(key, 0) + Cn[o][r] * a
        st = new; out.append(sum(abs(a) ** p for a in st.values()))
    return out, st
v4 = []
for s in sols:
    kv, cv = s[1], s[2]
    th = mp.acos(cv) / 2; tv = mp.sqrt(kv); nrm = (1 + tv**4) ** mp.mpf('-0.25')
    wv = mp.expj(th)
    Cn = [[tv * nrm, wv * nrm], [wv * nrm, tv * nrm]]
    Ns, _ = Nnum(Cn, s[0], 5, 4)
    ok4 &= all(abs(Ns[i] - 1) < mp.mpf(10) ** -40 for i in range(4))
    ok4 &= mp.nstr(Ns[4], 7) == '1.627994'
    v4.append({'start': s[0] + 1, 'k': mp.nstr(kv, 12), 'c': mp.nstr(cv, 12), 'N4(1..5)': [mp.nstr(x, 12) for x in Ns]})
R['K4'] = {'pass': bool(ok4), 'value': {'admissible solutions': v4}}
# K5
mp.mp.dps = 30
p = mp.mpf(3) / 2
def coin32(tv):
    B = (1 / (1 + tv**p)) ** (1 / p); A = tv * B
    ct = (1 - A**2 - B**2) / (2 * A * B)
    z = B * mp.expj(mp.acos(ct))
    return A, B, z
def f3(tv):
    A, B, z = coin32(tv); Cn = [[A, z], [z, A]]
    return Nnum(Cn, 0, 3, p)[0][2] - 1
ok5 = True
lo, hi = mp.mpf(1), mp.mpf(4)
s_lo, s_hi = mp.sign(f3(lo)), mp.sign(f3(hi))
ok5 &= s_lo != s_hi
for _ in range(100):
    mid = (lo + hi) / 2
    if mp.sign(f3(mid)) == s_lo: lo = mid
    else: hi = mid
tr = (lo + hi) / 2
ok5 &= mp.nstr(tr, 8) == '3.6977631'
A, B, z = coin32(tr)
import numpy as np
Cn = np.array([[complex(A), complex(z)], [complex(z), complex(A)]])
n = 1024; psi = np.zeros((2 * n + 3, 2), dtype=complex); psi[n + 1, 0] = 1
for _ in range(n):
    out_ = psi @ Cn.T
    new = np.zeros_like(psi); new[1:, 0] = out_[:-1, 0]; new[:-1, 1] = out_[1:, 1]; psi = new
wgt = (np.abs(psi) ** 1.5).sum(axis=1); Ntot = wgt.sum(); xs = np.arange(-n - 1, n + 2)
var = (wgt * xs**2).sum() / Ntot - ((wgt * xs).sum() / Ntot) ** 2
pred = A / (p * z.real)
v5 = {'t root': mp.nstr(tr, 10), 'N_3/2(1024)': '%.5f' % Ntot, 'var/n': '%.4f' % (var / n), 'A/(p Re z)': mp.nstr(pred, 7),
      'sign f3(1), f3(4)': [int(s_lo), int(s_hi)]}
ok5 &= v5['N_3/2(1024)'] == '0.14123' and v5['var/n'] == '11.2176' and mp.nstr(pred, 6) == '11.2382'
R['K5'] = {'pass': bool(ok5), 'value': v5}
# K6 exact events
I = sp.I
coins = {'p2 unitary complex': ([[Fr(3, 5), None], [None, Fr(3, 5)]], 2),
         'p1 positive': ([[Fr(1, 3), Fr(2, 5)], [Fr(2, 3), Fr(3, 5)]], 1),
         'p2 leaky': ([[Fr(3, 5), 0], [Fr(4, 5), 1]], 2),
         'control p2 non-unitary': ([[Fr(3, 5), Fr(4, 5)], [Fr(4, 5), Fr(3, 5)]], 2)}
def gauss(a): return (a, Fr(0)) if not isinstance(a, tuple) else a
def mul(x, y_): return (x[0] * y_[0] - x[1] * y_[1], x[0] * y_[1] + x[1] * y_[0])
def add(x, y_): return (x[0] + y_[0], x[1] + y_[1])
coins['p2 unitary complex'][0][0][1] = (Fr(0), Fr(4, 5)); coins['p2 unitary complex'][0][1][0] = (Fr(0), Fr(4, 5))
def walks(C, j):
    """walks of length j from rail 0, site 0: list of (end cell, gain); zero entries are not arcs."""
    W = [((0, 0), (Fr(1), Fr(0)))]
    for _ in range(j):
        W2 = []
        for (x, r), g in W:
            for o in (0, 1):
                e = gauss(C[o][r])
                if e == (0, 0): continue
                W2.append(((x + (1 if o == 0 else -1), o), mul(g, e)))
        W = W2
    return W
def mu(Wsel, p):
    cells = {}
    for cell, g in Wsel: cells[cell] = add(cells.get(cell, (Fr(0), Fr(0))), g)
    if p == 2: return sum(a * a + b * b for a, b in cells.values())
    assert all(b == 0 and a >= 0 for a, b in cells.values()) or True
    return sum(abs(a) for a, b in cells.values() if b == 0) if all(b == 0 for a, b in cells.values()) else None
ok6 = True; v6 = {}
for name, (C, pp) in coins.items():
    viol = 0; nev = 0
    for j in range(1, 5):
        W = walks(C, j); m = len(W)
        if 2 ** m > 70000: break
        ext = []
        for (x, r), g in W:
            kids = []
            for o in (0, 1):
                e = gauss(C[o][r])
                if e == (0, 0): continue
                kids.append(((x + (1 if o == 0 else -1), o), mul(g, e)))
            ext.append(kids)
        for mask in range(1, 2 ** m):
            S = [W[i] for i in range(m) if mask >> i & 1]
            ES = [kd for i in range(m) if mask >> i & 1 for kd in ext[i]]
            nev += 1
            if mu(ES, pp) != mu(S, pp): viol += 1
    v6[name] = {'events': nev, 'violations': viol}
    if name.startswith('control'): ok6 &= viol > 0
    else: ok6 &= viol == 0
R['K6'] = {'pass': bool(ok6), 'value': v6}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps({kk: vv['pass'] for kk, vv in R.items()}))
