r"""check_acr07.py OUT -- Director Z6, 11 December 2026. Own checks of the computational claims that ACR07
(source/Prephysical_Latest_Repository_Audit_07.md and the summary posted with it) makes about Director Z's records.
Exact arithmetic throughout (integers, Fractions, sympy) unless a line says otherwise. Hadamard convention of Z6-02:
M[to][from], rail + first, rail + moves +1; signed Hadamard coin [[1,1],[1,-1]] (unnormalized).

 A1 (exact) phi(6) = 37 control. From the sharp start (0,+) or (0,-) the full endpoint amplitudes have modulus
    different from 6 at every t = 1..6 (so the full totals of phi equal the square totals). At t = 5 there are
    at least 3 histories of sign +1 ending at (1,+) and at least 3 ending at (1,-) from one sharp start; the event
    of three of each has vector (3,3) there, phi-weight 18, and its one-tick extension has vector (6, 0) at
    (2,+) and (0,-), phi-weight 37 != 2 * 18. Reported: which start, and how many + histories at each rail.
 A2 (exact) the two coins of the audit's section 8.2: leaky [[a,0],[b,1]] with a = 3/5, b = 4/5 at p = 2:
    N_2(t) = 1 for t <= 12 from both starts and no endpoint receives two nonzero histories; positive coin all 1/2
    at p = 1: N_1(t) = 1 for t <= 12 from both starts and some endpoint receives two nonzero histories first at
    t = 3 (as stated) -- reported first t.
 A3 (exact, sympy) p = 4, x = (5 - sqrt21)/10, A = x^(1/4), B = (1-x)^(1/4), coin [[A,-B],[B,A]]: N_4(t) = 1
    for t = 1,2,3 from both starts and N_4(4) = (643 - 6 sqrt21)/625.
 A4 (exact) Z6-03 at T = 5, sign convention '--', start (1,+): square weight on the tree 5/8, count weight 11/16.
 A5 (exact) Z6-03: the vertex (1,+) has no predecessor in D(m) for both m (so the normalized step is not onto);
    every other line vertex within x <= 30 has exactly two predecessors... reported, not required.
 A6 (exact) F = [I + (X(x)Z + Z(x)X)/2]/4: equals the four-product mixture of the audit; its local marginals
    are I/2; its correlation matrix T_ij = tr(F s_i (x) s_j) has rank 2; for a two-product mixture
    p a1 b1^T + (1-p) a2 b2^T with p a1 + (1-p) a2 = 0 the correlation matrix has rank <= 1 (checked
    symbolically with generic symbols).
 A7 (exact) 181,500,000,000 * 256 = 46,464,000,000,000.
 A8 (exact) the numerical PSD gate of check_gemini_audit_followup.py (min of 40-digit eigenvalues > -1e-30)
    accepts the matrix -1e-40 * I_4, which is not PSD.
"""
import sys, os, json, itertools
from fractions import Fraction as Fr
import sympy as sp
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
def hist(M, start, T):
    st = {start: [1]}; res = []
    for _ in range(T):
        new = {}
        for (x, a), amps in st.items():
            ia = 0 if a == 1 else 1
            for ib, b in ((0, 1), (1, -1)):
                new.setdefault((x + b, b), []).extend([w * M[ib][ia] for w in amps])
        st = new; res.append(st)
    return res
Hd = [[1, 1], [1, -1]]
ok = True; info = {}
for start in ((0, 1), (0, -1)):
    hs = hist(Hd, start, 6)
    if any(abs(sum(v)) == 6 for st in hs for v in st.values()): ok = False
    st5 = hs[4]
    plus_p = sum(1 for w in st5.get((1, 1), []) if w == 1); plus_m = sum(1 for w in st5.get((1, -1), []) if w == 1)
    info[str(start)] = {"+ histories at (1,+)": plus_p, "+ histories at (1,-)": plus_m}
    if plus_p >= 3 and plus_m >= 3: info["usable start"] = str(start)
# extension of event: three +1 at (1,+), three +1 at (1,-)
ev = {(1, 1): 3, (1, -1): 3}
ext = {}
for (x, a), amp in ev.items():
    ia = 0 if a == 1 else 1
    for ib, b in ((0, 1), (1, -1)): ext[(x + b, b)] = ext.get((x + b, b), 0) + Hd[ib][ia] * amp
phi = lambda n: 37 if abs(n) == 6 else n * n
w0 = sum(phi(v) for v in ev.values()); w1 = sum(phi(v) for v in ext.values())
ok &= "usable start" in info and ext == {(2, 1): 6, (0, -1): 0} and w0 == 18 and w1 == 37
info.update({"extension": {str(k): v for k, v in ext.items()}, "weights": [w0, w1]})
R["A1"] = {"pass": bool(ok), "value": info}
lk = [[Fr(3, 5), Fr(0)], [Fr(4, 5), Fr(1)]]; ok = True
for start in ((0, 1), (0, -1)):
    for st in hist(lk, start, 12):
        ok &= sum(sum(v)**2 for v in st.values()) == 1
        ok &= all(sum(1 for w in v if w != 0) <= 1 for v in st.values())
