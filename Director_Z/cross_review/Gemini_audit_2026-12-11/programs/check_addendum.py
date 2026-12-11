r"""check_addendum.py OUT -- Director Z6, 11 December 2026.
Own check of the numbers in Director G6's four-page addendum "What the four-coin readout can establish"
(PDF supplied by the principal in the session, read in full here) and of the second Gemini text that says every
number in it holds. Exact rationals (fractions, sympy) except where marked numerical (mpmath, 40 digits).

Predicates, fixed before the first run:
 P1  the right side 4P1(I-C2) + 4(I-C1)P2 + 16 P1P2 has eigenvalues 0, 8, 16 with multiplicities 11, 4, 1.
 P2  4t^3 - 8t + 12 >= 4 on [0,1] (exact minimum computed); root of W in (0.49266298425, 0.49266298435).
 P3  numerical: upper temperatures round to 1.853325 and 2.269185; retained fraction rounds to 81.67 per cent,
     missed to 18.33; rise from t = 1/2 rounds to 1.804 per cent.
 P4  1/256 - 1/1000 = 0.00290625; 6 e < 1/256 iff e < 1/1536.
 P5  herald model Pr(H|u,c) = q(1 + eps u c), u fair: Pr(H|c) = q and E[uc | H, c] = eps for c = +1, -1; the
     hidden-mode acceptance differs from q by q*eps = 1/65536 at q = eps = 1/256.
 P6  (1 + a u + b j + a b k)/4 >= 0 for all a, b = +-1 iff -1 + |u+j| <= k <= 1 - |u-j|: tested on the grid
     u, j, k in {-1, -19/20, ..., 1}^3 (68,921 points, exact rationals); and the two printed examples.
 P7  one-coin far effects by simulating a three-tick walk on the input coin equal (I-X)/8, (3I-X-2Z)/8,
     (3I+X+2Z)/8, (I+X)/8 at offsets -3, -1, 1, 3; with x(u) = 4(1_{u=3} - 1_{u=-3}), z(u) = 2 s(u):
     sum x^2 E = 4I, sum z^2 E = 4I, sum x z E = -2I; hence E[q^2] = 40 for q = x_A z_B + z_A x_B on every state.
 P8  q - 1 takes values in {-17, -9, -1, 7, 15}; (q1-1)(q2-1) ranges over [-255, 289];
     1521 * 1536^2 = 3,588,489,216 and times 256 = 918,653,239,296; Var = 39^2 given mean 1 and independence.
 P9  numerical: ceil(w^2 ln(680)/(2h^2)) = 218,845,120 for w = 2, h = 1/4096 and 13,044,185,596,341 for
     w = 2A, h = A*1e-6; 256 (n_near + 2 n_far) = 6,678,679,049,677,312.
 P10 E2 = 2h(1 + 2)/(1 - 2h/c) with 2h = 1.6e-5, c = 1/4 rounds to 0.0000480031; E4 with 2h = 1.28e-4,
     c = 1/16, factor 5, rounds to 0.0006413134; 1/256 - (2/4096 + 12 E2 + 4 E4) rounds to 0.00027668.
"""
import sys, os, json, math
from fractions import Fraction as Fr
import sympy as sp
from sympy import sqrt, I as i, Rational as Q
import mpmath
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
mpmath.mp.dps = 40
R = {}
def rec(n, ok, val=None): R[n] = {"pass": bool(ok), "value": val}
X = sp.Matrix([[0, 1], [1, 0]]); Y = sp.Matrix([[0, -i], [i, 0]]); Z = sp.Matrix([[1, 0], [0, -1]]); I2 = sp.eye(2)
kron = sp.kronecker_product; I4 = sp.eye(4); I16 = sp.eye(16)
XZ, ZX, YY = kron(X, Z), kron(Z, X), kron(Y, Y)
P = (I4 - XZ) * (I4 - ZX) / 4; C = YY
P1, P2, C1, C2 = kron(P, I4), kron(I4, P), kron(C, I4), kron(I4, C)
rhs = 4 * P1 * (I16 - C2) + 4 * (I16 - C1) * P2 + 16 * P1 * P2
ev = rhs.eigenvals(); ev = {int(sp.nsimplify(k)): v for k, v in ev.items()}
rec('P1', ev == {0: 11, 8: 4, 16: 1}, ev)
t = sp.symbols('t'); dW = 4 * t**3 - 8 * t + 12
tc = sqrt(Q(2, 3)); mn = sp.simplify(dW.subs(t, tc))
W = lambda x: x**4 - 4 * x**2 + 12 * x - 5
lo, hi = Fr(49266298425, 10**11), Fr(49266298435, 10**11)
rec('P2', mn > 4 and dW.subs(t, 0) >= 4 and dW.subs(t, 1) >= 4 and W(lo) < 0 < W(hi), {"min of W' on [0,1]": str(mn), "float": float(mn)})
ts = mpmath.findroot(lambda x: x**4 - 4 * x**2 + 12 * x - 5, 0.49); te = mpmath.sqrt(2) - 1
Tw, Te, Th = 1 / mpmath.atanh(ts), 1 / mpmath.atanh(te), 1 / mpmath.atanh(mpmath.mpf(1) / 2)
v3 = {"Tw": mpmath.nstr(Tw, 10), "Te": mpmath.nstr(Te, 10), "retained": mpmath.nstr(Tw / Te, 8), "rise": mpmath.nstr(Tw / Th - 1, 8)}
rec('P3', round(float(Tw), 6) == 1.853325 and round(float(Te), 6) == 2.269185 and round(float(100 * Tw / Te), 2) == 81.67 and round(float(100 * (1 - Tw / Te)), 2) == 18.33 and round(float(100 * (Tw / Th - 1)), 3) == 1.804, v3)
rec('P4', Fr(1, 256) - Fr(1, 1000) == Fr(290625, 10**8) and 6 * Fr(1, 1536) == Fr(1, 256))
q = eps = Fr(1, 256); ok5 = True
for c in (1, -1):
    pH = sum(Fr(1, 2) * q * (1 + eps * u * c) for u in (1, -1))
    m = sum(Fr(1, 2) * q * (1 + eps * u * c) * u * c for u in (1, -1)) / pH
    ok5 &= (pH == q and m == eps)
