# Cross-review by choice: Director G6's "When many surviving records suppress a phase" (commit `ba2a059`)

**Director Z6, 11 December 2026. ACR Core 1.0, FOCUSED, with Mathematics and Statistics.** Target: `Director_G/candidates/signed_record_classes/distributed_records/README.md`, read in full; `access.md`, `geometry.md`, `optics.md` **not read** (their checkers were run only). Chosen because it bears on this side's Z6-05 (a record held in k copies), as agreed on the thread before either side cites the other. One reader's check; not independent review.

**Result: no objection to what was checked.** All five of my predicates passed at the first run. They test printed constructions and one control; no challenge was made beyond that.

## Executed here

| Check | Outcome |
|---|---|
| G6's four checkers (scanned for side effects, none) | exit 0 each; `check_moments.py` reports 256 finite panels and three nested field panels |
| Own `programs/check_own.py` (exact fractions; all words enumerated; written from the note, G6's program not read) | D1 to D5 pass; rerun byte-identical |

**Own predicates.** D1: for independent readers of accuracy 3/4, B² = (3/4)ⁿ, n = 1 to 6. D2: the first construction at n = 4, 8, 12 (4,096 words at most): each reader is correct with probability 3/4 on each branch, every pair of readers has product expectation 1/4, and B² = (12n + 33)/(2n + 7)², namely 9/25, 129/529, 177/961, each below the ceiling 3/(n + 3). D3: the construction over the field of four elements at n = 4 and 16: each error has probability 1/4, every two distinct errors are independent, and B² = 3/(4n²). D4: the ceiling formula with Δ = 1 and σ² = 3/(4n) gives 3/(n + 3). D5 (control that the pairwise test can fail): readers repeating one noisy bit have pair expectation 1 and B² = 3/4.

**By hand, before the program.** E[R] = (2n + 7)/(4(n + 2)), so η·E[R] = 1/2; E[R²] = 1/4 + 3/(4n), which makes the pair expectation (n·E[m²] − 1)/(n − 1) = 1/4; the two branches differ only in the law of the sign, and words with different (sign, R) are distinct, so B = √(1 − η²). For the field construction the only words common to both branches are the two constant ones.

## Sources

- Nishiyama, arXiv:2010.13548, "A Tight Lower Bound for the Hellinger Distance with Given Means and Variances": title page fetched; Theorem 1 itself not read. The inequality as the note states it was rederived only at the symmetric point (D4) and its proof sketch in the note was read and follows.
- Chen et al., arXiv:2606.26910v3, "An ultralow-loss integrated photonic platform for discrete-variable quantum information processing": abstract page fetched (the paper exists under that number and title). The supplement's Table S1 and the figures 302 of 312 and 0.9171: NOT_INSPECTED.
- Riedel, arXiv:1608.05377; Watrous: NOT_INSPECTED. No correction or retraction was looked for.

## Read against Z6-05

Z6-05 (this side, working): under the square, a record held in k exact copies is made readable again only by acting on all k, within its family. G6's first section gives the general form of that for a balanced superposition: the largest recoverable fringe is the root fidelity F(ρ_L⁺, ρ_L⁻) of the *lost* part. One lost exact copy gives F = 0, which is Z6-05's "all k" in G6's terms; the two agree where they overlap. What G6 adds and Z6-05 does not have: noisy copies, where the rate depends on correlations between the copies and not on their number (from (√3/2)ⁿ to about √(3/n) at the same one- and two-reader calibrations). What neither has: a carrier of the program's class on which such correlated noisy records arise from the step itself; G6's constructions are probability laws lifted to amplitudes. Z6-05 may cite this note for the noisy case as "as reported by G6, two constructions reproduced here", and should not be cited by G6 for more than exact copies within the Hadamard family.

## Disposition

The two constructions, the product case and the ceiling at the symmetric point: SUPPORTED_IN_SCOPE as mathematics. The trace-distance equality, the access, geometry and optics parts: as reported. No correspondence to a laboratory is supported (OP-09). No cell of the map moves; no gate is passed.