ps = [[Fr(1, 2), Fr(1, 2)], [Fr(1, 2), Fr(1, 2)]]; first = None
for start in ((0, 1), (0, -1)):
    for t, st in enumerate(hist(ps, start, 12), 1):
        ok &= sum(abs(sum(v)) for v in st.values()) == 1
        if first is None and any(sum(1 for w in v if w != 0) > 1 for v in st.values()): first = t
R["A2"] = {"pass": bool(ok and first == 3), "value": {"first merge tick (positive coin)": first}}
x = (5 - sp.sqrt(21)) / 10; A = x**sp.Rational(1, 4); B = (1 - x)**sp.Rational(1, 4)
M4 = [[A, -B], [B, A]]; vals = {}; ok = True
for start in ((0, 1), (0, -1)):
    st = {start: sp.Integer(1)}
    for t in range(1, 5):
        new = {}
        for (xx, a), amp in st.items():
            ia = 0 if a == 1 else 1
            for ib, b in ((0, 1), (1, -1)): new[(xx + b, b)] = new.get((xx + b, b), 0) + M4[ib][ia] * amp
        st = new
        N = sp.nsimplify(sp.simplify(sp.expand(sum(v**4 for v in st.values()))))
        vals[str((start, t))] = str(N)
        if t <= 3: ok &= sp.simplify(N - 1) == 0
        else: ok &= sp.simplify(N - (643 - 6 * sp.sqrt(21)) / 625) == 0
R["A3"] = {"pass": bool(ok), "value": vals}
def succ(v, m):
    if v[0] == 'T': return [(('T', v[1] + '0'), 1), (('T', v[1] + '1'), 1)]
    xx, a = v; Lv = (xx - 1, -1) if xx >= 2 else ('T', '')
    return [((xx + 1, 1), -1 if (m == '++' and a == 1) else 1), (Lv, -1 if (m == '--' and a == -1) else 1)]
st = {(1, 1): (1, 1)}; 
for _ in range(5):
    new = {}
    for v, (amp, n) in st.items():
        for w, g in succ(v, '--'):
            a0, n0 = new.get(w, (0, 0)); new[w] = (a0 + g * amp, n0 + n)
    st = new
sq = sum(Fr(a * a, 32) for v, (a, n) in st.items() if v[0] == 'T'); ct = sum(Fr(n, 32) for v, (a, n) in st.items() if v[0] == 'T')
R["A4"] = {"pass": sq == Fr(5, 8) and ct == Fr(11, 16), "value": {"square": str(sq), "count": str(ct)}}
ok = True; nopred = {}
for m in ('--', '++'):
    verts = [(xx, a) for xx in range(1, 32) for a in (1, -1)]
    pred = {v: 0 for v in verts}
    for v in verts:
        for w, g in succ(v, m):
            if w in pred: pred[w] += 1
    nopred[m] = [str(v) for v in verts[:-2] if pred[v] == 0 and v[0] <= 30]
    ok &= nopred[m] == [str((1, 1))]
R["A5"] = {"pass": bool(ok), "value": {"line vertices x<=30 without predecessor": nopred}}
I2 = sp.eye(2); X = sp.Matrix([[0, 1], [1, 0]]); Y = sp.Matrix([[0, -sp.I], [sp.I, 0]]); Z = sp.Matrix([[1, 0], [0, -1]])
kr = sp.kronecker_product
Fm = (sp.eye(4) + (kr(X, Z) + kr(Z, X)) / 2) / 4
P = lambda Aop, s: (I2 + s * Aop) / 2
F4 = (kr(P(X, 1), P(Z, 1)) + kr(P(X, -1), P(Z, -1)) + kr(P(Z, 1), P(X, 1)) + kr(P(Z, -1), P(X, -1))) / 4
Tm = sp.Matrix(3, 3, lambda i, j: (Fm * kr([X, Y, Z][i], [X, Y, Z][j])).trace())
pa = sp.Symbol('p', positive=True); a1 = sp.Matrix(sp.symbols('a1:4', real=True)); b1 = sp.Matrix(sp.symbols('b1:4', real=True))
a2 = -pa / (1 - pa) * a1; b2 = -pa / (1 - pa) * b1
C2 = sp.simplify(pa * a1 * b1.T + (1 - pa) * a2 * b2.T)
okF = sp.simplify(Fm - F4) == sp.zeros(4, 4) and Tm.rank() == 2 and C2.rank(simplify=True) <= 1
marg_ok = all(sp.simplify((Fm * kr(Pm, I2)).trace()) == 0 and sp.simplify((Fm * kr(I2, Pm)).trace()) == 0 for Pm in (X, Y, Z))
R["A6"] = {"pass": bool(okF and marg_ok), "value": {"T": str(Tm), "rank T": Tm.rank(), "rank two-product correlation": C2.rank(simplify=True)}}
R["A7"] = {"pass": 181500000000 * 256 == 46464000000000, "value": 181500000000 * 256}
Mneg = -sp.Rational(1, 10**40) * sp.eye(4)
gate = min(sp.re(sp.N(e, 40)) for e in Mneg.eigenvals(multiple=True)) > -sp.Float(10)**-30
R["A8"] = {"pass": bool(gate), "value": {"gate accepts -1e-40 I": bool(gate)}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps(R, default=str))
