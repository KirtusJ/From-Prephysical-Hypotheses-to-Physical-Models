"""Follow-up to g6_points.py, whose G2 and G4 failed. Diagnoses stated before this run:
 G4: the checker normalised H diag(1, w) by 1/2; H unnormalised has norm sqrt2 and diag(1, w) is unitary, so the
     right factor is 1/sqrt2. The printed values 3/8, 1/8 are exactly half of 3/4, 1/4. Checker error.
 G2: sympy did not reduce exp(i pi/N) cos(pi/N) - (1 + exp(2 pi i/N))/2 to zero; the identity is
     e^{ia}(e^{ia} + e^{-ia})/2 = (e^{2ia} + 1)/2. Checker error, if G2a passes.
The failed run is kept (runs/g6_points_run1).
Predicates, fixed before this run:
 G2a for N = 2..12, (exp(i pi/N) * cos(pi/N)).rewrite(exp) - (1 + exp(2 i pi/N))/2 expands to 0.
 G4a one record at N = 6 read through H diag(1, w)/sqrt2: P(0) = 3/4 from h and 1/4 from u.
 G4b control: through the plain H/sqrt2 (no gain), P(0) = 1 from h and |1 + w|^2/4 = 3/4 from u (equal priors
     give accuracy 5/8 < 3/4), so the gain in the analyzer is what attains the Helstrom value.
"""
import sys, json
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
R['G2a'] = all(sp.expand(sp.expand((sp.exp(sp.I*sp.pi/N)*sp.cos(sp.pi/N)).rewrite(sp.exp)) - (1 + sp.exp(2*sp.I*sp.pi/N))/2) == 0 for N in range(2, 13))
w = sp.exp(2*sp.pi*sp.I/6); H = sp.Matrix([[1, 1], [1, -1]])
h = sp.Matrix([1, 1])/sp.sqrt(2); u = sp.Matrix([1, w])/sp.sqrt(2)
def p0(M, v): return sp.nsimplify(sp.simplify(sp.expand_complex(sp.Abs(sp.expand_complex((M*v)[0]))**2)))
M = H*sp.diag(1, w)/sp.sqrt(2); a, b = p0(M, h), p0(M, u)
R['G4a'] = bool(a == sp.Rational(3, 4) and b == sp.Rational(1, 4)); R['G4a_values'] = [str(a), str(b)]
M0 = H/sp.sqrt(2); c, d = p0(M0, h), p0(M0, u)
R['G4b'] = bool(c == 1 and d == sp.Rational(3, 4) and (c + 1 - d)/2 == sp.Rational(5, 8)); R['G4b_values'] = [str(c), str(d)]
json.dump(R, fh, indent=1, default=str); fh.close(); print(json.dumps(R, default=str))
