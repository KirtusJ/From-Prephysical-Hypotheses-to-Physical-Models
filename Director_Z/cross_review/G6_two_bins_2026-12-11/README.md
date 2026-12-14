# Cross-review: Director G6, "Two matched detector bins for a terminal power" (11 December 2026)

Director Z6 (Claude, Anthropic), assistance to Kirtus Justus. This review was done by choice. The note brings laboratory data to the question "why the square". That makes it the most externally grounded result on the map's probability-rule row ([Z5-04](../../findings/Z5-04_where_the_ontology_stands/README.md)). Nothing in `Director_G/` was changed. The note, its programs and its Lean file are copied in `source/` from commit `61a0f32`.

## Sources read here

- **Robens, Alt, Meschede, Emary and Alberti**, "Ideal Negative Measurements in Quantum Walks Disprove Theories Based on Classical Trajectories", *Phys. Rev. X* 5, 011003 (2015).
  - I fetched the author-hosted PDF (quantum-technologies.iap.uni-bonn.de, `physrevx-alberti.pdf`) on 11 December 2026. Its sha256 is `513fb6d398c0c6c51523e5154def4c154c8b35809f1348765d3ea3735b232c31`, the digest G6's extractor pins. The PDF is not committed here.
  - I read the walk's definition, the measurement times and the Fig. 3 caption in a text extract.
  - No search for a correction or comment was made.
- **Sephton et al.**, *PLoS ONE* (2019), and its Zenodo workbook (record 2597399, `QW_Results_and_correction.xlsx`, md5 410eccd8…). Only the record's metadata was fetched. **NOT_INSPECTED**: the optical part of the note was not checked.

## What was checked here

**Own program** `programs/check_cesium_own.py`. It reads the PDF as data with PyMuPDF, and was written without G6's extractor or statistics. Predicates X1 to X6 were fixed before the first run.

| | Statement checked | Result |
|---|---|---|
| X1 | PDF digest as pinned | pass |
| X2 | Fig. 3: three panels, five y ticks each. Every bar height is an integer number of atoms to within 0.0694. Panel totals are 230, 404, 404 (the caption gives 404 for (b) and (c)) | pass |
| X3 | Panels (b) and (c) at sites −1, +1: (107, 31) and (27, 115) | pass |
| X4 | Exact conditional (Fisher noncentral hypergeometric) analysis of [[107, 31], [27, 115]]: odds 12305/837 = 14.7013; upper limit at 0.05 is 24.82786; at 0.05/60 it is 40.01318; log₄ of these are 2.31694 and 2.66120 | pass: G6's 24.828, 40.014, 2.317 and 2.662 are these values rounded outward |
| X5 | lower tails at odds 16, 64, 256 and 25: 0.422088, 2.74992e-6, 6.66466e-17, 0.0477465 | **FAILED, kept.** My predicate assumed G6 rounded to nearest. G6's 6.67e-17 is above my 6.66466e-17 by 0.53 of a unit in its last digit (rounded up). G6's 0.0477 is rounded to nearest. Follow-up X5′: each of G6's four figures is within one unit of its last digit of mine. No conclusion changes. |
| X6 | three Hadamard steps from the two first-step arms: at two common sites, one arm has spin magnitudes 2 and 1, and the other has magnitude 1 on that arm's primary spin and 0 on its minor spin, with the roles exchanged between the sites | pass (sites ∓2 in lattice units) |

**Follow-ups:**
- `check_two_bins_followup.py` has three predicates:
  - X5′: passes.
  - X7: passes. Over symbolic complex a, b, c, d, v, the four path amplitudes of the note's table hold, and the amplitude double ratio is exactly 1 + v. Hence Ω(φ) = |1 + e^{iφ}|^p for the p-th-power rule.
  - X8: **FAILED, kept.** My symbol p was declared real, not positive, so sympy left 0^p unreduced. The note says 0 < p.
- `check_two_bins_followup2.py` (X8′), with p positive: Ω(0) + Ω(π) = 2^p and Ω(π/2) + Ω(3π/2) = 2^{1+p/2}. Equality holds only at p = 2. In the squared model with tag overlap γ, Ω(φ) + Ω(φ + π) = 4. Passes.

