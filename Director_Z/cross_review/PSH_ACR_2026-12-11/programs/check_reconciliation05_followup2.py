"""Second follow-up prompted by Reconciliation 05: predicate H2b of check_acr03.py is labelled "exact" in its docstring
but was decided by 30-digit evaluation with a tolerance of 1e-20. This program decides it exactly.

Usage: python3 check_reconciliation05_followup2.py <new result.json>   (refuses to overwrite)

Predicate, fixed before the first run.
H2b'  For all 1 <= n, m <= 60 (3600 pairs): Q(n, m) = (1/m) sum_{j=1..m} sin^2(pi n j / m) equals 0 if m divides n and
      1/2 otherwise. Exact method: 2 sin^2(t) = 1 - cos(2t), and sum_{j=1..m} z^(n j mod m) reduced modulo the m-th
      cyclotomic polynomial is the integer m if m | n and 0 otherwise (z a primitive m-th root of unity); so
      Q = (m - that integer)/(2m). The reduction is done with integer polynomial arithmetic.
      Control: for (n, m) = (2, 4) the residue is 0 and for (4, 4) it is 4; a deliberately wrong modulus (the
      cyclotomic polynomial of 2m) gives a nonconstant residue for (1, 3).
"""
import sys, os, json
import sympy as sp
out = sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
x = sp.Symbol("x")
def residue(n, m, mod_index=None):
    phi = sp.Poly(sp.cyclotomic_poly(mod_index or m, x), x, domain="ZZ")
    p = sp.Poly(sum(x ** ((n * j) % m) for j in range(1, m + 1)), x, domain="ZZ")
    return p.rem(phi)
bad = []; cnt = 0
for n in range(1, 61):
    for m in range(1, 61):
        cnt += 1; r = residue(n, m)
        want = m if n % m == 0 else 0
        if not (r.degree() <= 0 and r.as_expr() == want): bad.append((n, m, str(r.as_expr())))
        else:
            Q = sp.Rational(m - want, 2 * m)
            if Q != (0 if n % m == 0 else sp.Rational(1, 2)): bad.append((n, m, "Q"))
ctl = residue(2, 4).as_expr() == 0 and residue(4, 4).as_expr() == 4 and residue(1, 3, 6).degree() > 0
R = {"H2b'": {"result": "PASS" if (not bad and ctl) else "FAIL", "value": {"pairs": cnt, "violations": bad[:5], "controls": bool(ctl)}}}
with open(out, "x") as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
