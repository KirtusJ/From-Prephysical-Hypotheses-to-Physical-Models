r"""check_loop.py OUT -- Director Z6, 11 December 2026. Own check of Director G6's note "Four forward ticks on a loop
and what their returns identify" (commit 420622ff, copy in SOURCE_Four_forward_ticks_on_a_loop.md), written from the
note's text without its checker. Map cell: "Records and measurement" (what walker-only records can identify).

Model read from the note: sites x mod 4, rails R, L. A tick applies H = [[1,1],[1,-1]]/sqrt2 to the rail pair, then
R moves +1 and L moves -1. Start at site 0. Program bits (b1,b2,b3): bit 1 multiplies both rails at the addressed
site by -1 right after the tick; addressed sites 3, 0, 1 after ticks 1, 2, 3. Seam: an amplitude crossing from site 3
to site 0 is multiplied by u, from 0 to 3 by 1/u. The note leaves open (a) which rail is the first row of H and
(b) whether "011" lists b1 b2 b3 or b3 b2 b1. Both are varied; every predicate reports which conventions pass.

 L1 (exact) at u = 1, after 4 ticks, the 2x2 block from the input rails at site 0 to the output rails at site 0 is
    I, X, Z, ZX for programs 111, 011, 110, 010 (exactly, not up to phase), and every other site carries zero.
 L2 (exact) at u = 1 the same four programs with the middle bit off send all amplitude to site 2.
 L3 (exact, sympy) for program 111 with symbol u the site-0 block equals K(u) = (1/4)[[3+u, u-1],[1-1/u, 3+1/u]],
    and K^dagger K = (K + K^dagger)/2 = p I with p = (3 + cos phi)/4 for u = e^{i phi}.
 L4 (exact) eight ticks, program repeated (111 then 111; 010 then 010, the second copy addressing the same sites
    after ticks 5, 6, 7), no read at tick 4, origin probability summed over both rails and averaged over the two
    input rails: for u = e^{i phi} it equals (50 + 17 C1 - 2 C2 - C3)/64 resp. (34 + 17 C1 + 14 C2 - C3)/64 with
    Cj = cos(j phi); checked as a trigonometric identity at 7 values of phi including 0, pi/2, pi.
 L5 (exact) table: p4, p_I, p_ZX = 3/4 each for phases +1, -1 equally likely; 3/4, 13/16, 5/16 for fixed i;
    3/4, 25/32, 17/32 for uniform phase (mean over the 8th roots of unity, which is exact for these Laurent degrees).
 L6 (exact) persistence: for phases +1, -1 equally likely, two walkers through program 111 both return with
    probability 5/8 if the phase persists and 9/16 under independent resets.
 L7 (exact) the 66-launch rule: with counts 0-27 / 28-43 / 44-66 at the origin, binomial(66, p) gives correct-
    decision probabilities 0.963661, 0.951000, 0.952432 (to 6 decimals) for p = 5/16, 17/32, 3/4.
"""
import sys, os, json, itertools
import sympy as sp
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
u = sp.Symbol('u')
def step_matrix(Rfirst):
    # returns function mapping rail index (0=R,1=L) input amplitudes to outputs, H with chosen ordering
    return sp.Matrix([[1, 1], [1, -1]]) if Rfirst else sp.Matrix([[-1, 1], [1, 1]])  # L-first H permuted to R,L order
def evolve(bits_ticks, T, Rfirst, uval, inp):
    H = step_matrix(Rfirst)
    st = {0: sp.Matrix(inp)}
    for t in range(1, T + 1):
        new = {}
        for x, v in st.items():
            w = H * v
            xr = (x + 1) % 4; xl = (x - 1) % 4
            fr = uval if x == 3 else 1          # R crossing 3 -> 0
            fl = 1 / uval if x == 0 else 1      # L crossing 0 -> 3
            new.setdefault(xr, sp.zeros(2, 1)); new.setdefault(xl, sp.zeros(2, 1))
            new[xr][0] += fr * w[0]; new[xl][1] += fl * w[1]
        for site, tick in bits_ticks:
            if tick == t and site in new: new[site] = -new[site]
        st = new
    return {x: sp.simplify(v / sp.sqrt(2)**T) for x, v in st.items()}
def prog(bits, order, offset=0):
    b = bits if order == 'b1b2b3' else bits[::-1]
    return [(s, t + offset) for s, t, bit in zip((3, 0, 1), (1, 2, 3), b) if bit == '1']
def block(bt, T, Rfirst, uval):
    cols = []; others = {}
    for e in ((1, 0), (0, 1)):
        st = evolve(bt, T, Rfirst, uval, e); cols.append(st.get(0, sp.zeros(2, 1)))
        for x, v in st.items():
            if x != 0: others[x] = others.get(x, 0) + sum(sp.Abs(c)**2 for c in v)
    return sp.Matrix.hstack(*cols), others
I2 = sp.eye(2); X = sp.Matrix([[0, 1], [1, 0]]); Z = sp.Matrix([[1, 0], [0, -1]])
target = {'111': I2, '011': X, '110': Z, '010': Z * X}
conv = [(Rf, o) for Rf in (True, False) for o in ('b1b2b3', 'b3b2b1')]
l1 = {}
for Rf, o in conv:
    ok = True
    for bits, M in target.items():
        B, others = block(prog(bits, o), 4, Rf, 1)
        ok &= (sp.simplify(B - M) == sp.zeros(2, 2)) and all(sp.simplify(v) == 0 for v in others.values())
    l1["Rfirst=%s %s" % (Rf, o)] = bool(ok)
