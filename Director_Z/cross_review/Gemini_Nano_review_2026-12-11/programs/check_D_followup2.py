"""Second follow-up. D1a/D1b of check_D_followup.py failed: the residual was log(((s+2)^2/(s^2+4s+4))^k), i.e. log 1, which
sympy left unsimplified. Diagnosis stated before this run: cancel every log argument, then expand logs, then compare.
 D1d: for u = 1/(1+s) and u = 1+s (s > 0), the residual of D1a/D1b becomes 0 after
      replace(log(x) -> log(cancel(x))), expand_log(force=True), and simplify.
 D1e control: the c = 2 variant remains non-zero under the same treatment.
The failures of run1 (D1) and followup1 (D1a, D1b) are kept.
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
    e = val - D
    for _ in range(3):
        e = e.replace(lambda x: isinstance(x, sp.log), lambda x: sp.log(sp.factor(sp.cancel(sp.powsimp(x.args[0], force=True)))))
        e = sp.expand_log(e, force=True)
    return sp.simplify(e)
u1 = 1/(1+s); u2 = 1+s
a = resid(u1, sp.log(1 - u1**2)); b = resid(u2, sp.log(u2**2 - 1)); c = resid(u1, sp.log(1 - u1**2), c=2)
R['D1d_lt1'] = [a == 0, str(a)]; R['D1d_gt1'] = [b == 0, str(b)]; R['D1e_control_nonzero'] = [c != 0, str(c)]
R['all'] = bool(a == 0 and b == 0 and c != 0)
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
