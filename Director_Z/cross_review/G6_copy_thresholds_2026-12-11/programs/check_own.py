"""Own check of statements in Director G6's copy_thresholds.md (commit 64f84f0,
Director_G/candidates/signed_record_classes/phase_reference/). Written from the note's text; G6's checker not read.
Exact (sympy rationals).

Predicates, fixed before the first run:
 T1  three pairs: for each of the 10 sector counts (a, b, c), a + b + c = 3, the note's combination
     -1/4 + 17/8 M10 - 3/2 M20 + 1/2 M30 + 1/4 M02 - 1/8 M12, with M_ij replaced by the coefficient of x^i y^j in
     (1+x+y)^a (1-y)^b (1-x+y)^c divided by C(3,i) C(3-i,j), is at most a/3.
 T2  on the thermal product, M_ij = t^(i+2j): the combination at t = 49/100 equals 0.5008055618875 exactly.
 T3  that polynomial minus 1/2 has exactly one root in (0, 1), is positive at 1, and the root agrees with the
     note's three-pair cutoff 0.4892657851 to the printed digits (half-unit window) OR differs; whichever is
     reported (the note does not say this particular combination is the one that is tight at the cutoff).
 T4  two pairs: the score of the earlier note, as a fidelity bound, has root 0.4926629843 of
     t^4 - 4 t^2 + 12 t - 5 (half-unit window on the printed digits); one pair: 2t > 1.
 T5  the sector eigenvalues used: D/2 = 1, 0, -1 and C = 1, -1, 1 on the sectors +, 0, - (4x4 matrices).
 T6  cyclic misrouting: for n = 2 thermal pairs with the right-hand qubits exchanged, each declared pair has
     marginal I/4 (symbolic t).
"""
import sys, json, itertools
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
Q = sp.Rational; x, y, t = sp.symbols('x y t')
coef = {(1, 0): Q(17, 8), (2, 0): -Q(3, 2), (3, 0): Q(1, 2), (0, 2): Q(1, 4), (1, 2): -Q(1, 8)}
vals = {}
for a in range(4):
    for b in range(4 - a):
        c = 3 - a - b
        P = sp.Poly(sp.expand((1 + x + y)**a*(1 - y)**b*(1 - x + y)**c), x, y)
        v = -Q(1, 4) + sum(cf*P.coeff_monomial(x**i*y**j)/(sp.binomial(3, i)*sp.binomial(3 - i, j)) for (i, j), cf in coef.items())
        vals[(a, b, c)] = (v, Q(a, 3))
R['T1'] = bool(all(v <= f for v, f in vals.values())); R['T1_table'] = {str(k): [str(v), str(f)] for k, (v, f) in vals.items()}
pol = -Q(1, 4) + sum(cf*t**(i + 2*j) for (i, j), cf in coef.items())
R['T2_value'] = str(pol.subs(t, Q(49, 100))); R['T2'] = bool(pol.subs(t, Q(49, 100)) == Q(5008055618875, 10**13))
roots = sp.Poly(pol - Q(1, 2), t).intervals(eps=Q(1, 10**14))
inroots = [r for r, m in roots if r[0] > 0 and r[1] < 1]
R['T3_roots_in_unit_interval'] = [str(sp.N((r[0] + r[1])/2, 13)) for r in inroots]
tight = len(inroots) == 1 and abs((inroots[0][0] + inroots[0][1])/2 - Q(4892657851, 10**10)) <= Q(5, 10**11)
R['T3'] = bool(len(inroots) == 1 and (pol - Q(1, 2)).subs(t, 1) > 0); R['T3_root_matches_printed_cutoff'] = bool(tight)
r2 = sp.Poly(t**4 - 4*t**2 + 12*t - 5, t).intervals(eps=Q(1, 10**14)); in2 = [r for r, m in r2 if r[0] > 0 and r[1] < 1]
R['T4'] = bool(len(in2) == 1 and abs((in2[0][0] + in2[0][1])/2 - Q(4926629843, 10**10)) <= Q(5, 10**11))
X = sp.Matrix([[0, 1], [1, 0]]); Z = sp.Matrix([[1, 0], [0, -1]]); Y = sp.Matrix([[0, -sp.I], [sp.I, 0]]); kr = sp.kronecker_product
A = kr(X, Z); B = kr(Z, X); C = kr(Y, Y); Dm = A + B; I4 = sp.eye(4)
Pp = (Dm*Dm + 2*Dm)/8; Pm = (Dm*Dm - 2*Dm)/8; P0 = I4 - Pp - Pm
R['T5'] = bool(Dm*Pp == 2*Pp and Dm*P0 == sp.zeros(4, 4) and Dm*Pm == -2*Pm and C*Pp == Pp and C*P0 == -P0 and C*Pm == Pm)
rho = (I4 + t*Dm + t**2*C)/4; big = kr(rho, rho)            # qubit order L1 R1 L2 R2
perm = sp.zeros(16, 16)
for bits in itertools.product((0, 1), repeat=4):
    l1, r1, l2, r2_ = bits; src = ((l1*2 + r1)*2 + l2)*2 + r2_; dst = ((l1*2 + r2_)*2 + l2)*2 + r1
    perm[dst, src] = 1
sw = perm*big*perm.T
m1 = sp.Matrix(4, 4, lambda i, j: sum(sw[4*i + k, 4*j + k] for k in range(4))).applyfunc(sp.expand)
m2 = sp.Matrix(4, 4, lambda i, j: sum(sw[4*k + i, 4*k + j] for k in range(4))).applyfunc(sp.expand)
R['T6'] = bool(m1 == I4/4 and m2 == I4/4)
json.dump(R, fh, indent=1); fh.close(); print({k: v for k, v in R.items() if k != 'T1_table'})
