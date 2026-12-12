r"""check_gemini_audit.py OUT -- Director Z6, 11 December 2026.
Own check of statements made in an outside audit (Gemini, relayed by the principal, 11 December 2026) of a 164-page
dossier that this side has NOT seen. Each predicate tests a sentence of the audit that is self-contained or that can
be set against Director G6's notes at commit 611130f (Two_coin_position_read_at_one_contact.md,
Four_walk_position_witness.md, Finite_bias_response_and_two_site_composition.md). Written from those texts and the
audit's words; no checker of Director G6 or of a sub-agent is imported. Exact arithmetic (sympy) unless a predicate
says "numerical".

Conventions taken from the notes (stated, not chosen here): coin basis R, L; a tick applies H = (X+Z)/sqrt2 to the
coin and then moves R by +1 and L by -1; two walkers at the same well get the joint sign -1 after each tick; the
"first-split basis" is the pair of modes just after the first tick (R at +1, L at -1 relative to the launch well);
sign s(-3) = s(+1) = +1, s(-1) = s(+3) = -1; inputs ordered RR, RL, LR, LL.

Predicates, fixed before the first run:
 A1  d^2/dh^2 log(A e^h + B e^-h) = 4AB/Z^2 (audit, Chapter 1).
 A2  the matrix (1/2)[[1+1/t, 1-1/t],[1-1/t, 1+1/t]] inverts (1/2)[[1+t, 1-t],[1-t, 1+t]], and its largest absolute
     column sum is 1/t for 0 < t <= 1 (symbolic with 0 < t <= 1 substituted as t = 1/(1+u), u >= 0).
 A3  (1/2) log((1+x)/(1-x)) and atanh x have the same derivative and the same value at 0.
 A4  with P = (I - XZ)(I - ZX)/4, D = XZ + ZX, C = YY on each copy, the 16 x 16 identity
     4(P1 + P2) - [C1 C2 - (D1 - I)(D2 - I)] = 4 P1 (I - C2) + 4 (I - C1) P2 + 16 P1 P2 holds.
 A5  rho_B = (I + t XZ + t ZX + t^2 YY)/4 has least partial-transpose eigenvalue -1/16 at t = 1/2.
 B1  one walker, two ticks from the first-split basis: 4E_{+3} = diag(1,0), 4E_{+1} = [[2,1],[1,1]],
     4E_{-1} = [[1,-1],[-1,2]], 4E_{-3} = diag(0,1) (terminal direction summed), by simulation of the walk.
 B2  sum_u s(u) E_u = X/2 with the audit's signs "s(+-3) = -+1, s(+-1) = +-1".
 B3  D (X x X) D = -Y x Y for D = diag(1,-1,1,1); (H x H)(Y x Y)(H x H) = Y x Y; (-Z x Z)(X x X)(-Z x Z) = X x X.
 B4  two walkers launched d = 2 apart, three ticks with the contact sign, by simulation on the 4 input coin states:
     the operator of the event "the two position signs agree" is I/2 - (Y x Y)/8 on the inputs.
 B5  the same at d = 0 gives I/2 + (Z x Z)/8, and at d = 4 gives I/2 + (Z x Z)/8 (the note's p_far).
 B6  at d = 1 and d = 3 the walkers never share a well at a tick 1..3 (so the contact never acts).
 B7  the audit's sentence "1- or 2-tick walks are blind": for one-tick and two-tick walks at d = 0, 1, 2, 3, 4 the
     agreement-event operator (with the sign s extended to the reachable offsets by s(u) = +1 for u in {-3, +1, -2, 2... }
     is NOT defined by the notes for other offsets, so this is tested in the only convention-free form: every
     terminal joint position effect of the 1-tick and 2-tick walks is the same with and without the contact.
 C1  det(64 E_{+1} x E_{+1} + s Y x Y) = (s+4)^2 (s^2 - 24 s + 16).
 C2  that matrix is positive semidefinite exactly for s in [-4, 12 - 8 sqrt2]: PSD at both ends, at 0, and not PSD at
     -4 - 1/1000 and 12 - 8 sqrt2 + 1/1000 (signs of exact eigenvalues).
 C3  det(64 E_{+1} x E_{+1} + s Z x Z) = (s^2 - 16)^2.
 C4  tr[(64 E_u x E_v)^{-1} |00><00|] = 9/16 at the four interior cells u, v in {+1, -1}.
 C5  tr[(64 E_u x E_v)^{-1} |++><++|] takes the values 1/4, 1/2, 1/2, 1 on those four cells (as a multiset).
 C6  arithmetic only: -16^2 + 3(-32) - 5 = -357 and 16^2 - 5 = 251.
 C7  far trial score range from the note's definition: with x(u) = 4(1_{u=3} - 1_{u=-3}), z(u) = 2 s(u),
     q_i = x(a_i) z(b_i) + z(a_i) x(b_i) over all offsets: the set of values of q_i is {-16, -8, 0, 8, 16} and the
     extreme values of q_1 q_2 + 3 ... are NOT recomputed (the note's score formula is not restated in the audit);
     only the set of q values is tested.
 C8  arithmetic only: with r = 768e-5 and g = 99/40, 1/16 - (2 g r + r^2) = 0.0244250176 and that over g^2 exceeds
     0.0039 and is below 0.0040.
 D1  R_b = X Z^b H / sqrt2: the four products R_{b2} R_{b1} are, up to sign, I/2, X/2, Z/2, XZ/2 (each once).
 D2  L = (Y x Z - X x Y)/2 annihilates the joint eigenvectors of (XZ, ZX) with eigenvalues (+,-) and (-,-), and
     maps the (+,+) eigenvector to a multiple of the (-,+) one and back; Omega = F x F + L x L / 8 is positive
     semidefinite with trace one (exact eigenvalues).
 E1  numerical (mpmath, 30 digits): J_3(2)^2 rounds to 0.016626.
"""
import sys, os, json, itertools
import sympy as sp
from sympy import Rational as Q, sqrt, I as i
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
def rec(name, ok, val=None): R[name] = {"pass": bool(ok), "value": val}
X = sp.Matrix([[0, 1], [1, 0]]); Y = sp.Matrix([[0, -i], [i, 0]]); Z = sp.Matrix([[1, 0], [0, -1]]); I2 = sp.eye(2)
H = (X + Z) / sqrt(2)
kron = lambda *ms: sp.kronecker_product(*ms)
zero = lambda M: sp.simplify(M) == sp.zeros(*M.shape)