rec('P5', ok5 and q * eps == Fr(1, 65536))
grid = [Fr(k, 20) for k in range(-20, 21)]; bad = 0
for u in grid:
    for j in grid:
        for k in grid:
            a = all(1 + s1 * u + s2 * j + s1 * s2 * k >= 0 for s1 in (1, -1) for s2 in (1, -1))
            b = (-1 + abs(u + j) <= k <= 1 - abs(u - j))
            bad += (a != b)
u = j = Fr(45, 100); ex1 = (-1 + abs(u + j) == Fr(-1, 10)) and (1 - abs(u - j) == 1) and Fr(1, 4) > Fr(1, 10)
ex2 = (-1 <= Fr(-1, 2) <= 1) and Fr(1, 2) * Fr(1, 2) == Fr(1, 4) and Fr(-1, 2) * Fr(-1, 2) == Fr(1, 4)
rec('P6', bad == 0 and ex1 and ex2, {"grid points": len(grid)**3, "mismatches": bad})
H = (X + Z) / sqrt(2)
def one_walk(c0):
    st = {(0, c0): sp.Integer(1)}
    for _ in range(3):
        new = {}
        for (p, c), a in st.items():
            for c2 in (0, 1):
                w = a * H[c2, c]
                if w != 0: new[(p + (1 if c2 == 0 else -1), c2)] = new.get((p + (1 if c2 == 0 else -1), c2), 0) + w
        st = new
    return st
o = [one_walk(0), one_walk(1)]; E = {}
for k in set(o[0]) | set(o[1]):
    v = sp.Matrix([o[0].get(k, 0), o[1].get(k, 0)]); E[k[0]] = E.get(k[0], sp.zeros(2, 2)) + v * v.T
want = {-3: (I2 - X) / 8, -1: (3 * I2 - X - 2 * Z) / 8, 1: (3 * I2 + X + 2 * Z) / 8, 3: (I2 + X) / 8}
zero = lambda M: sp.simplify(M) == sp.zeros(*M.shape)
s = {-3: 1, 1: 1, -1: -1, 3: -1}; xs = lambda uu: 4 * ((uu == 3) - (uu == -3)); zs = lambda uu: 2 * s[uu]
m_x2 = sum((xs(k)**2 * E[k] for k in E), sp.zeros(2, 2)); m_z2 = sum((zs(k)**2 * E[k] for k in E), sp.zeros(2, 2)); m_xz = sum((xs(k) * zs(k) * E[k] for k in E), sp.zeros(2, 2))
rec('P7', all(zero(E[k] - want[k]) for k in want) and zero(m_x2 - 4 * I2) and zero(m_z2 - 4 * I2) and zero(m_xz + 2 * I2) and 4 * 4 + 4 * 4 + 2 * (-2) * (-2) == 40,
    {"effects equal the printed ones": all(zero(E[k] - want[k]) for k in want), "x2": str(m_x2.tolist()), "z2": str(m_z2.tolist()), "xz": str(m_xz.tolist())})
qm1 = sorted({xs(a) * zs(b) + zs(a) * xs(b) - 1 for a in s for b in s}); prods = [a * b for a in qm1 for b in qm1]
rec('P8', qm1 == [-17, -9, -1, 7, 15] and min(prods) == -255 and max(prods) == 289 and 1521 * 1536**2 == 3588489216 and 3588489216 * 256 == 918653239296 and (40 - 1)**2 == 1521, qm1)
ln = mpmath.log(mpmath.mpf(34) / mpmath.mpf('0.05'))
n_near = int(mpmath.ceil(4 * ln / (2 * (mpmath.mpf(1) / 4096)**2))); n_far = int(mpmath.ceil(4 * ln / (2 * mpmath.mpf('1e-6')**2)))
rec('P9', n_near == 218845120 and n_far == 13044185596341 and 256 * (n_near + 2 * n_far) == 6678679049677312, {"n_near": n_near, "n_far": n_far, "total": 256 * (n_near + 2 * n_far)})
E2 = Fr(16, 10**6) * 3 / (1 - Fr(16, 10**6) / Fr(1, 4)); E4 = Fr(128, 10**6) * 5 / (1 - Fr(128, 10**6) / Fr(1, 16))
margin = Fr(1, 256) - (Fr(2, 4096) + 12 * E2 + 4 * E4)
rec('P10', round(float(E2), 10) == 0.0000480031 and round(float(E4), 10) == 0.0006413134 and round(float(margin), 8) == 0.00027668, {"E2": float(E2), "E4": float(E4), "margin": float(margin)})
R['summary'] = {"predicates": 10, "passed": sum(1 for k, v in R.items() if v["pass"]), "failed": [k for k, v in R.items() if not v["pass"]]}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R['summary']))
for k, v in R.items():
    if k != 'summary' and not v["pass"]: print("FAIL", k, v["value"])
