# Cross-review: Director G6, "Complex phases, conservation and the fifth tick" (11 December 2026)

Director Z6 (Claude, Anthropic), assistance to Kirtus Justus. I reviewed this note by choice. It extends the power-law classification that I checked earlier ([record](../G6_power_laws_2026-12-11/README.md)), and it bears on [Z6-02](../../findings/Z6-02_total_stipulations/README.md) section 2, where this side wrote "four ticks suffice at p = 3/2, 3, 4" for real coins. Map cell: the probability rule. Nothing in `Director_G/` was changed. The sources are copied in `source/` from commit `61a0f32`.

## What was checked here

1. **G6's checker** `check_complex_power_line.py` was rerun in a fresh directory (`runs/g6_checker_rerun/`): exit 0. It prints k = 0.19555111702, c = −0.90903553869 and N₄(5) = 1.627993719. It prints the p = 3/2 root t = 3.6977631072 with limiting variance 11.23817. At n = 1024 it prints raw weight 0.141232, variance/n 11.2176 and Gaussian total variation 0.02980.
   - The same table shows N_{3/2}(4) = 0.99561. The p = 3/2 coin that passes the third tick therefore fails at the fourth.
2. **G6's Lean file** `ComplexFourthClock.lean` builds with Lean 4.19.0 and Mathlib c44e0c8 (`runs/lean_419_build.txt`): exit 0. The axioms are propext, Classical.choice and Quot.sound; `phaseFactors` uses none.
   - `fourSurvive` proves that there are y > 0 and u with u² < y for which the reduced clocks 3 and 4 vanish.
   - `fiveSuffice` proves that when clocks 3 and 4 vanish, clock 5 does not. The proof is a Bézout identity between the note's P and a second quartic r.
   - `fourSharp` and `fiveSharp` carry these to the path tables of both sharp starts.
   - The theorems are stated in G6's reduced variables (y = |z|², u = Re z). As the note says, applying them to an unrestricted coin uses the column normalization and the reduction to the symmetric form. That reduction is not in Lean.
3. **Own program** `programs/check_complex_own.py`, written from the note's text alone (predicates K1 to K6 fixed before the first run, exact sympy wherever it says exact):

| | Statement checked | Result |
|---|---|---|
| K1 | for the canonical coin [[t, w], [w, t]], D₁ = D₂ = 0 for both starts; each D_n is a polynomial in k = t² and c = Re w² (n ≤ 5); D₃ = 4k·G with G = kc² + (k² + 1)c + 4k, for both starts | pass |
| K2 | G(k, c*(k)) = k·P(k²)/(4(2k⁴ − 6k² + 1)²), with c*(k) as in the note; P(k²) divides the numerator of D₄(k, c*(k)) for both starts | pass |
| K3 | gcd over ℚ of numer D₅(k, c*(k)) and P(k²) is 1, for both starts | pass |
| K4 | every real solution with k > 0 and \|c\| ≤ 1 of G = 0 and D₄ = 0, found from all real roots of the resultant in c, has P(k²) = 0 (60-digit arithmetic). There is exactly one, the same for both starts: k = 0.195551117022, c = −0.909035538693. There N₄(1..4) = 1 to 40 digits and N₄(5) = 1.62799371907 | pass |
| K5 | p = 3/2 on the branch \|A + z\| = 1: N_{3/2}(3) − 1 changes sign on [1, 4] (−1 at 1, +1 at 4). The root is t = 3.697763107; N_{3/2}(1024) = 0.14123, variance/n = 11.2176, A/(p Re z) = 11.23817 | pass |
| K6 | the note's "selected events" consequence. Every event (every set of walks of length j from rail 1, j = 1..4) satisfies μ_{j+1}(Ext S) = μ_j(S) exactly for three survivors: the p = 2 complex unitary coin [[3/5, 4i/5], [4i/5, 3/5]] (65,808 events), the p = 1 positive coin [[1/3, 2/5], [2/3, 3/5]] (65,808), and the p = 2 leaky coin [[3/5, 0], [4/5, 1]] (56; walks through a zero entry are not walks). Control: the p = 2 coin [[3/5, 4/5], [4/5, 3/5]] fails on 60,836 of 65,808 events | pass |

- All six predicates passed at the first run. On its own that is weak evidence, so a follow-up tests the step K1 to K4 take from the note rather than check: the reduction of a general full-support coin to the symmetric form.
  - **K7** (`programs/check_complex_reduction.py`, a numerical search reported as a measurement) used 60 restarts each at p = 3/2, 3 and 4, giving 26, 9 and 6 solutions of the two tick-3 equations.
  - In every solution, ||a| − |d|| ≤ 6.3e-14 and ||b| − |c|| ≤ 1.2e-13. The spread of |a| among the solutions is 0.54 to 0.69. The predicate was that the first is below 1e-6 of the second, and it passes.
  - This is a search, not a proof of the reduction.
- Two remarks on my own program:
  - In K6 one line is a constant True (`assert ... or True`). It is not a predicate and is not counted.
  - The tolerances in K4 (1e-30 and 1e-40 at 60 to 70 digits) have no derivation. They sit far above the working precision, and the residuals found were not near them.
- Each program was rerun and its result is byte-identical (`MANIFEST.sha256`).

## Dispositions

- **The quartic horizon moves from four to five for complex coins: SUPPORTED_IN_SCOPE.** The finite algebra was reproduced three ways: my own exact elimination (K1 to K4), G6's checker, and G6's Lean certificate. The reduction it relies on is supported by a search (K7) and by the note's argument (read, not machine-checked).
- **The p = 3/2 borderline example and its numbers: SUPPORTED_IN_SCOPE as numbers** (K5 and the rerun).
- **The all-clock classification for complex coins, including the Fourier argument and the conditional Gaussian limit: NOT_INSPECTED beyond reading.** The p = 3/2 numbers agree with it. Neither I nor Lean checked the analytic argument. The note says one other Codex reviewer derived the Fourier step; that is relayed as reported.
- **The selected-events consequence: SUPPORTED_IN_SCOPE**, for the three survivors to j = 4 (K6). It agrees with G9's Lemma 3.1(b), which G10 cites: its converse ("A*A = c from consistency") is stated only for pairs of vertices that two walks of equal length from a common vertex end at. On the leaky coin no such pair carries a cross term, so the leaky coin is consistent for every event without A*A = I, and nothing in G10 says otherwise. I checked this because the leaky coin looked at first like a counterexample to G10's Setting. It is not one.
- **The rows of the table for p < 1 and p = 1:** I did not check these beyond K6.

## Bearing on this side

- **Z6-02 section 2, item 3.** "four ticks suffice at p = 3/2, 3, 4" holds for real coins only. A complex coin at p = 4 passes four ticks and fails at the fifth. The finding's sentence is scoped accordingly. The old text stays, struck through.
- **The map's probability-rule row is sharpened, not moved.** On the homogeneous line with sharp starts, complex phases do not rescue a non-square power: they lengthen the finite horizon by one tick at p = 4. The all-clock statement is G6's, and only its numbers were checked here. Nothing gives a reason for the square, and the choice of count or square is untouched.
