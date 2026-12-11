"""Follow-up to check_D.py. D1 failed in run1 with residual (u^2-1)^2 (log|u^2-1| - log(u^2-1)): sympy did not resolve
Abs under u > 0 alone. Diagnosis stated before this run: the identity is to be checked on each side of u = 1.
 D1a: for u in (0,1) (u = 1/(1+s), s > 0), d delta/dp at (2,0) minus D, with log|1-u^2| written log(1-u^2), simplifies to 0.
 D1b: for u > 1 (u = 1+s, s > 0), the same with log(u^2-1), simplifies to 0.
 D1c control: replacing -4u^2 ln 2 by -2u^2 ln 2 in D makes D1a's difference non-zero (a forced failure).
The D1 failure of run1 is kept.
"""
import sys, json
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
p, d = sp.symbols('p delta', real=True); s = sp.Symbol('s', positive=True)
def resid(u, logabs, c=4):
    L = ((1 - u**2)**2 + d)**(p/2); Rr = (1 + u**p)**2 - 2**p * u**p
    F = L - Rr
    val = (-sp.diff(F, p) / sp.diff(F, d)).subs({p: 2, d: 0})
    D = 2*u**2*(u**2 - 1)*sp.log(u) - c*u**2*sp.log(2) - (1 - u**2)**2*logabs
    return sp.simplify(sp.expand_log(sp.simplify(val - D), force=True))
u1 = 1/(1+s); u2 = 1+s
a = resid(u1, sp.log(1 - u1**2)); b = resid(u2, sp.log(u2**2 - 1)); c = resid(u1, sp.log(1 - u1**2), c=2)
R['D1a'] = [a == 0, str(a)]; R['D1b'] = [b == 0, str(b)]; R['D1c_control_nonzero'] = [c != 0, str(c)]
R['all'] = bool(a == 0 and b == 0 and c != 0)
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
