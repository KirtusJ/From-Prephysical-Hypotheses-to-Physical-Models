# FINDINGS (builder, Z6-01 register width) -- see REPORT.md for statement and proof, NOTES.md for the step log
- PROVED: Theorem B (clique bound, subspace bound, containment of Theorem A(iii), exact formula w(M), chain SB <= alpha <= ceil(log2 omega) <= w).
- COMPUTED (exhaustive, certificates re-verified): t=9 pattern M0: SB = 6 (reported 5 is over Z, mirror only), alpha = w = 7.
- COMPUTED (exhaustive): t=5, 679 patterns: alpha = w always; SB < alpha on 22.
- COMPUTED: t=6 counterexample to tightness of the subspace bound: M = {{(2,1),(3,0)},{(3,0),(4,-1)}}, alpha = 3, w = 4; clique of 9 gives 4.
- FAILED and kept: H4 (SB(M0)==5) false; SAT at 6 rows timed out; t=6 exhaustive-w run too slow; three empty result files.
- OPEN: tightness of the clique bound; least w over all passing patterns at t=9.
