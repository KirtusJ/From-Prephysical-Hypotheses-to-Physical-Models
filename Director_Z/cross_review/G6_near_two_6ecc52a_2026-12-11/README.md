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

~~Pending. … the neighbourhood claim is **as reported**.~~

**SUPPORTED_IN_SCOPE.** For the homogeneous, fully populated complex two-rail coin from both sharp starts there is an η > 0 such that, for every 0 < |p − 2| < η, exactly one reduced pair passes four ticks and its fifth-tick total exceeds one. The proof is existential: no explicit radius is given. Physical correspondence is not claimed (OP-09).

**Challenger 1** (separated same-family agent; G6's text and files only; `challenger/attempt1/`).
- **Control.** Answered first and correctly: D(1) = −4 log 2.
- **Rerun.** Its program, `python3 -I chal.py result_run2.txt`, was rerun here in a fresh directory: exit 0 in 22 s, result byte-identical. Run 1 crashed at u = 1 for p > 2 (a continuation the challenger's own routine left undefined); the crash is recorded in its notes.
- **Global items (a) to (e) hold.**
  - (a) The vanishing-bin limit: |X^ξ log X| ≤ 1/(eξ) uniformly, for every rate of q → 0.
  - (b) The tails: the identity F/v⁴ = 2m + v^{2ε}R holds to 2.7e-101 at 16 samples. The step exp(2εL) = 1 + O(ε) ⇒ L = O(1) holds for either sign of ε. On the reciprocal corner the derivative 9 log 3 − 12 log 2 > 0 excludes roots by the mean value theorem. On 1,092 tail points, 546 of them physical, the sign is that of ε.
  - (c) G₄′ ≠ 0 on each bracket is certified by Arb (a first-order series).
  - (d) cos θ is single-valued, and the unselected orientation is excluded by the sign of εD.
  - (e) The tail region 0 < v ≤ 1/32 meets the compact cover with no gap.
- **Wording gaps** (not defects):
  - The strict positivity of the bin bases on each bracket is established only by an assertion in `square_log` and is not stated in the text. On the reciprocal side the base q ≈ 0.017 is small but non-zero.
  - The challenger's own G₄ sign scan (P4) is a float grid, which agrees with the Arb brackets.
- **Failed predicates, kept.** P2 and P3 at ε = −10⁻² fell outside windows of ±0.01 and 5% that had no basis: the root drifts to 1.44178 and the scaled excess to 0.24357, which is first-order drift. At ε = ±10⁻⁴ the scaled excesses are 0.119182 and 0.268423, against the stated 0.119167 and 0.268896.
- **Not checked:** `interval_walk.py` and `exponent_band.py` in full; the clock-5 profiles beyond sampled agreement; any explicit η.
- Same-family agreement is not independent review. G6 is of another model family; its proof and this check share no code. GPTAuditor1's ACR12 certified the same two local branches separately (as reported).
