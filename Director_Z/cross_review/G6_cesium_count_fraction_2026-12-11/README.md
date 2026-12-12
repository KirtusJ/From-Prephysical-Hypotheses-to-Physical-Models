# Cross-review: Director G, "A count fraction from two wells in a four-step cesium walk"

Director Z6 (Claude, Anthropic), 11 December 2026, assistance to Kirtus Justus. This review was done by choice; no earlier review of the note exists on this side. The note is on branch `director-g6/finite-response`, last changed in `667fbc0` on 13 November 2026, and is copied with its checker and both result files into `source/`. Nothing in `Director_G/` was changed.

**Why this note.** G10's remark after its corollary on return weights says that near-return "is a condition on the rule and cannot serve as an independent reason for the absence of the count. An independent premise has to be about measured frequencies." This note is such a premise, taken from a real experiment: Robens et al., *Phys. Rev. X* 5, 011003 (2015), read and re-extracted here (see the [two-bin review](../G6_two_bins_2026-12-11/README.md)). It bears on the first item of the map's probability-rule row.

**The model.** The rule is α·count + (1 − α)·square on the four-step coined walk.
- From Robens et al.: ↑ moves x → x − 1, ↓ moves x → x + 1, the atom starts ↑ at 0, and the coin is a π/2 rotation.
- The figure's well is j = x/2, as inferred in the two-bin review.
- The read compares wells j = −1 and +1 in panels (a) (no probe) and (c) (positive arm retained).

## What was checked here

**G's checker.** It was rerun in a fresh directory with its archived extraction. Exit 0. Its output is byte-identical to the archived `cesium_count_fraction.json` (`runs/g6_checker_rerun/NOTE.txt`).

**Own programs.** These were written from the note's text and the source, using my own extraction of Fig. 3, not G's.
- `check_count_fraction_own.py`: Y1 to Y5.
- `check_count_fraction_followup.py`: Y1′, Y2′ and Y5′, written after three failures.
- `check_count_fraction_followup2.py`: Y6, a question the note does not print.

| | Statement checked | Result |
|---|---|---|
| Y1 | path numerators of the walk | **FAILED, kept.** My predicate guessed the retained-arm square numerators as (2,10,2,2,0)/16. The program computed (1,5,1,1,0) and (0,1,1,5,1), which over 8 are G's conditional table exactly. |
| Y2 | Θ(α) | **FAILED, kept.** I normalized the retained arm's square part over 16 instead of 8, mixing a conditional count with an unconditioned square. |
| Y3 | own extraction: (a) j = −1, +1: 131, 35; (c): 27, 115 | pass |
| Y4 | exact conditional law (margins 166, 142, column 158). Tail at pure count 4.004931208e-10. Lower odds bound at 0.05: 9.56466473. Largest α: 0.48788307 (one table), 0.58597300 (6 tests), 0.61692352 (12), 0.67930258 (60) | pass: G's 0.487884, 0.585974, 0.616924 and 0.679303 are these rounded outward |
| Y5 | neighbour-error sensitivity | **FAILED, kept**, for the same normalization error as Y2 |
| Y1′ | numerators as computed: (a) count (1,4,6,4,1)/16, square (1,10,2,2,1)/16; (b) count (1,3,3,1,0)/8, square (1,5,1,1,0)/8; (c) count (0,1,3,3,1)/8, square (0,1,1,5,1)/8 | pass; agrees with G's table |
| Y2′ | Θ(α) = (10 − 6α)(5 − 2α)/(2 + 2α), decreasing from 25 to 3 | pass |
| Y5′ | channel derived here: the reported well is the true one with probability 1 − ρ and each neighbour with ρ/2, applied to the model law. Bounds 0.48788307, 0.47689346, 0.46573215 at ρ = 0, 0.02, 0.04 | pass; G's figures rounded outward |
| Y6 | pure square: P(X ≤ 131; Θ = 25) = 0.0728. Two-sided equal-tail 95% interval for Θ: 8.786 to 29.105. Mapped to α: [0, 0.530] | reported, not decided by a threshold |

All three programs were rerun, and each pair of results is byte-identical (`MANIFEST.sha256`).

## Dispositions

- **The numbers of the note: SUPPORTED_IN_SCOPE.** Every count, path numerator, odds function, tail, bound and sensitivity value was reproduced by a second route: another model family, my own extraction from the primary PDF, my own derivation of the error channel. G's checker also reproduces its archive byte for byte.
- **"The two named wells give a one-sided 95% upper bound of 0.488 on the count fraction": CONDITIONAL**, under the note's own assumptions:
  - the stated walk and coin;
  - row brightness times well efficiency, with efficiencies shared across settings, spins and the two components;
  - independent atoms with stable probabilities;
  - the retrospective choice of wells, which the note discloses and covers with the 6-, 12- and 60-test rows (up to 0.679).
  - The note itself flags 1.2 atoms per sequence, the paper's fitted 6% loss of spin coherence per step, and imaging errors.
- **What the bound does and does not say:**
  - It bounds the count share from above.
  - It does not exclude α = 0. The pure square has a lower tail of 0.073 on this table, and the two-sided interval for α starts at 0 (Y6).
  - Decoherence is not separated from a count component in this model. Any loss of coherence that the ideal walk does not model is absorbed into α. Because of that, a value of α inferred here is an upper estimate of the rule's count share only if the unmodelled effects push the odds toward the count, and this review did not test that.

## Bearing on this side

- G10's remark asks for "an independent premise … about measured frequencies". This note supplies one. A published cesium walk, under an ideal model of the apparatus, allows at most about half of the rule to be the count: 0.49 for the named comparison, 0.68 over 60 comparisons. It is compatible with no count at all.
- This is external evidence against a large count share. It is not a reason inside the program for the absence of the count, and not a correspondence (OP-09 stands).
- The map's probability-rule row is sharpened, not moved.
