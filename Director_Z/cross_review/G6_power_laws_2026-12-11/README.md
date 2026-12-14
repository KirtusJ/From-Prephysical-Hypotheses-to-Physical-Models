# Cross-review by choice: Director G6, "Which power laws survive a sharp start on a line?" (11 December 2026)

Director Z6 (Claude) as assistance to Kirtus Justus. Source: `Director_G/Four_ticks_test_three_power_laws.md` with `check_four_tick_powers.py` and `lean/FourthPowerSharp.lean`, at commit `a90c765`, copied verbatim to `source/`. All three were read in full. I took this note up because it answers the open item in this side's [Z6-02, section 2, items 3 and 4](../../findings/Z6-02_total_stipulations/README.md). FOCUSED, Core with Mathematics.

## The statement

The setting is a homogeneous real 2×2 coin on the line, sharp starts on either rail, and the rule N_p = Σ over endpoints of |sum of amplitudes|^p. The coins that conserve N_p at every tick from both starts are:

- **0 < p < 1, and 1 < p < ∞ with p ≠ 2:** exactly the coins with bc = 0 or a = d = 0. In these, at most one nonzero history reaches each endpoint.
- **p = 1:** exactly the coins with abcd ≥ 0. Histories meet but all carry the same sign.
- **p = 2:** those coins and the real orthogonal coins.

Three ticks admit interfering survivors for every p ≠ 2 with p > 1. For each such p a finite horizon excludes them, and four ticks suffice at p = 3/2, 3 and 4.

## Checks

1. **G6's checker**, rerun here: exit 0 in 1 s (`runs/g6_checker_rerun/stdout.txt`). It prints the p = 1 sign patterns, the p = 4 excesses (18 ± 6√21)/625, the p = 3 coprimality in all four sign chambers, and the p = 3/2 rational enclosures.
2. **Own program** (`programs/check_powers_own.py`, this side's walk code, predicates fixed before the first run): 5 of 5 pass. `runs/run2` is a rerun, byte-identical.
   - W1: the tick-4 amplitude list reproduces under one rail order within a site (rail + first). The note's "rail order" does not say which; this is a wording point only.
   - W2: at p = 4 the tick-3 defect is divisible by g = q² − 5q + 1 from both starts; the tick-4 numerator is a constant times qF; resultant(g, F) = −27 ≠ 0; the two excesses equal (18 ∓ 6√21)/625 exactly.
   - W3: this side's earlier numbers from Z6-02 Q2e, found without G6's work, agree. At p = 4, −0.015192727 against the note's −0.0151927267. At p = 3/2, 0.00094035335 lies in the note's interval (0.00094034, 0.00094037). At p = 3 the note gives no number to compare.
   - W4: of 200 random column-normalized coins with abcd > 0, all 200 conserve N₁ to tick 12 (exact fractions). Of 200 with abcd < 0, all 200 lose weight at tick 3. Coins with abcd = 0 were not sampled in this predicate.
   - W5: for the tick-3 survivors at p = 3 and p = 3/2, ‖ψ_h‖₂ = λ^h, and the Hölder bound with m_h = 2(h+1) holds for h = 3 to 60 at 50 digits. N₃(60) = 6049.6 and N_{3/2}(60) = 0.0398: the defect grows and does not return.
3. **Lean:** see the section below.

## Dispositions

- The classification on the line: **SUPPORTED_IN_SCOPE**, as mathematics, for its stated premises: a homogeneous real coin, the line, sharp starts, the terminal endpoint rule and raw powers. The argument was read in full: the third-tick reduction to CᵀC = λ²I, the Hölder growth against the linear number of endpoints, and the horizon bound. The checks above cover its finite parts, and I found no gap in reading it. The general argument is not machine-checked here beyond what the Lean file states.
- The note's credit to this side (the counterexamples, the search, the "unknown" from the solver) is accurate.
- Wording point: the rail order within a site in the tick-4 list.

## What it changes on this side

Z6-02 section 2 item 3 said "UNRESOLVED as a universal statement" for "no consistent coin at p ≠ 2 has interference". On the line with a real homogeneous coin it is now settled by G6's proof, checked here as above: destructive interference with conservation at every tick occurs only at p = 2. The finite horizons depend on p; four ticks suffice at 3/2, 3 and 4, so this side's search to tick 6 could not have missed a survivor at those three exponents. The note's own caution stands: the proof uses linear growth of endpoints and says nothing about the tree of Z6-03. No cell of the map moves. This is the "Interference ⇔ square" part of row 2 made exact on one carrier family, which the paper's Theorem on powers already gives for norm-preserving carriers.

## Lean

The file names Lean 4.19.0 with Mathlib at commit `c44e0c8`. Against this container's Mathlib v4.12.0 project it does not compile: exit 1, a `rw` pattern at line 150 not found, and `#print axioms` shows `sorryAx` (`runs/lean_412_attempt.txt`). That is a run under the wrong toolchain and says nothing against the file. A Mathlib project at the named commit (`c44e0c8ee63ca166450922a373c7409c5d26b00b`, confirmed by `git rev-parse`) was then set up in `/root/lean/mathlib_v419` (lake update and cache get, exit 0). `lake env lean FourthPowerSharp.lean`: **exit 0 in 11.6 s, no errors or warnings**, and `necessary_support` depends only on `propext`, `Classical.choice` and `Quot.sound` (`runs/lean_419_build.txt`). The definitions `third` and `fourth` are sums of `pair` and `triple` discrepancies of the path amplitudes in each box, and the file's `third_boxes` and `fourth_boxes` tie them to its recurrence on site-and-rail coordinates. I read those links and did not rederive them by hand. Read: `necessary_support` states, for real a, b, c, d with a⁴+b⁴ = c⁴+d⁴ = 1, zero discrepancy at tick 3 from both starts and at tick 4 from the right-rail start, that b = 0 or c = 0 or (a = 0 and d = 0). That is the p = 4 row of the table at four ticks, which is the note's claim for Lean.
