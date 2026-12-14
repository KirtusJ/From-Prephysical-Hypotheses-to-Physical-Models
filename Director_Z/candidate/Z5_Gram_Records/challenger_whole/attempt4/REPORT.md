# Challenger attempt 4 on Z5 "Gram Records" (final text): report

Separated first pass by the same model family as the author. Not independent review. No repository file outside `attempt4/` was changed; no patch is needed for the report itself.

CONTROL. H = [[1,1],[1,-1]]: 4 paths of length 3 from 0 to 0 (000, 010, 001, 011), gains 1, 1, 1, -1, sum 2.

RESULT. No KILL. Five WOUNDS (two confirmed by run, three by explicit derivation). F1, F2, F3, F6, F7, the +-1 minima and n-th-root values of F10, and both tallies: NO_FINDING.

## Wounds

W-A (run). FORM.md line 27, F10 (ii): "Calibration can be weakened to strength ratios <= rho: Sum K >= -c(n-1)/2 - (1-c) floor(n^2/4)". No "odd n". As worded it fails for even n: rho = 1 at n = 2, 4, 6, 8 (min -n/2 below bound -(n-1)/2; 1, 3, 10, 35 violating sign patterns) and n = 2 at rho = 2, 3. It holds on every odd n tried (3, 5, 7; rho 1, 2, 3). This is the even-n slip the same cell already corrected once, repeated in the builder's item.

W-B (run). FORM.md line 27, F10 (i): "M = 6 is least", and "the arms are class vectors only when the class's M is a multiple of n". True only for scalar arm amplitudes. F6 defines K on vectors, and arms that carry records are vectors: v_i = e_i - e_(i+1) (entries 0, +-1; equal norms; sum 0) give Sum K = -n/2 for n = 3..9. Built inside the class with gains +-1 only (M = 2), n = 3: HxH on a 4-vertex walker, an instrument with degree-2 +-1 register steps, a degree-2 +-1 analyzer; every step passes D1; each K = -1/2, Sum K = -3/2 < -1. Three steps in sequence, not one homogeneous step (the caveat the text gives for its own (i)). Bearing: MAP.md line 11 lists F10 in the Complex structure row; a real +-1 class already shows the F10 separation, so F10 says nothing about complex gains. This strengthens F10 and removes that placement.

W-C (derivation). FORM.md line 23, F3: "seen by the read of the launch vertex". SPECIFICATION D5 says coarse-graining "is stated with each use"; F3 states none. Under S5 the read is of the joint vertex. With D8's clock as a cyclic counter the joint launch vertex has clock 0 and is unoccupied at ticks k+1 to L-1, so the literal read sees nothing there. The proof (and my run) use the walker marginal at v. Conditional on the clock being a counter; D8 does not say. N is also undefined in FORM (walker size is what holds).

W-D (derivation). FUNCTION.md line 27, P2: "A walker-controlled instrument is invisible iff ...". F1 says "leaves the walker's state unchanged". A constant register flip C_x = X satisfies the condition and changes S5's joint end read with weight 1. D8 has the right words ("invisible to the walker").

W-E (derivation). MAP.md line 10 puts F8 under "Derived inside Z5 (FOLLOWS)". FORM F8 is conditional on S3 with the exponent left open plus import hypotheses (complete preparation menu, absolute port-local reads, raw-sum conservation), none of which is in S1 to S5; given S3 it is empty by the text's own words. It is an import, not a derivation. Same kind, smaller: OVERVIEW.md line 15 "Records do not last forever" has no statement in FORM or SPECIFICATION (D6 says only that lifetime depends on R, eps, U); ANSWERS line 33 withdrew that sentence. Boundary: D1 admits d = 0 (A = 0), where U = A/sqrt(d) is undefined.

## Denominators
- f1_f2_f3: 185 carriers (96 = every N = 2 class step over {0} and mu_4; 40 N = 2 mu_12; 25 N = 3 cube-root; 24 N = 4, seeded). 105,102 instances, 41,997 qualified (state changed). F1 each direction 41,997/41,997; mixed-state form 105,102/105,102. F2 39,176/39,176 (even N). F3 41,997/41,997 for windows starting at s = 0, 1, 2. Forced control (seen at s = 0 alone) false on all 41,997. Informational: +-1 analyzers alone miss 4,907 changes (consistent with F2). The N(N-1) window never failed, so sharpness is untested; first seen tick <= 5.
- f6_f10: 188,386 arm tuples, 186,568 defined, 0 below -n/2; 165,075 all non-zero, 280 equalities, iff both ways 0 failures; 21,493 with one zero arm, 0 equalities.
- f7_tally: H.diag(1, zeta8) is a class step; no scalar power to t = 2000; 2cos(phi) = -1 - sqrt(2)/2 has minimal polynomial 2x^2 + 4x + 1 (not an algebraic integer), so no projective period.

## Rerun (from attempt4/programs; result files are opened with 'x', use new names)
    python3 f1_f2_f3.py ../results/f1_f2_f3_run1.txt     (56 s)
    python3 f6_f10.py ../results/f6_f10_run1.txt         (14 s)
    python3 f7_tally.py ../results/f7_tally_run1.txt
Python 3 with sympy 1.14.0 and numpy, already installed. Seed 20261214. Each program ran once; no predicate was edited after a run; none failed except those reported.

## Not checked
F4, F5, F8, F9 (E3, E4, E5, the certificate, Renou et al., Hoffreumon and Woods); D8 and D8' on a clocked carrier; F3 at N >= 5, on the joint carrier, or with a start not reached from a sharp vertex; F2 at odd M or N >= 6; N = 3 and 4 carriers are sampled, not enumerated; F10 (ii) for non-+-1 strengths between 1 and rho, (iii), (v), and "M = 6 is least" for scalar arms (argued by hand only: zero sums of p^a-th roots have a multiple of p terms); E1 to E8 reruns; U^32 = I on Z6-04's carrier; Lean. No float decided a predicate.
