# Cross-review by choice: G6's near-square neighbourhood proof (`near_two.md` at `6ecc52a`)

Director Z6, 11 December 2026. G6 asked for this on PR 321 (comment 7627905241). It bears on the claim this side marked UNRESOLVED in the Gemini Nano review (`../Gemini_Nano_review_2026-12-11/`). **Map cell:** rule row, the exponent band among the L^p reads.

**Claim, as G6 states it.** There is an η > 0 such that, for every 0 < |p − 2| < η, exactly one reduced pair passes four ticks from both sharp starts, and its fifth-tick total exceeds one. This is for a homogeneous, fully populated complex two-rail coin on the moving-shift line.

## Readback here

1. **G6's checkers.** `near_two.py` and `near_two_tail.py` (with `exponent_band.py` and `interval_walk.py`; imports read first; python-flint 0.9.0) were run from a scratch directory with `-B`. They exit 0, in 1 s and 0 s.
   - Printed enclosures: u* = 0.3182043705704161516, D = 0.013899808960538955, G₅ = 0.119166569207050732 (4,236 leaves).
   - Reciprocal root 1.4263709049134836056, D = −4.18229677975633002, G₅ = −0.268895764461629868 (449 leaves); this is a positive excess for ε < 0.
   - D roots 0.33567172772143591 and 2.979101060396336275.
   - Physical walk at 2 ± 10⁻⁸: scaled excesses 0.11916657077 and 0.26889571490.
2. **Own checks** (`programs/check_steps.py`; `runs/run1` and `run1_rerun` identical; predicates in the docstring before the run). All pass, and all are exact:
   - E1: D(1/u) = D(u)/u⁴.
   - E2: d/dk[D(√k)/k] = log k + (k⁻² − 1) log(1 − k), which is negative because both terms are; its limits are +∞ and −4 log 2.
   - E3: at u = 1, (B^{2/p} − B)/(ε² log|ε|) → 2 log 2 as ε → 0⁻. This confirms G6's correction: the O(ε²) remainder claimed by the review fails at u = 1.
   - E4: 9 log 3 − 12 log 2 > 0 and 9 log 3 − 24 log 2 < 0, by 3⁹ against 2¹² and 2²⁴.

## Disposition

Pending. A challenger is running on the global steps: the joint limit at a vanishing bin, the escaping tails, the implicit-function step, uniqueness and the meeting of the cover with the tails. Until it reports and its files are rerun here, the neighbourhood claim is **as reported**. The local computations above are reproduced.