# A1-A3
h, A, B, t, u, x = sp.symbols('h A B t u x', positive=True)
Zp = A * sp.exp(h) + B * sp.exp(-h)
rec('A1', sp.simplify(sp.diff(sp.log(Zp), h, 2) - 4 * A * B / Zp**2) == 0)
M = sp.Matrix([[1 + t, 1 - t], [1 - t, 1 + t]]) / 2; Mi = sp.Matrix([[1 + 1/t, 1 - 1/t], [1 - 1/t, 1 + 1/t]]) / 2
tt = 1 / (1 + u)   # 0 < t <= 1
col = sp.simplify(((1 + 1/tt) + ((1/tt) - 1)) / 2 - 1/tt)   # |1+1/t| = 1+1/t, |1-1/t| = 1/t - 1 for 0<t<=1
rec('A2', zero(M * Mi - sp.eye(2)) and col == 0 and sp.simplify((1/tt) - 1) == u, "column sum (|1+1/t|+|1-1/t|)/2 = 1/t; 1/t - 1 = u >= 0")
xx = sp.symbols('xx')
f = sp.log((1 + xx) / (1 - xx)) / 2
rec('A3', sp.simplify(sp.diff(f, xx) - 1 / (1 - xx**2)) == 0 and f.subs(xx, 0) == 0 and sp.simplify(sp.diff(sp.atanh(xx), xx) - 1 / (1 - xx**2)) == 0)
# A4, A5
XZ = kron(X, Z); ZX = kron(Z, X); YY = kron(Y, Y); I4 = sp.eye(4); I16 = sp.eye(16)
P = (I4 - XZ) * (I4 - ZX) / 4; D = XZ + ZX; C = YY
P1, P2 = kron(P, I4), kron(I4, P); C1, C2 = kron(C, I4), kron(I4, C); D1, D2 = kron(D, I4), kron(I4, D)
lhs = 4 * (P1 + P2) - (C1 * C2 - (D1 - I16) * (D2 - I16)); rhs = 4 * P1 * (I16 - C2) + 4 * (I16 - C1) * P2 + 16 * P1 * P2
rec('A4', zero(lhs - rhs))
th = Q(1, 2); rho = (I4 + th * XZ + th * ZX + th**2 * YY) / 4
def ptrans(Mx):
    N = sp.zeros(4, 4)
    for a in range(2):
        for b in range(2):
            for c in range(2):
                for d in range(2): N[2*a + d, 2*c + b] = Mx[2*a + b, 2*c + d]
    return N
ev = sorted(sp.nsimplify(e) for e in ptrans(rho).eigenvals(multiple=True))
rec('A5', sp.simplify(ev[0] + Q(1, 16)) == 0, [str(e) for e in ev])

