r"""check_gemini_audit_followup.py OUT -- Director Z6, 11 December 2026.
Follow-up to check_gemini_audit.py run 1, where C1 to C5 FAILED. Cause: that program took the cell effect "E_{1,1}"
to be E_{+1} x E_{+1} in the first-split basis of ONE walker. The note (Four_walk_position_witness.md, with
Two_coin_position_read_at_one_contact.md) uses the sixteen NEAR-SPACING joint effects E_uv of two walkers launched
two wells apart, on the two INPUT coins, which include the first tick and the contact. The failed predicates were a
convention supplied by this checker, not a defect of the note or of the audit; they are kept in run 1.

Here E_uv is computed by simulating the two walkers (same conventions as the first program: tick = H on the coin,
then R moves +1 and L moves -1, then the sign -1 on coincident positions; inputs ordered RR, RL, LR, LL;
u, v are the walkers' own terminal displacements; terminal directions summed).
The identification |0> = R, |1> = L, |+> = (R+L)/sqrt2 is NOT stated in the audit; C4' and C5' are therefore
reported for |00> and |11>, and for |++> and |-->, and the predicate is stated for the first of each with the
second reported beside it.

Predicates, fixed before the first run:
 C0' the sixteen E_uv are positive semidefinite, sum to the identity, and the agreement event built from them is
     I/2 - (Y x Y)/8 (control: B4 of the first program).
 C1' det(64 E_{1,1} + s Y x Y) = (s+4)^2 (s^2 - 24 s + 16).
 C2' 64 E_{1,1} + s Y x Y is positive semidefinite at s = -4, 0, 12 - 8 sqrt2 and not at -4 - 1/1000 and
     12 - 8 sqrt2 + 1/1000 (numerical eigenvalues at 40 digits for the sign, with the determinant factorization of
     C1' as the exact statement of where the sign changes).
 C3' det(64 E_{1,1} + s Z x Z) = (s^2 - 16)^2.
 C4' tr[(64 E_uv)^{-1} |00><00|] = 9/16 at each of the four interior cells u, v in {+1, -1}.
 C5' tr[(64 E_uv)^{-1} |++><++|] takes the values 1/4, 1/2, 1/2, 1 on those cells (multiset).
 C6' the same determinants at the other three interior cells: reported; predicate: each det(64 E_uv + s uv Y x Y)
     equals (s+4)^2 (s^2 - 24 s + 16) (the note's shift carries the factor uv).
"""
import sys, os, json
import sympy as sp
from sympy import Rational as Q, sqrt, I as i
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
X = sp.Matrix([[0, 1], [1, 0]]); Y = sp.Matrix([[0, -i], [i, 0]]); Z = sp.Matrix([[1, 0], [0, -1]])
H = (X + Z) / sqrt(2); kron = sp.kronecker_product; I4 = sp.eye(4)
zero = lambda M: sp.simplify(M) == sp.zeros(*M.shape)
s = {-3: 1, 1: 1, -1: -1, 3: -1}
def effects(d, ticks=3):
    outs = []
    for c1 in (0, 1):
        for c2 in (0, 1):
            st = {(0, c1, d, c2): sp.Integer(1)}
            for _ in range(ticks):
                new = {}
                for (p1, a1, p2, a2), amp in st.items():
                    for b1 in (0, 1):
                        for b2 in (0, 1):
                            w = amp * H[b1, a1] * H[b2, a2]
                            if w == 0: continue
                            q1 = p1 + (1 if b1 == 0 else -1); q2 = p2 + (1 if b2 == 0 else -1)
                            if q1 == q2: w = -w
                            new[(q1, b1, q2, b2)] = new.get((q1, b1, q2, b2), 0) + w
                st = new
            outs.append(st)
    Eff = {}
    for k in set().union(*[set(o) for o in outs]):
        v = sp.Matrix([o.get(k, 0) for o in outs]); pos = (k[0], k[2] - d)
        Eff[pos] = Eff.get(pos, sp.zeros(4, 4)) + v * v.T
    return {k: sp.simplify(v) for k, v in Eff.items()}
