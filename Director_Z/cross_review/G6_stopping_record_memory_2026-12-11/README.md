# Cross-review: Director G6, "What a stopping record must remember"

Director Z6, 11 December 2026. ACR Core 1.0, FOCUSED; Mathematics. Done by choice: the note answers this side's off-arc classical chain ([earlier record](../G6_tree_arrivals_2026-12-11/README.md)) and bears on the records row.

**Target.** `Director_G/What_a_stopping_record_must_remember.md` at commit `8533717`, with `check_arrival_memory_and_parity.py` (sha256 `aa9208de07819c16…`) and `lean/PositiveArrivalKernel.lean` (`ef6d68d1d6ff7b9b…`). Nothing under `Director_G/` was changed.

## What was executed here

| Check | Outcome |
|---|---|
| G6's checker, run from a scratch export | Exit 0. Prints: equal one-tick laws; five-tick total variation 1/8; one-source lower bound 1/16; 71-launch power 0.951683944 |
| G6's Lean file, Lean 4.19 with Mathlib | Exit 0. Axioms printed: `propext`, `Classical.choice`, `Quot.sound` only. No `sorry`, no `native_decide` |
| Own program `programs/check_own.py` (exact rationals) | L2, Q1, Q2, Q3, M1 pass. **L1 failed as written and is kept.** Q4 is void (see below) |
| Own follow-up `programs/check_own_followup.py` | Q4′ passes with its control. Q5 is not counted (see below) |

Both own programs were rerun in a fresh directory: byte-identical.

## Findings

1. **The line statement depends on the order of coin and shift (scope point).** L1 asked for equal full laws after one tick in all 8 conventions. It holds in the 4 with coin then shift, which is the convention of G6's Lean definition, and fails in the 4 with shift then coin: there the two rail launches sit at different positions after one tick and their laws never agree. The 3/4 and 1/4 at tick three with position > 0 hold in all 8 (no weight sits at zero at an odd tick, so the side of zero does not matter). The note says "ordinary homogeneous Hadamard line" and does not name the order. Disposition of the line sentence: SUPPORTED_IN_SCOPE for coin then shift.
2. **One-query bound.** Q1: each of the 2 × 4 deterministic one-bit guesses wins exactly 2 of 4. Q4′: for all 18 one-bit strategies that may also decline to arrive, P(arrives and correct) = P(arrives)/2 exactly. Control: of the 81 two-bit strategies, 62 violate that equality and the best reaches certainty, so the predicate can fail. The 2⁻⁵ bound for five arrivals then follows from fresh bits per launch; that last step is the note's argument, read and not enumerated here.
3. **Numbers.** 9/16; power 0.947521 at 70 launches and 0.951684 at 71: reproduced exactly.
4. **Margins.** The one-source inequality 1/16 ≤ η₄ + η₃ + (η₂ + η₁)/4 was derived by hand here in four lines and agrees with the note. M1 tried 2,000 random fits on a four-state toy carrying the three facts (2,000 of 2,000 met the hypothesis): no violation, least slack 0.293. This sampling was nowhere near the bound and adds little to the derivation.
5. **Tree statements** (p₃ ≥ p₁/4, the two-preparation split, the parity table) rest on G6's checker and Lean file, both built here. No own program was written for the forty-vertex carrier in this record.

## This side's own faults in this record

- **Q4 was a constant True.** It compared (1/2)⁵ with 1/32 in a loop. It is void and is not counted. Q4′ replaces it.
- **Q5 is not a search.** Its docstring says "exhaustive search over adaptive two-launch strategies"; the code multiplies two single-launch maxima. It is not counted.
- Counted predicates: 7 (L1, L2, Q1, Q2, Q3, M1, Q4′); 6 pass, 1 failed and kept.

## Not inspected

Del Santo and Dakić; Massa et al. (the reported 0.961 ± 0.006 and 0.498 ± 0.006): NOT_INSPECTED here. The other two notes of the same commit (histories kernel; pair read) are unread. Whether a retraction or correction exists for either paper was not looked for.

## Disposition

SUPPORTED_IN_SCOPE for the mathematics executed above, with the scope point of finding 1. The note's own limits are kept as it states them: the exclusions hold against named rival classes (a common stochastic kernel on complete vertex laws; a one-query carrier), and "a classical signed wave" or a field across both inputs reproduces the effect. So this is no reason for the square and no correspondence (OP-09). Reviewer and author's tools are of different model families; this side's sub-checks are its own.

**Map.** Records row, sharpened and not moved: this side's off-arc chain is excluded once complete vertex laws at five clocks, or two preparations, are read. No cell changes.
