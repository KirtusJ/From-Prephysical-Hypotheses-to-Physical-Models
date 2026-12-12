r"""check_three_products.py OUT -- Director Z6, 11 December 2026. Check of Director G6's report (PR 321, comment 7618474501)
that F = [I + (X(x)Z + Z(x)X)/2]/4 is a mixture of exactly three product states and no fewer. Predicate, fixed before
the first run (exact, sympy):
 T1 with a_i = (cos t_i, 0, sin t_i), b_i = (sin t_i, 0, cos t_i), t_i = t0 + 2 pi i/3, weights 1/3, the mixture
    sum_i (1/3) rho(a_i) (x) rho(b_i), rho(v) = (I + v.sigma)/2, equals F for symbolic t0 (each rho pure: |v| = 1).
 T2 two products cannot give F: F's marginals are I/2, so p a1 + (1 - p) a2 = 0 forces a2 = -p a1/(1 - p), and then
    the correlation matrix p a1 b1^T + (1 - p) a2 b2^T = p a1 (b1 - b2)^T has rank <= 1, while F's has rank 2
    (with one product the correlation matrix is a b^T, rank <= 1, and the marginals would be pure).
"""
import sys, os, json
import sympy as sp
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
I2 = sp.eye(2); X = sp.Matrix([[0, 1], [1, 0]]); Y = sp.Matrix([[0, -sp.I], [sp.I, 0]]); Z = sp.Matrix([[1, 0], [0, -1]])
kron = lambda A, B: sp.kronecker_product(A, B)
F = (sp.eye(4) + (kron(X, Z) + kron(Z, X)) / 2) / 4
t0 = sp.symbols('t0', real=True)
rho = lambda v: (I2 + v[0] * X + v[1] * Y + v[2] * Z) / 2
M = sp.zeros(4, 4)
for i in range(3):
    t = t0 + 2 * sp.pi * i / 3
    M += kron(rho((sp.cos(t), 0, sp.sin(t))), rho((sp.sin(t), 0, sp.cos(t)))) / 3
diff = (M - F).applyfunc(lambda e: sp.simplify(sp.expand_trig(sp.expand(e))))
ok1 = diff == sp.zeros(4, 4)
sig = [X, Y, Z]
T = sp.Matrix(3, 3, lambda i, j: sp.trace(F * kron(sig[i], sig[j])))
p = sp.symbols('p', positive=True); a1 = sp.Matrix(sp.symbols('a1:4')); b1 = sp.Matrix(sp.symbols('b1:4')); b2 = sp.Matrix(sp.symbols('c1:4'))
a2 = -p * a1 / (1 - p)
C2 = (p * a1 * b1.T + (1 - p) * a2 * b2.T).applyfunc(sp.simplify)
ok2 = T.rank() == 2 and C2.rank(simplify=True) <= 1
R = {'T1': {'pass': bool(ok1), 'value': str(diff)}, 'T2': {'pass': bool(ok2), 'value': {'T': str(T), 'two-product correlation': str(C2)}}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps({k: v['pass'] for k, v in R.items()}))