# one-walker and two-walker simulation. state: dict (position, coin) -> amplitude; coin 0 = R, 1 = L
def tick1(st):
    new = {}
    for (p, c), a in st.items():
        for c2 in (0, 1):
            amp = a * H[c2, c]
            if amp != 0:
                key = (p + (1 if c2 == 0 else -1), c2); new[key] = new.get(key, 0) + amp
    return new
E = {}
for uoff in (-3, -1, 1, 3): E[uoff] = sp.zeros(2, 2)
vecs = {}
for mode, start in ((0, {(1, 0): sp.Integer(1)}), (1, {(-1, 1): sp.Integer(1)})):
    st = tick1(tick1(start)); vecs[mode] = st
for uoff in (-3, -1, 1, 3):
    for c in (0, 1):
        v = sp.Matrix([vecs[0].get((uoff, c), 0), vecs[1].get((uoff, c), 0)])
        E[uoff] += v * v.T      # real amplitudes
want = {3: sp.diag(1, 0), 1: sp.Matrix([[2, 1], [1, 1]]), -1: sp.Matrix([[1, -1], [-1, 2]]), -3: sp.diag(0, 1)}
rec('B1', all(zero(4 * E[k] - want[k]) for k in want), {str(k): str((4 * E[k]).tolist()) for k in E})
s = {-3: 1, 1: 1, -1: -1, 3: -1}
rec('B2', zero(sum((s[k] * E[k] for k in E), sp.zeros(2, 2)) - X / 2) and s[3] == -1 and s[-3] == 1 and s[1] == 1 and s[-1] == -1)
Dm = sp.diag(1, -1, 1, 1)
rec('B3', zero(Dm * kron(X, X) * Dm + kron(Y, Y)) and zero(kron(H, H) * kron(Y, Y) * kron(H, H) - kron(Y, Y)) and zero((-kron(Z, Z)) * kron(X, X) * (-kron(Z, Z)) - kron(X, X)))

def two_walk(d, ticks, contact=True):
    """Return dict: input index (RR,RL,LR,LL) -> dict ((p1,c1,p2,c2) -> amp); also whether any coincidence occurred."""
    outs = []; met = False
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
                            if q1 == q2:
                                met = True
                                if contact: w = -w
                            key = (q1, b1, q2, b2); new[key] = new.get(key, 0) + w
                st = new
            outs.append(st)
    return outs, met
def effects(d, ticks, contact=True):
    outs, met = two_walk(d, ticks, contact)
    keys = set().union(*[set(o) for o in outs]); Eff = {}
    for k in keys:
        v = sp.Matrix([o.get(k, 0) for o in outs]); pos = (k[0], k[2] - d)
        Eff[pos] = Eff.get(pos, sp.zeros(4, 4)) + v * v.T
    return Eff, met
def agree_op(d):
    Eff, met = effects(d, 3)
    op = sp.zeros(4, 4)
    for (u1, u2), Mx in Eff.items():
        if s[u1] == s[u2]: op += Mx
    return op, met
op2, met2 = agree_op(2)
rec('B4', zero(op2 - (I4 / 2 - kron(Y, Y) / 8)) and met2, str(sp.simplify(op2).tolist()))
op0, _ = agree_op(0); op4, met4 = agree_op(4)
rec('B5', zero(op0 - (I4 / 2 + kron(Z, Z) / 8)) and zero(op4 - (I4 / 2 + kron(Z, Z) / 8)), {"d=0": str(sp.simplify(op0).tolist()), "d=4": str(sp.simplify(op4).tolist()), "met at d=4": met4})
rec('B6', (not two_walk(1, 3)[1]) and (not two_walk(3, 3)[1]))
blind = {}
for ticks in (1, 2):
    for d in (0, 1, 2, 3, 4):
        Ea, _ = effects(d, ticks, True); Eb, _ = effects(d, ticks, False)
        blind["ticks %d d %d" % (ticks, d)] = (set(Ea) == set(Eb)) and all(zero(Ea[k] - Eb[k]) for k in Ea)
rec('B7', all(blind.values()), blind)

sv = sp.symbols('s', real=True)
E11 = 64 * kron(E[1], E[1])
rec('C1', sp.expand((E11 + sv * kron(Y, Y)).det() - (sv + 4)**2 * (sv**2 - 24 * sv + 16)) == 0)
def mineig(val):
    Mx = (E11 + val * kron(Y, Y)); return min(sp.nsimplify(e) for e in Mx.eigenvals(multiple=True))