R["L1"] = {"pass": any(l1.values()), "value": l1}
good = [c for c in conv if l1["Rfirst=%s %s" % c]]
l2 = {}
for Rf, o in good:
    ok = True
    for bits in target:
        b = list(bits if o == 'b1b2b3' else bits[::-1]); b[1] = '0'; bb = ''.join(b) if o == 'b1b2b3' else ''.join(b)[::-1]
        for e in ((1, 0), (0, 1)):
            st = evolve(prog(bb, o), 4, Rf, 1, e)
            ok &= all(sp.simplify(v) == sp.zeros(2, 1) for x, v in st.items() if x != 2)
    l2["Rfirst=%s %s" % (Rf, o)] = bool(ok)
R["L2"] = {"pass": bool(good) and all(l2.values()), "value": l2}
l3 = {}
K = sp.Rational(1, 4) * sp.Matrix([[3 + u, u - 1], [1 - 1 / u, 3 + 1 / u]])
phi = sp.Symbol('phi', real=True)
for Rf, o in good:
    B, _ = block(prog('111', o), 4, Rf, u)
    eqK = sp.simplify(B - K) == sp.zeros(2, 2)
    Ku = K.subs(u, sp.exp(sp.I * phi)); Kd = Ku.H
    p = (3 + sp.cos(phi)) / 4
    e1 = (Kd * Ku - p * I2).applyfunc(lambda z: sp.simplify(sp.expand_complex(z).rewrite(sp.cos))); e2 = ((Ku + Kd) / 2 - p * I2).applyfunc(lambda z: sp.simplify(sp.expand_complex(z).rewrite(sp.cos)))
    l3["Rfirst=%s %s" % (Rf, o)] = bool(eqK and e1 == sp.zeros(2, 2) and e2 == sp.zeros(2, 2))
R["L3"] = {"pass": bool(good) and all(l3.values()), "value": l3}
def origin_rate(bt, T, Rf, uval):
    tot = 0
    for e in ((1, 0), (0, 1)):
        v = evolve(bt, T, Rf, uval, e).get(0, sp.zeros(2, 1))
        tot += sum(sp.Abs(c)**2 for c in v)
    return sp.nsimplify(sp.simplify(tot / 2))
phis = [0, sp.pi / 2, sp.pi, sp.pi / 3, 2 * sp.pi / 3, sp.pi / 4, sp.pi / 6]
l4 = {}
for Rf, o in good:
    ok = True
    for ph in phis:
        uv = sp.exp(sp.I * ph); C = [sp.cos(j * ph) for j in (1, 2, 3)]
        pI = origin_rate(prog('111', o) + prog('111', o, 4), 8, Rf, uv)
        pZX = origin_rate(prog('010', o) + prog('010', o, 4), 8, Rf, uv)
        ok &= sp.simplify(pI - (50 + 17 * C[0] - 2 * C[1] - C[2]) / 64) == 0
        ok &= sp.simplify(pZX - (34 + 17 * C[0] + 14 * C[1] - C[2]) / 64) == 0
    l4["Rfirst=%s %s" % (Rf, o)] = bool(ok)
R["L4"] = {"pass": bool(good) and all(l4.values()), "value": l4}
l5 = {}
if good:
    Rf, o = good[0]
    def rates(uv): return (origin_rate(prog('111', o), 4, Rf, uv), origin_rate(prog('111', o) + prog('111', o, 4), 8, Rf, uv), origin_rate(prog('010', o) + prog('010', o, 4), 8, Rf, uv))
    pm = [sp.nsimplify(sp.simplify((a + b) / 2)) for a, b in zip(rates(1), rates(-1))]
    fi = list(rates(sp.I))
    un = [sp.nsimplify(sp.simplify(sum(r) / 8)) for r in zip(*[rates(sp.exp(2 * sp.pi * sp.I * k / 8)) for k in range(8)])]
    want = {"+-1": [sp.Rational(3, 4)] * 3, "i": [sp.Rational(3, 4), sp.Rational(13, 16), sp.Rational(5, 16)], "uniform": [sp.Rational(3, 4), sp.Rational(25, 32), sp.Rational(17, 32)]}
    got = {"+-1": pm, "i": fi, "uniform": un}
    l5 = {k: {"got": [str(x) for x in got[k]], "ok": all(sp.simplify(a - b) == 0 for a, b in zip(got[k], want[k]))} for k in want}
R["L5"] = {"pass": bool(l5) and all(v["ok"] for v in l5.values()), "value": l5}
if good:
    p1 = origin_rate(prog('111', good[0][1]), 4, good[0][0], 1); pm1 = origin_rate(prog('111', good[0][1]), 4, good[0][0], -1)
    pers = (p1**2 + pm1**2) / 2; reset = ((p1 + pm1) / 2)**2
    R["L6"] = {"pass": bool(pers == sp.Rational(5, 8) and reset == sp.Rational(9, 16)), "value": {"persistent": str(pers), "reset": str(reset), "p(+1)": str(p1), "p(-1)": str(pm1)}}
from fractions import Fraction as F
from math import comb
def cdf(n, p, lo, hi): return sum(comb(n, k) * p**k * (1 - p)**(n - k) for k in range(lo, hi + 1))
vals = [cdf(66, F(5, 16), 0, 27), cdf(66, F(17, 32), 28, 43), cdf(66, F(3, 4), 44, 66)]
dec = [round(float(v), 6) for v in vals]
R["L7"] = {"pass": dec == [0.963661, 0.951000, 0.952432], "value": dec}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
