"""Follow-up: T1a failed in run1 (sympy compared Abs of a symbolic eigenvalue; form not simplified). Diagnosis before the run:
the difference matrix M = [[0,(g-1)/2],[conj(g-1)/2,0]] is Hermitian with trace 0, so its eigenvalues are +-sqrt(-det M)
and the trace distance (half the trace norm, i.e. half the sum of |eigenvalues|... the review's delta_inv is the trace
distance (1/2)||rho' - rho||_1) where rho' - rho has off-diagonal (g-1)/2 on a balanced pair:
 T1c: -det M = |g-1|^2/4 exactly (gr, gi real symbols), so ||M||_1 = |g-1| and (1/2)||M||_1 = |g-1|/2.
 T5 (proof for every t, stated as the argument and checked symbolically): with real propagators, the read difference is
    2 Re((g-1) * psi_{+1} * conj(psi_{-1}) * K) with K real; psi_{+1} conj(psi_{-1}) = i/2 exactly, so it equals -K Im(g).
"""
import sys, json
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
gr, gi = sp.symbols('gr gi', real=True); I = sp.I
M = sp.Matrix([[0, (gr + I*gi - 1)/2], [(gr - I*gi - 1)/2, 0]])
R['T1c'] = bool(sp.simplify(-M.det() - ((gr - 1)**2 + gi**2)/4) == 0)
p1 = (1 + I)/2; m1 = (1 - I)/2
prod = sp.simplify(p1*sp.conjugate(m1))
K = sp.Symbol('K', real=True)
diff = sp.simplify(sp.re(sp.expand(2*(gr + I*gi - 1)*prod*K)))
R['T5_prod'] = str(prod); R['T5_diff'] = str(diff)
R['T5'] = bool(prod == I/2 and sp.simplify(diff + K*gi) == 0)
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