def sgn(e): return sp.sign(sp.simplify(e)) if sp.simplify(e) != 0 else 0
ends = {"-4": sp.Integer(-4), "0": sp.Integer(0), "12-8sqrt2": 12 - 8 * sqrt(2), "-4-1/1000": -4 - Q(1, 1000), "12-8sqrt2+1/1000": 12 - 8 * sqrt(2) + Q(1, 1000)}
me = {k: sp.simplify(mineig(v)) for k, v in ends.items()}
rec('C2', me["-4"] == 0 and me["12-8sqrt2"] == 0 and me["0"] > 0 and me["-4-1/1000"] < 0 and me["12-8sqrt2+1/1000"] < 0, {k: str(v) for k, v in me.items()})
rec('C3', sp.expand((E11 + sv * kron(Z, Z)).det() - (sv**2 - 16)**2) == 0)
e0 = sp.Matrix([1, 0, 0, 0]); pl = sp.Matrix([1, 1, 1, 1]) / 2
valsA = {}; valsB = {}
for u1 in (1, -1):
    for v1 in (1, -1):
        inv = (64 * kron(E[u1], E[v1])).inv()
        valsA[(u1, v1)] = sp.simplify((e0.T * inv * e0)[0]); valsB[(u1, v1)] = sp.simplify((pl.T * inv * pl)[0])
rec('C4', all(v == Q(9, 16) for v in valsA.values()), {str(k): str(v) for k, v in valsA.items()})
rec('C5', sorted(valsB.values()) == [Q(1, 4), Q(1, 2), Q(1, 2), 1], {str(k): str(v) for k, v in valsB.items()})
rec('C6', -16**2 + 3 * (-32) - 5 == -357 and 16**2 - 5 == 251)
xs = lambda uu: 4 * ((uu == 3) - (uu == -3)); zs = lambda uu: 2 * s[uu]
qs = sorted({xs(a) * zs(b) + zs(a) * xs(b) for a in s for b in s})
rec('C7', qs == [-16, -8, 0, 8, 16], qs)
r_ = Q(768, 100000); g = Q(99, 40); num = Q(1, 16) - (2 * g * r_ + r_**2)
rec('C8', num == Q(244250176, 10**10) and Q(39, 10000) < num / g**2 < Q(40, 10000), {"numerator": str(num), "bound": str(num / g**2), "bound float": float(num / g**2)})
Rb = lambda b: X * Z**b * H / sqrt(2)
prods = {}
for b1 in (0, 1):
    for b2 in (0, 1):
        Mx = sp.simplify(Rb(b2) * Rb(b1))
        for name, T in (("I", I2), ("X", X), ("Z", Z), ("XZ", X * Z)):
            for sg in (1, -1):
                if zero(Mx - sg * T / 2): prods[(b1, b2)] = ("+" if sg == 1 else "-") + name + "/2"
rec('D1', len(prods) == 4 and sorted(v[1:] for v in prods.values()) == sorted(["I/2", "X/2", "Z/2", "XZ/2"]), {str(k): v for k, v in prods.items()})
L = (kron(Y, Z) - kron(X, Y)) / 2; F = (I4 + (XZ + ZX) / 2) / 4
def joint(a, b):   # joint eigenvector of XZ (a), ZX (b)
    Pr = (I4 + a * XZ) * (I4 + b * ZX) / 4
    for j in range(4):
        v = Pr[:, j]
        if not zero(v): return v
vpp, vpm, vmp, vmm = joint(1, 1), joint(1, -1), joint(-1, 1), joint(-1, -1)
def parallel(a, b): return sp.simplify(sp.Matrix.hstack(a, b).rank()) == 1 and not zero(a)
Om = kron(F, F) + kron(L, L) / 8
evO = [sp.nsimplify(sp.simplify(e)) for e in Om.eigenvals(multiple=True)]
rec('D2', zero(L * vpm) and zero(L * vmm) and parallel(L * vpp, vmp) and parallel(L * vmp, vpp) and sp.simplify(Om.trace()) == 1 and zero(Om - Om.H) and all(e >= 0 for e in evO),
    {"eigenvalues of Omega": sorted(str(e) for e in evO)})
import mpmath
mpmath.mp.dps = 30
j = mpmath.besselj(3, 2)**2
rec('E1', round(float(j), 6) == 0.016626, mpmath.nstr(j, 12))
R['summary'] = {"predicates": len(R), "passed": sum(1 for v in R.values() if v["pass"]), "failed": [k for k, v in R.items() if not v["pass"]]}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R['summary']))
for k, v in R.items():
    if k != 'summary' and not v["pass"]: print("FAIL", k, v["value"])
