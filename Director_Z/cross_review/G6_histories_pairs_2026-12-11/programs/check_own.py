"""Own check of Director G6's note "Reading a histories matrix from pairs"
(branch director-g6/finite-response at f377b3f). Written from the note's
text; G6's checker was not read. Exact (sympy rationals and symbols).

Reading used (the note's): the weight of an event S under a Hermitian D is
the sum of D[a,b] over a, b in S; two copies use D (x) D with atoms (i, j).

Predicates, fixed before the first run:
 H1  for a general Hermitian 4x4 D (symbols): weight{(i,j),(j,i)} =
     2 a_i a_j + 2|D_ij|^2 for all i < j.
 H2  for all i<j, k<l: weight{(i,k),(j,l)} = a_i a_k + a_j a_l
     + 2 (x_e x_f - y_e y_f) with D_ij = x_e + i y_e, D_kl = x_f + i y_f.
 H3  the note's 3x3 D+-: Hermitian, positive definite (leading minors),
     total weight 1; all 7 non-empty one-copy events weigh the same in both;
     all crossed events {(i,j),(j,i)} weigh the same; {(0,0),(1,2)} weighs
     5/24 and 17/72.
 H4  D_eta against I/2: over all 2^4 - 1 non-empty two-copy indicator events
     the largest |weight difference| is 2 eta^2 (as a polynomial identity
     for the maximiser; all differences are c*eta^2 with |c| <= 2).
 H5  optical K = [[5/4,-1/4],[-1/4,1/4]] from amplitudes -1/2, i/2, 1/2, i/2
     with the last bit as terminal mode; mu2(J) = 3/4, excess 1/8;
     (r-1)^2/2 at r = 1.172 rounds to 0.014792.
 H6  K+- (off-diagonal -1/4 +- i/2): PSD, total 1, average K; joint weight
     of J is 5/4 (same sign), 3/4 (independent), 1/4 (opposite).
 H7  binomial design: P(Bin(17,1/5) <= 6), P(7 <= Bin(17,3/5) <= 16) round
     to 0.96234 and 0.96502; 17/(5/24) = 81.6; 1 - 2/2^6 = 31/32.
"""
import sys, json, itertools
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
def herm(n):
    M = sp.zeros(n, n); xs = {}
    for i in range(n):
        M[i, i] = sp.Symbol(f'a{i}', real=True)
        for j in range(i+1, n):
            x, y = sp.symbols(f'x{i}{j} y{i}{j}', real=True); xs[i, j] = (x, y)
            M[i, j] = x + sp.I*y; M[j, i] = x - sp.I*y
    return M, xs
def w1(D, S): return sp.expand(sum(D[a, b] for a in S for b in S))
def w2(D1, D2, S): return sp.expand(sum(D1[a[0], b[0]]*D2[a[1], b[1]] for a in S for b in S))
D, xs = herm(4); al = [D[i, i] for i in range(4)]
R['H1'] = bool(all(sp.expand(w2(D, D, [(i, j), (j, i)]) - 2*al[i]*al[j] - 2*(xs[i, j][0]**2 + xs[i, j][1]**2)) == 0 for (i, j) in xs))
R['H2'] = bool(all(sp.expand(w2(D, D, [(i, k), (j, l)]) - al[i]*al[k] - al[j]*al[l] - 2*(xs[i, j][0]*xs[k, l][0] - xs[i, j][1]*xs[k, l][1])) == 0
                   for (i, j) in xs for (k, l) in xs))
I = sp.I
def Dpm(s): return sp.Matrix([[4, I, s*I], [-I, 4, 0], [-s*I, 0, 4]])/12
Dp, Dm = Dpm(1), Dpm(-1)
pd = lambda M: all(sp.simplify(M[:k, :k].det()) > 0 for k in range(1, M.rows+1))
ev1 = [S for r in range(1, 4) for S in itertools.combinations(range(3), r)]
h3 = {'herm': Dp == Dp.H and Dm == Dm.H, 'pd': pd(Dp) and pd(Dm), 'total': w1(Dp, range(3)) == 1 and w1(Dm, range(3)) == 1,
      'one_copy': all(w1(Dp, S) == w1(Dm, S) for S in ev1),
      'crossed': all(w2(Dp, Dp, [(i, j), (j, i)]) == w2(Dm, Dm, [(i, j), (j, i)]) for i in range(3) for j in range(i+1, 3)),
      'mixed': w2(Dp, Dp, [(0, 0), (1, 2)]) == sp.Rational(5, 24) and w2(Dm, Dm, [(0, 0), (1, 2)]) == sp.Rational(17, 72)}
