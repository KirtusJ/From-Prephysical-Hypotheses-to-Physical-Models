r"""check_loop_followup.py OUT -- Director Z6, 11 December 2026. Follow-up to check_loop.py run2, whose L4 FAILED
and is kept. Cause, found by printing the differences: at phi = pi/3, 2pi/3, pi/4, pi/6 the difference between the
computed origin rate and the note's formula is zero to 140 digits numerically, but sympy's simplify did not reduce
the expression with Abs of complex exponentials to 0, so the predicate's "== 0" was False. The failure is the
checker's (the same lesson as 11 December: compare exact with exact after reducing the difference).

 L4' (exact) same model and conventions as check_loop.py (H with rail R first, bits listed b1 b2 b3; the only
     convention that passed L1). For the seven phases of L4 and both repeated programs, the difference between the
     origin rate and the note's formula, after expand_complex and simplify, is 0. Also reported: the largest
     absolute value of the difference evaluated to 60 digits.
 L4'' (exact, symbolic) the origin rates as Laurent polynomials in u (computed with u symbolic and |z|^2 = z * z(u -> 1/u),
     valid on |u| = 1 for real coefficients) equal the note's formula written with cos(j phi) = (u^j + u^-j)/2.
"""
import sys, os, json
import sympy as sp
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'check_loop.py')).read().split('I2 = sp.eye(2)')[0]
src = src.replace('out = sys.argv[1]\nassert not os.path.exists(out), "refusing to overwrite " + out\n', '')
ns = {}; exec(src, ns)
evolve, prog, u = ns['evolve'], ns['prog'], ns['u']
R = {}; o = 'b1b2b3'; Rf = True
def rate(bt, T, uv):
    tot = 0
    for e in ((1, 0), (0, 1)):
        v = evolve(bt, T, Rf, uv, e).get(0, sp.zeros(2, 1)); tot += sum(sp.Abs(c)**2 for c in v)
    return tot / 2
ok = True; worst = 0
for ph in [0, sp.pi / 2, sp.pi, sp.pi / 3, 2 * sp.pi / 3, sp.pi / 4, sp.pi / 6]:
    uv = sp.exp(sp.I * ph); C = [sp.cos(j * ph) for j in (1, 2, 3)]
    for p_, f in ((prog('111', o) + prog('111', o, 4), (50 + 17 * C[0] - 2 * C[1] - C[2]) / sp.Integer(64)),
                  (prog('010', o) + prog('010', o, 4), (34 + 17 * C[0] + 14 * C[1] - C[2]) / sp.Integer(64))):
        d = rate(p_, 8, uv) - f
        ok &= sp.simplify(sp.expand_complex(d)) == 0
        worst = max(worst, abs(sp.N(d, 60)))
R["L4'"] = {"pass": bool(ok), "value": {"largest |difference| at 60 digits": str(sp.N(worst, 5))}}
def laurent_rate(bt):
    tot = 0
    for e in ((1, 0), (0, 1)):
        v = evolve(bt, 8, Rf, u, e).get(0, sp.zeros(2, 1))
        tot += sum(sp.expand(c * c.subs(u, 1 / u)) for c in v)
    return sp.expand(tot / 2)
cosj = lambda j: (u**j + u**-j) / 2
fI = sp.expand((50 + 17 * cosj(1) - 2 * cosj(2) - cosj(3)) / 64); fZ = sp.expand((34 + 17 * cosj(1) + 14 * cosj(2) - cosj(3)) / 64)
LI = laurent_rate(prog('111', o) + prog('111', o, 4)); LZ = laurent_rate(prog('010', o) + prog('010', o, 4))
R["L4''"] = {"pass": bool(sp.expand(LI - fI) == 0 and sp.expand(LZ - fZ) == 0), "value": {"p_I(u)": str(LI), "p_ZX(u)": str(LZ)}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
