"""Check of Gemini Neon's relayed note (principal, 11 December 2026) on G6's 7b0fd75 review:
the claimed O(theta^2) valley-conversion suppression at nonzero total momentum K.

Map cell: none of Director Z's rows (matched scattering is G6's lane); checked at the
principal's request.

Inputs: Neon's note (NEON_NOTE.md, verbatim); G6's check_packets.py and
check_valley_scattering.py at f5133e2 (copied to a scratch directory, path argv[2]).

Predicates (fixed before the first run).
 N1 (algebra, exact): with E = eps*theta, K = beta*theta, the series of Neon's
    shift(E,K) = -i tan^2(theta) sin E / (cos E - cos K) is 2 i eps theta/(eps^2-beta^2) + O(theta^3),
    and of ratio(E,K) = 1 + tan^2(theta) (cos E - 1)/(cos E - cos K) is
    1 + eps^2 theta^2/(eps^2-beta^2) + O(theta^4).  (sympy series, residual simplified to 0)
 N2 (arithmetic): the four P/theta^2 entries of Neon's table equal P/theta^2 of its own
    "Exact Analytic Central P" column to its printed six digits (half-unit window).
 N3 (attribution): Neon's "G6 check_packets.py Sim" column equals G6's checker output,
    rerun here, to Neon's printed digits (half-unit window of the last printed digit).
 N4 (central value, numerical, not a proof): propagating G6's own K = q = theta packet with
    width 0.04 theta and 0.02 theta (theta = 0.4, 0.2), the width-squared extrapolation to
    zero width agrees with Neon's "exact analytic central P" to within the change between
    the two widths. Reported as numbers with the difference; a predicate that can fail.
 N5 (attribution of K=0 relation): at K = 0, Neon's identity reads
    F_even = i tan^2(theta) cot(E/2) + sec^2(theta) F_odd. G6's on-shell K = 0 relation is
    cot d_o = sec^2(theta) cot d_e - tan^2(theta) cot q. Record (no pass/fail) that these are
    not the same relation under F = cot d, so Neon's F is not cot delta and the map F -> delta
    is needed for the "Hence" step. Printed as a check of the symbolic difference.
Result file opened with 'x'.
"""
import sys, runpy
from decimal import Decimal
import numpy as np
import sympy as sp

out, src = sys.argv[1], sys.argv[2]
L = []
th, eps, beta = sp.symbols('theta epsilon beta', positive=True)
E, K = eps*th, beta*th
shift = -sp.I*sp.tan(th)**2*sp.sin(E)/(sp.cos(E)-sp.cos(K))
ratio = 1 + sp.tan(th)**2*(sp.cos(E)-1)/(sp.cos(E)-sp.cos(K))
s_ser = sp.series(shift, th, 0, 3).removeO()
r_ser = sp.series(ratio, th, 0, 4).removeO()
d1 = sp.simplify(s_ser - 2*sp.I*eps*th/(eps**2-beta**2))
d2 = sp.simplify(r_ser - (1 + eps**2*th**2/(eps**2-beta**2)))
L.append(f"N1 shift series residual {d1}; ratio series residual {d2}: {'PASS' if d1 == 0 and d2 == 0 else 'FAIL'}")

table = [("0.40", "0.001567133", "0.001567562", "0.009795"),
         ("0.20", "0.002040601", "0.002038716", "0.051015"),
         ("0.10", "0.000852118", "0.000851385", "0.085212"),
         ("0.05", "0.000266045", "0.000265830", "0.106418")]
def within(x, printed):
    p = Decimal(printed); q = Decimal(1).scaleb(p.as_tuple().exponent)
    return abs(Decimal(x) - p) <= q/2
ok2 = all(within(Decimal(P)/Decimal(t)**2, r) for t, P, _, r in table)
L.append(f"N2 P/theta^2 column from Neon's own P column: {'PASS' if ok2 else 'FAIL'}")

mod = runpy.run_path(src + "/neon_matched_contact/check_packets.py")
run = mod["run"]
sims = {}
ok3 = True
for t, P, simP, _ in table:
    th_ = float(t); w = .04*th_
    m = run(th_, th_, w, int(4.5/w), int(8/w), 2**int(np.ceil(np.log2(25/w))), K=th_)
    sims[t] = m
    ok3 &= within(f"{m:.12f}", simP)
    L.append(f"  G6 checker K=q=theta={t}, width 0.04 theta: {m:.9g}; Neon printed {simP}")
L.append(f"N3 Neon's sim column = G6's checker output: {'PASS' if ok3 else 'FAIL'}")

ok4 = True
for t in ("0.40", "0.20"):
    th_ = float(t); w2 = .02*th_
    m2 = run(th_, th_, w2, int(4.5/w2), int(8/w2), 2**int(np.ceil(np.log2(25/w2))), K=th_)
    m1 = sims[t]
    extrap = m2 - (m1 - m2)/3.0          # P(s) = P0 + c s^2, s ratio 2
    neon = float([r for r in table if r[0] == t][0][1])
    gap = abs(extrap - neon); spread = abs(m1 - m2)
    ok4 &= gap <= spread
    L.append(f"  theta={t}: width .04t {m1:.9g}, .02t {m2:.9g}, extrapolated {extrap:.9g}, Neon central {neon}, |diff| {gap:.3g}, width change {spread:.3g}")
L.append(f"N4 zero-width extrapolation agrees with Neon's central values within the width change: {'PASS' if ok4 else 'FAIL'}")

q, h, om = sp.symbols('q h omega', positive=True)
cot_e = (sp.cos(th)*sp.sin(om)*h + sp.sin(th)**2*sp.cos(q))/sp.sin(q)
cot_o = sp.sin(om)*h/(sp.cos(th)*sp.sin(q))
g6_rel = sp.simplify(cot_o - (cot_e/sp.cos(th)**2 - sp.tan(th)**2*sp.cot(q)))
neon_rel_as_cot = sp.simplify(cot_e - (sp.I*sp.tan(th)**2*sp.cot(om) + cot_o/sp.cos(th)**2))
L.append(f"N5 G6's K=0 relation residual {g6_rel} (expected 0); Neon's identity read with F = cot delta, residual {neon_rel_as_cot} (non-zero => F is not cot delta; the F -> delta map is needed)")
with open(out, 'x') as fh: fh.write("\n".join(L) + "\n")
print("\n".join(L))
