# Challenger notes, near_two.md (work dir only)

CONTROL. D(1) = 2*1*0*log1 - 4*1*log2 - 0 = -4 log 2 = -2.772588722239781...
(the near_two.md text also states the u=1 first derivative is -4 log 2: consistent).

Predicates fixed BEFORE running chal.py (own implementation: complex path sums, coin
C = n[[u,1],[1,u e^{i theta}]], columns = incoming rail; analytic continuation of |P(w)|^2 in
cos(theta) via Chebyshev for the p-derivative only):
P1 both sharp starts give identical N_p(4) and N_p(5) at sampled physical points (rel diff < 1e-40, dps 60).
P2 for eps in {+-1e-2,+-1e-3,+-1e-4}: over a log grid u in [1e-6,1e6] (4001 pts, plus refinement),
   physical points (B>=0, |cos|<=1) with sign change of N4-1 between adjacent physical grid points: exactly one,
   near u=0.3182 (eps>0) or u=1.4264 (eps<0).
P3 at that root N5-1 > 0 from both starts, and (N5-1)/|eps| within 5% of 0.1192 / 0.2689.
P4 G4(u)=dN4/dp at p=2 (mp.diff of continued residual): sign changes on log grid u in [1/32,32]: exactly two,
   at u~0.3182 and u~1.4264 (v~0.70109).
P5 README identity F4/v^4 = 2m + v^(2eps) R(p,v) holds (rel 1e-30) at sampled (p,v) on the direct branch.
P6 tail sequences: for eps=+-10^-j (j=2..8) and v=10^-i (i=2..40), F4 (direct and reciprocal) != 0 with the
   sign of eps (direct: F4/v^4 sign; reciprocal: F/s^2 sign), at all points where computed.
P7 |R(p,v)+2|/|eps| bounded (<50) over the P6 grid (uniform O(eps) used in the tail argument).

Run 1 (python3 -B chal.py result_run1.txt): crashed in P4 (N returned None inside mp.diff at points where the
continued B or bin square is <= 0, e.g. u=1, p>2). No result file written (open at end). Console kept here:
P1 PASS (26 samples). P2 PASS at eps=+-1e-3,+-1e-4, +1e-2; P2 FAIL at eps=-1e-2: one root, at 1.44178, outside
my +-0.01 window around 1.42637 (O(eps) drift; tolerance had no basis). P3 FAIL at eps=-1e-2: scaled 0.24357 vs
0.26890 (9% > my 5%; O(eps) drift). All other P3 PASS. Failures kept.
Fix for run 2: G4 by one-sided difference from the side where the expression is defined; result written incrementally.

Run 2 (python3 -B chal.py result_run2.txt): P1 PASS; P2/P3 as run 1 (same two FAILs at eps=-1e-2, kept);
P4 PASS (sign changes only in [0.31790,0.31864] and [1.42405,1.42734]); P5 PASS (rel 2.7e-101);
P6 PASS (1092 tail points, 546 physical, 0 sign failures); P7 PASS (max |R+2|/|eps| = 4.785).
Authors' near_two.py and near_two_tail.py replayed from copy gcopy/: exit 0 both.
