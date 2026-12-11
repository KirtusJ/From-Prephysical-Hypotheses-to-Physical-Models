"""Follow-up to check_witness.py: how the score W of the note behaves away from its working point t = tanh(beta J) = 1/2.

Usage: python3 check_witness_followup.py <new result.json>     (refuses to overwrite)

rho_B(t) = (I + tA + tB + t^2 C)/4 (W2 of check_witness.py, here for symbolic t in (0,1)).
Predicates, fixed before the first run (all exact, sympy).
V1  For two independent copies of rho_B(t): d1 = d2 = 2t, K = t^4, V = (2t - 1)^2, W(t) = t^4 - 4t^2 + 12t - 5.
V2  rho_B(t) has a negative partial transpose iff t > sqrt(2) - 1 (least PT eigenvalue (1 - 2t - t^2)/4), for 0 < t < 1.
V3  W is increasing on (0, 1) and has exactly one root t* there, with 0.4924 < t* < 0.4926; W(1/2) = 1/16.
    Consequence: for sqrt(2) - 1 < t <= t* the pair is entangled and the score is not positive; the working point
    t = 1/2 is above t* by less than 0.008 (reported as a number; no threshold is attached to it).
V4  The one-copy sum <A> + <B> + <C> = 2t + t^2 exceeds 1 iff t > sqrt(2) - 1 (so the one-copy test with a trusted
    Y axis is tight for this family and the two-copy score is not).
"""
import sys, os, json
import sympy as sp
out = sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
t = sp.Symbol("t", positive=True)
I2 = sp.eye(2); X = sp.Matrix([[0, 1], [1, 0]]); Y = sp.Matrix([[0, -sp.I], [sp.I, 0]]); Z = sp.Matrix([[1, 0], [0, -1]])
kr = lambda *m: sp.kronecker_product(*m); I4 = sp.eye(4); I16 = sp.eye(16)
A = kr(X, Z); B = kr(Z, X); C = kr(Y, Y); D = A + B; rho = (I4 + t * A + t * B + t**2 * C) / 4
Om = kr(rho, rho); D1 = kr(D, I4); D2 = kr(I4, D); C1 = kr(C, I4); C2 = kr(I4, C)
tr = lambda m: sp.expand(sp.simplify(m.trace()))
d1 = tr(Om * D1); d2 = tr(Om * D2); K = tr(Om * C1 * C2); V = tr(Om * (D1 - I16) * (D2 - I16)); W = sp.expand(K - V + 2 * (d1 + d2) - 4)
R = {}
def rec(k, ok, val=None): R[k] = {"result": "PASS" if ok else "FAIL", "value": val}
rec("V1", d1 == 2 * t and d2 == 2 * t and K == t**4 and sp.expand(V - (2 * t - 1)**2) == 0 and sp.expand(W - (t**4 - 4 * t**2 + 12 * t - 5)) == 0, str(W))
def pt(r):
    m = sp.zeros(4, 4)
    for i in range(2):
        for j in range(2):
            for k in range(2):
                for l in range(2): m[2 * i + l, 2 * k + j] = r[2 * i + j, 2 * k + l]
    return m
ev = [sp.factor(e) for e in pt(rho).eigenvals(multiple=True)]
least = (1 - 2 * t - t**2) / 4
rec("V2", any(sp.simplify(e - least) == 0 for e in ev) and all(sp.simplify(e - least).subs(t, sp.Rational(1, 3)) >= 0 and sp.simplify(e - least).subs(t, sp.Rational(9, 10)) >= 0 for e in ev)
    and sp.solve(sp.Eq(least, 0), t) == [sp.sqrt(2) - 1], [str(e) for e in ev])
Wp = sp.diff(W, t)   # 4t^3 - 8t + 12 > 0 on (0,1): 12 - 8t > 4
roots = [r for r in sp.Poly(W, t).real_roots() if 0 < r < 1]
lo, hi = sp.Rational(4924, 10000), sp.Rational(4926, 10000)
rec("V3", sp.expand(Wp - (4 * t**3 - 8 * t + 12)) == 0 and len(roots) == 1 and W.subs(t, lo) < 0 < W.subs(t, hi) and W.subs(t, sp.Rational(1, 2)) == sp.Rational(1, 16),
    {"t*": str(sp.N(roots[0], 12)), "1/2 - t*": str(sp.N(sp.Rational(1, 2) - roots[0], 6)), "sqrt2-1": str(sp.N(sp.sqrt(2) - 1, 12))})
s1 = tr(rho * (A + B + C))
rec("V4", sp.expand(s1 - (2 * t + t**2)) == 0 and sp.solve(sp.Eq(2 * t + t**2, 1), t) == [sp.sqrt(2) - 1])
with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
print(json.dumps(R))