R['H3'] = bool(all(h3.values())); R['H3_parts'] = {k: bool(v) for k, v in h3.items()}
eta = sp.Symbol('eta', real=True); De = sp.Matrix([[sp.Rational(1, 2), I*eta], [-I*eta, sp.Rational(1, 2)]]); Ih = sp.eye(2)/2
atoms = list(itertools.product(range(2), repeat=2)); cs = {}
for r in range(1, 5):
    for S in itertools.combinations(atoms, r):
        d = sp.expand(w2(De, De, S) - w2(Ih, Ih, S)); c = sp.Poly(d, eta).all_coeffs() if d != 0 else [0]
        assert d == 0 or sp.expand(d - sp.Poly(d, eta).coeff_monomial(eta**2)*eta**2) == 0
        cs[str(S)] = 0 if d == 0 else int(sp.Poly(d, eta).coeff_monomial(eta**2))
R['H4'] = bool(max(abs(v) for v in cs.values()) == 2); R['H4_nonzero'] = {k: v for k, v in cs.items() if v}
amp = {'00': -sp.Rational(1, 2), '01': I/2, '10': sp.Rational(1, 2), '11': I/2}
def tv(S): return sp.Matrix([sum(amp[h] for h in S if h[-1] == m) for m in '01'])
vE, vF = tv(['00', '01', '11']), tv(['10'])
def gram(u, v): return (u.H*v)[0, 0]
K = sp.Matrix([[gram(vE, vE), gram(vE, vF)], [gram(vF, vE), gram(vF, vF)]])
J = [(0, 1), (1, 0)]
R['H5'] = bool(K == sp.Matrix([[5, -1], [-1, 1]])/4 and w2(K, K, J) == sp.Rational(3, 4)
               and w2(K, K, J) - 2*K[0, 0]*K[1, 1] == sp.Rational(1, 8)
               and round(sp.Rational(172, 1000)**2/2, 6) == sp.Rational(14792, 10**6))
def Kpm(s): return sp.Matrix([[sp.Rational(5, 4), -sp.Rational(1, 4) + s*I/2], [-sp.Rational(1, 4) - s*I/2, sp.Rational(1, 4)]])
Kp, Km = Kpm(1), Kpm(-1)
psd = lambda M: M[0, 0] >= 0 and M[1, 1] >= 0 and sp.simplify(M.det()) >= 0
same = (w2(Kp, Kp, J) + w2(Km, Km, J))/2; opp = (w2(Kp, Km, J) + w2(Km, Kp, J))/2
ind = (w2(Kp, Kp, J) + w2(Km, Km, J) + w2(Kp, Km, J) + w2(Km, Kp, J))/4
R['H6'] = bool(psd(Kp) and psd(Km) and w1(Kp, range(2)) == 1 and (Kp + Km)/2 == K and (same, ind, opp) == (sp.Rational(5, 4), sp.Rational(3, 4), sp.Rational(1, 4)))
R['H6_weights'] = [str(same), str(ind), str(opp)]
def binom(n, p, lo, hi): return sum(sp.binomial(n, k)*p**k*(1-p)**(n-k) for k in range(lo, hi+1))
b1 = binom(17, sp.Rational(1, 5), 0, 6); b2 = binom(17, sp.Rational(3, 5), 7, 16)
R['H7_values'] = [str(sp.N(b1, 10)), str(sp.N(b2, 10))]
R['H7'] = bool(round(b1, 5) == sp.Rational(96234, 10**5) and round(b2, 5) == sp.Rational(96502, 10**5) and 17/sp.Rational(5, 24) == sp.Rational(816, 10) and 1 - sp.Rational(2, 64) == sp.Rational(31, 32))
json.dump(R, fh, indent=1); fh.close(); print({k: v for k, v in R.items() if len(k) == 2}, R['H7_values'], R['H4_nonzero'])