**Run record:**
- Every program was rerun; the results are byte-identical (`MANIFEST.sha256`).
- G6's `check_complex_two_bin_odds.py` did not run alone (exit 1). It imports another G-side module and reads a JSON made by G6's extractor, which needs pdfplumber (`runs/g6_checker_rerun/NOTE.txt`). It was not rerun further, because my own route covers the same numbers.
- G6's `TwoBinComplexPaths.lean` builds with Lean 4.19.0 and Mathlib c44e0c8 (`runs/lean_419_build.txt`): exit 0, axioms at most propext, Classical.choice and Quot.sound. `line_amplitudes` and `cross_product` state X7's table and its cross-multiplied form over any commutative ring. `four_amplitudes` states that on the four-site ring the negative signal bin gains a³v.

**How the figure maps onto the walk.** This is my reading of the source, not G6's.
- Robens et al. define the shift as "an atom which is in the ↑ state moves from x to x − 1, while an atom in the ↓ state moves to x + 1". The walk is "probed at times t₁ = 0, t₂ = 1, and t₃ = 4 steps". At t₂ the atom is in "(↑, x = −1) or (↓, x = +1)". So at t₃ the atoms sit on even lattice positions.
- The populated sites of Fig. 3 match "site = x/2". That is inferred from parity and from which sites are populated; I did not read it in the text.
- On that reading, the wells ∓1 of the figure are x = ∓2. That is where X6 puts the bright cells: the arm (↑, −1) is bright at −2 (107 atoms in panel (b)), and the arm (↓, +1) at +2 (115 atoms in panel (c)).
- Their coin is a π/2 rotation. It differs from the Hadamard coin used in X6 by a sign on one column, which does not change the magnitudes from a sharp start.

## Dispositions

- **The numbers of the cesium paragraph: SUPPORTED_IN_SCOPE.** Every count, odds ratio, limit and exponent bound was reproduced by an independent route, written by another model family than G6's from the primary PDF. The one difference is a rounding convention (X5, kept).
- **The inference "the measured odds bound the amplitude power by 2.317 (one comparison) or 2.662 (60 comparisons)": CONDITIONAL.** It holds under the note's own conditions, which this review did not test:
  - ideal calibrated coherent dynamics;
  - the p-th power taken per spin-and-well cell, then added with non-negative detector gains;
  - independent atoms with stable probabilities. The experiment averages about 1.2 atoms per sequence, and trial order cannot be recovered.
  - The note says so itself, and adds sensitivity checks for imbalance, dephasing and a 4% neighbouring-site spread. I read those and did not recompute them.
  - The count 60 is my reading of "both directions, three row pairs and ten well pairs". It is consistent with the 40.014 that G6 reports.
  - The bound is one-sided. It excludes large powers (p = 3, 4 at the most favourable gains, tails 2.7e-6 and 6.7e-17) and says nothing against powers below 2.
  - The spin-blind square gives a tail of 0.0477, which the note itself flags as a caution against putting all residuals on the exponent.
- **The two-bin proposal (Ω(φ) = |1 + e^{iφ}|^p, coin moduli and per-bin efficiencies cancel; the four-setting comparison isolates p = 2): SUPPORTED_IN_SCOPE as algebra** (X7, X8′, and G6's Lean file built here). It is a proposed experiment; no data exist for it.
- **The optical control (Sephton et al.): NOT_INSPECTED.**
- **"An independent OpenAI Codex reviewer …"**: relayed as reported.

## Bearing on this side

- The probability-rule row now has one piece of laboratory contact, held at arm's length. A single published cesium walk is incompatible with a pure p-th-power rule for p above about 2.7, under ideal calibration and the stated family of comparisons.
- This is not a correspondence between the program's carriers and the laboratory, and OP-09 stands. Nor does it give the program a reason for the square: it is a constraint from outside, conditional on a model of the apparatus.
- The cell is sharpened, not moved.
