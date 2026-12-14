r"""check_two_bins_followup2.py OUT -- Director Z6, 11 December 2026. Follow-up to check_two_bins_followup.py run1, whose
X8 FAILED and is kept: the director's symbol p was declared real, not positive, so sympy left 0**p in Omega(pi) and
the identity was not reduced (the note says 0 < p). Written after that failure.
 X8' with p declared positive: Omega(0) + Omega(pi) - 2^p simplifies to 0; Omega(pi/2) + Omega(3pi/2) - 2^(1 + p/2)
     simplifies to 0; the equation 2^p = 2^(1 + p/2) has the single solution p = 2; and for the squared model with tag
     overlap gamma, Omega(phi) + Omega(phi + pi) - 4 simplifies to 0.
"""
import sys, os, json
import sympy as sp
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
p = sp.symbols('p', positive=True); ph, gr, gi = sp.symbols('phi g_r g_i', real=True)
Om = lambda f: sp.Abs(1 + sp.exp(sp.I * f)) ** p
d0 = sp.simplify(Om(0) + Om(sp.pi) - 2**p); d1 = sp.simplify(Om(sp.pi / 2) + Om(3 * sp.pi / 2) - 2**(1 + p / 2))
sol = sp.solve(sp.Eq(2**p, 2**(1 + p / 2)), p)
sq = lambda f: 2 + 2 * sp.re(sp.exp(sp.I * f) * (gr + sp.I * gi))
d2 = sp.simplify(sp.expand_complex(sq(ph) + sq(ph + sp.pi)) - 4)
R = {"X8'": {'pass': d0 == 0 and d1 == 0 and sol == [2] and d2 == 0,
             'value': {'d0': str(d0), 'd1': str(d1), 'solutions': str(sol), 'd2': str(d2)}}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
