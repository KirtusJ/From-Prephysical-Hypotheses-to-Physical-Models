"""Follow-up to check_own.py, whose M2 failed. Diagnosis stated before this run: in check_own.py s = sqrt(1 - g^2)
with g only real, so sympy cannot take conj(s) = s (s is imaginary for |g| > 1) and the Hermitian adjoint leaves
conjugate(sqrt(1 - g^2)) unsimplified; the failure is the checker's, not the construction's (hypothesis |g| < 1
not given to the checker). The failed run is kept (runs/run1).
Predicates, fixed before this run:
 M2a with s a positive symbol and the substitution s^2 = 1 - g^2 applied after expansion, the complex maximally
     mixed bit (rho = I/2, A = g I + i s X, B = g I + i s Z, adjoint W_k^dagger) has Gram g^|h xor k| on all 16 pairs.
 M2b control with a forced failure: A = g I + i s X, B = g I + i s X (same direction) gives G((1,0),(0,1)) =
     tr(B^dagger A)/2 = g^2 + s^2 = 1 != g^2 for g^2 < 1.
"""
import sys, json, itertools
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
g = sp.Symbol('g', real=True); s = sp.Symbol('s', positive=True)
I2 = sp.eye(2); Z = sp.Matrix([[1, 0], [0, -1]]); X = sp.Matrix([[0, 1], [1, 0]])
def bad(A, B):
    W = {h: (B ** h[1]) * (A ** h[0]) for h in itertools.product((0, 1), repeat=2)}; n = 0; vals = {}
    for h in W:
        for k in W:
            d = (h[0] ^ k[0]) + (h[1] ^ k[1])
            v = sp.expand((I2 / 2 * W[k].H * W[h]).trace()).subs(s ** 2, 1 - g ** 2)
            v = sp.expand(v); vals[f'{h}{k}'] = str(v); n += sp.simplify(v - g ** d) != 0
    return n, vals
n, vals = bad(g * I2 + sp.I * s * X, g * I2 + sp.I * s * Z)
R['M2a'] = n == 0; R['M2a_bad'] = int(n)
n2, vals2 = bad(g * I2 + sp.I * s * X, g * I2 + sp.I * s * X)
R['M2b'] = n2 > 0 and vals2['(1, 0)(0, 1)'] == '1'; R['M2b_bad'] = int(n2)
json.dump(R, fh, indent=1, default=str); fh.close(); print(json.dumps(R, default=str))
