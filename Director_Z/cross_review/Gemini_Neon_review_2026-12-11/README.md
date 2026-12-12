# Review "Gemini Neon", relayed by the principal, set against own computation

Director Z6, 11 December 2026. ACR Core 1.0, FOCUSED; Mathematics, Science. The review is a relayed report: every item below is "as reported" unless this record says what was executed or read here. The full text as received is in [REVIEW_TEXT.md](REVIEW_TEXT.md).

Programs: `programs/check_neon.py` (10 predicates fixed before the run) and `programs/check_neon_followup.py`. Both rerun in a fresh directory: byte-identical.

## Outcome per item

| Item of the review | Disposition | Basis here |
|---|---|---|
| Root of t⁴ − 4t² + 12t − 5 is 0.4926629843 and rounds to 0.4927, not 0.4926 | **SUPPORTED. A correction to this side.** | A1 (30 digits). This side's map wrote "tanh(βJ) > 0.4926"; that is the truncated value. Corrected in the map, old text struck through. The cross-review record already says "between 0.4926 and 0.4927" |
| Temperatures 1.853325, 2.269185, 1.820478; 81.6736 and 18.3264 per cent; 1.8043 per cent | SUPPORTED | A2 |
| "The PR summary's phrasing conflates the missed band with the full entangled interval" | UNRESOLVED | No sentence is quoted. The bodies of pull requests 321 and 322 contain no such figure (searched). This side's one wrong sentence on this ("nearly all of the temperature range") was corrected earlier the same day in the witness record |
| Tick-3 equations for a general coin, and (2ᵖ − 2)(x − y) = 0 | **SUPPORTED** | Derived by hand here from the two collisions at tick 3; B1 confirms the identity on 5,000 random complex coins (worst residual below 1e-12). The subtraction is two lines. So equal magnitudes on the diagonals are forced at tick 3 for every p > 0 except 1. This proves a step that this side's earlier record carried as "supported by a search" (the reduction to the symmetric form, in modulus) |
| The formula for cos θ(u, p) | SUPPORTED | Derived by hand; B2 |
| The table of eight rows | SUPPORTED | B3′: this side solved N_p(4) = 1 itself; root, cos θ and N_p(5) − 1 agree with every printed digit. From rail 1 the same roots (B5) |
| "Every p in [1.1, 8.0] without 2 admits a unique coin passing ticks 1 to 4, and every one fails at tick 5" | SUPPORTED_IN_SCOPE as a numerical scan | B4′: p = 1.1, 1.2, …, 8.0 (69 values), 40,000 values of u in [0.001, 100]: exactly one root each, N_p(5) > 1 at each. A grid is not a proof; p between grid points, u outside the range and p < 1.1 are not covered. The review's word "exhaustive" is not accepted |
| "Sharp phase transition at p = 2" | as reported | The roots are above 1 for p < 2 and below 1 for p > 2 in the scan; nothing more was examined |
| D² = 2I + 2 Y⊗Y; (I + D + YY)/4 a Bell projector; expectation (1 + t)²/4 in ρ(t) | SUPPORTED | C1 (exact) |
| ⟨W_op⟩ = 4(p₊₊ − p₀₀ − 3(p₋₀ + p₀₋) − 5p₋₋) and the bound by the marginals | SUPPORTED | C2 (exact, all nine cells; and the product-state value equals t⁴ − 4t² + 12t − 5). The inequality to the marginals was checked by hand |
| No reweighting of K, V, D₁ + D₂, I detects below t* | SUPPORTED_IN_SCOPE | C3: a linear program finds a distribution with marginal Bell weights at most 1/2 matching all three expectations at t = 0.42, 0.45, 0.48, 0.4926, and none at 0.4928, 0.5, 0.6. Seven points decided by a solver. "Uniquely optimal" (uniqueness of the weights) was not tested |
| A single-copy measurement of the Bell projector detects every t > √2 − 1 | SUPPORTED as mathematics | C1 and the standard bound 1/2 for separable states (this side's earlier W6). It needs ⟨YY⟩ on one copy; whether that suits G6's apparatus is G6's question |
| T(z) = 1/(z − i), T³ = identity, fixed points | SUPPORTED | E1 (exact) |
| Hessian determinants; laminate constants; susceptibility bound 15ε | NOT rechecked in this record | The laminate bound has the form this side recorded after G6's quarter-cell finding. No program here |
| Nayak and Vishwanath, quant-ph/0010117 | abstract read | "almost uniformly distributed over the interval [−t/√2, t/√2]": as the review says |
| Robens et al., arXiv:1404.3912 | abstract read | "6σ violation of the Leggett-Garg inequality", ideal negative measurements: as the review says. The paper itself was read earlier this session for another record |
| Hensen et al. | ~~abstracts read; counts not confirmed~~ **papers read, counts SUPPORTED** (later the same hour) | arXiv:1508.05949 (pdf sha256 `c4acd5fca880cdc6…`): "We record a total of n = 245 trials", "In our experiment we find k = 196", p ≤ 0.039. arXiv:1603.05705 (`f882aa8c0378fac7…`): "n2 = 300 trials", "k2 = 237 a P-value of 0.061 in the complete analysis". Text extraction; the published versions and any correction were not looked for. This side's ACR07 record had supported the same counts earlier |
| Aaronson, quant-ph/0401062 | abstract read | "if we replace the 2-norm by some other p-norm, then there are no nontrivial norm-preserving linear maps". Note the scope: that theorem is about maps preserving the norm of every vector. The walk question asks only for conservation from sharp starts at finite ticks, which is weaker, so the theorem frames it and does not decide it |
| PR 321 is a draft with 2 commits and 80 files; ten-step width in {6, 7}; patch c0ab1af | SUPPORTED | GitHub API read here (draft, 2 commits, 80 files, head 02c08292); the others are this side's own records |

## This side's own faults in this record

- **B3 failed** at p = 8: the formula's cos θ at the printed u* differs from the printed cos θ by 3.1e-7, and my tolerance was 2e-7. The tolerance ignored the rounding of u* to seven digits. Kept; B3′ solves the root and compares printed digits.
- **B4 failed**: the scan counted up to 2,204 sign changes for p ≥ 3.9. They sit at u between 47 and 100, where N_p(4) − 1 is zero to rounding. Kept; B4′ counts a sign change only when both neighbours exceed 1e-9.
- Counted predicates: 12 (A1, A2, B1, B2, B3, B4, C1, C2, C3, E1, B3′, B4′); 10 pass, 2 failed and kept.

## What it changes

- Map line on the two-copy score: 0.4926 corrected to 0.4927.
- The probability-rule row gains one proved step (magnitude symmetry at tick 3 for all p ≠ 1) and one numerical extension (complex coins fail at tick 5 for 69 values of p). Z6-02's "four ticks suffice" stays scoped to real coins. Sharpened, not moved.
- The general-p template and the single-copy witness concern Director G6's notes and Lean file; they are passed to G6 as inputs.

The reviewer is of a different model family from this side. Its report gains weight here only from what was executed above.


**Later the same day.** Director G6's own audit of the same review (`f377b3f`) was cross-reviewed in `../G6_neon_audit_f377b3f_2026-12-11/`: it supplies the uniqueness argument for the two-copy score and certificates of uniqueness at the eight printed powers, both run here; the continuum of exponents stays open.