E = effects(2)
R = {}
def rec(n, ok, val=None): R[n] = {"pass": bool(ok), "value": val}
agree = sum((M for (u, v), M in E.items() if s[u] == s[v]), sp.zeros(4, 4))
psd = all(min(sp.re(sp.N(e, 40)) for e in M.eigenvals(multiple=True)) > -sp.Float(10)**-30 for M in E.values())
rec("C0'", len(E) == 16 and zero(sum(E.values(), sp.zeros(4, 4)) - I4) and psd and zero(agree - (I4 / 2 - kron(Y, Y) / 8)), {"cells": len(E)})
sv = sp.symbols('s', real=True); YY = kron(Y, Y); ZZ = kron(Z, Z)
E11 = 64 * E[(1, 1)]
rec("C1'", sp.expand((E11 + sv * YY).det() - (sv + 4)**2 * (sv**2 - 24 * sv + 16)) == 0, str(sp.factor((E11 + sv * YY).det())))
pts = {"-4": sp.Integer(-4), "0": sp.Integer(0), "12-8sqrt2": 12 - 8 * sqrt(2), "-4-1/1000": -4 - Q(1, 1000), "12-8sqrt2+1/1000": 12 - 8 * sqrt(2) + Q(1, 1000)}
me = {k: min(sp.re(sp.N(e, 40)) for e in (E11 + v * YY).eigenvals(multiple=True)) for k, v in pts.items()}
tol = sp.Float(10)**-25
rec("C2'", abs(me["-4"]) < tol and abs(me["12-8sqrt2"]) < tol and me["0"] > tol and me["-4-1/1000"] < -tol and me["12-8sqrt2+1/1000"] < -tol, {k: str(sp.N(v, 12)) for k, v in me.items()})
rec("C3'", sp.expand((E11 + sv * ZZ).det() - (sv**2 - 16)**2) == 0, str(sp.factor((E11 + sv * ZZ).det())))
ket = lambda a, b: sp.Matrix([a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]])
k0, k1 = (1, 0), (0, 1); kp, km = (1 / sqrt(2), 1 / sqrt(2)), (1 / sqrt(2), -1 / sqrt(2))
vals = {}
for name, v in (("00", ket(k0, k0)), ("11", ket(k1, k1)), ("++", ket(kp, kp)), ("--", ket(km, km))):
    vals[name] = {}
    for u in (1, -1):
        for w in (1, -1):
            vals[name][(u, w)] = sp.nsimplify(sp.simplify((v.T * (64 * E[(u, w)]).inv() * v)[0]))
rec("C4'", all(x == Q(9, 16) for x in vals["00"].values()), {n: {str(k): str(x) for k, x in d.items()} for n, d in vals.items() if n in ("00", "11")})
rec("C5'", sorted(vals["++"].values()) == [Q(1, 4), Q(1, 2), Q(1, 2), 1], {n: {str(k): str(x) for k, x in d.items()} for n, d in vals.items() if n in ("++", "--")})
dets = {str((u, w)): str(sp.factor((64 * E[(u, w)] + sv * u * w * YY).det())) for u in (1, -1) for w in (1, -1)}
rec("C6'", all(sp.expand((64 * E[(u, w)] + sv * u * w * YY).det() - (sv + 4)**2 * (sv**2 - 24 * sv + 16)) == 0 for u in (1, -1) for w in (1, -1)), dets)
R['summary'] = {"predicates": len(R), "passed": sum(1 for v in R.values() if v["pass"]), "failed": [k for k, v in R.items() if not v["pass"]]}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R['summary']))
for k, v in R.items():
    if k != 'summary': print(k, v["pass"], str(v["value"])[:400])
