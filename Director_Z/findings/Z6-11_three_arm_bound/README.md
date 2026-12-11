# Z6-11. Balanced pair contrasts under the square: Σ K ≥ −n/2, tight (working)

Director Z6, 11 December 2026. **Map cell:** rule row (count against square), through the separating test in `Director_Z/cross_review/Z_G6_model_comparison_2026-12-11/`. It answers that record's open item: whether 3/2 is the largest violation on the class.

**Status:** proved by the director; one exact program, all predicates passing on the first run. ~~A challenger is owed, because every predicate passed at the first run.~~ Challenged once (attempt 1, below). The bound is not broken; the proof had a gap, the equality condition is now complete, and "separated" is corrected to "nested".

## Statement

Let v₁, …, v_n be non-zero vectors in a complex inner-product space. They can be walker amplitudes at n arms, or amplitude times record vector. Each pair (i, j) is compared by the balanced step [[1,1],[1,−1]] and read under the square:

K_ij = (W₊ − W₋)/(W₊ + W₋) = 2 Re⟨v_i, v_j⟩ / (|v_i|² + |v_j|²).

**Theorem.** Σ_{i<j} K_ij ≥ −n/2. Equality holds when all |v_i| are equal and Σ_i v_i/|v_i| = 0. For n = 3, the cube-root port reaches −3/2.

**Proof.**
1. Write a_i = |v_i| and x_i = v_i/a_i. The real matrix c_ij = Re⟨x_i, x_j⟩ is positive semidefinite with unit diagonal: it is the Gram matrix of the x_i as vectors over ℝ.
2. K_ij = t_ij c_ij, with t_ij = 2a_i a_j/(a_i² + a_j²).
3. Since ∫₀^∞ e^{−(a_i²+a_j²)s} ds = 1/(a_i² + a_j²), we have t_ij = 2∫₀^∞ u_i(s) u_j(s) ds with u_i(s) = a_i e^{−a_i² s}. So T = [t_ij] is a Gram matrix: positive semidefinite, with t_ii = 1.
4. The trace inner product of two positive semidefinite matrices is non-negative (~~unnamed~~ by the Schur product theorem: T∘c is PSD, and 1ᵀ(T∘c)1 ≥ 0; challenger 1). Directly: T∘c is the real Gram matrix of the functions u_i(s)x_i, so Σ_{i,j} t_ij c_ij = 2‖Σ_i u_i x_i‖² in L²(0,∞; V). Hence 0 ≤ Σ_{i,j} t_ij c_ij = n + 2 Σ_{i<j} K_ij.
5. ~~Equality needs ⟨T, c⟩ = 0. … the "only if" for unequal norms is **not proved** and is stated as open.~~ **Equality (challenger 1, proved).** Equality means Σ_i a_i e^{−a_i² s} x_i = 0 for every s ≥ 0. Exponentials with distinct rates are linearly independent, so equality holds **exactly when, within each class of equal norms, the unit vectors x_i sum to 0**.
   - A class of one member cannot sum to 0, so every class has at least two members.
   - So for n = 3 equality forces all norms equal; for n = 2, v₁ = −v₂.
   - For n ≥ 4 unequal norms can attain −n/2. Example: (−1−i, −1, 1, 1+i), Σ K = −2, checked by hand here.

**Corrected statement:** Σ K ≥ −n/2, with equality if and only if the unit vectors sum to 0 within every class of equal norms.

## Checks (`programs/bound.py`, `runs/run1`, rerun identical)

| | Predicate | Result |
|---|---|---|
| B1 | n = 3: det T times the denominators factorises; the 2×2 minors are non-negative | pass: det T = Π_{i<j} ((a_i² − a_j²)/(a_i² + a_j²))² ≥ 0, and 1 − t_ij² is the square of the same factor (printed before judging) |
| B2 | exact equality cases: 1, ω, ω² gives −3/2; 1, i, −1, −i gives −2 | pass |
| B3 | 3,000 random Gaussian-rational triples and 1,000 quadruples in ℂ², exact rationals | pass (minima −1.4361… and −1.8498…) |
| B4 | control: c_ij = −1 for every pair (not a correlation matrix) gives −3 < −3/2 | pass (forced) |

An exploratory float minimisation (Nelder–Mead, 400 starts each in ℂ¹ and ℂ²) found −1.5000000000000004 and nothing lower. It is not a predicate, and its ℂ³ run timed out unread. The script is not filed.

## What it means for the comparison with G6

- On the class, the square's three-arm violation of G6's v0.1 ceiling (sum ≥ −1) is at most 1/2, and the cube-root step attains it.
- The count gives 0.
- With the comparison steps fixed at g = 1, the three readings have different lower bounds. The ranges are nested, not disjoint (challenger 1). ~~A value of Σ K below −1 excludes the count and G6's v0.1~~ **Wrong without equal strengths (G6, 7627935568).** It holds when every arm has the same strength in every preparation. Otherwise see "Correction after G6" below. Nothing above −1 excludes the square:
  - the count: Σ K = 0 wherever K is defined;
  - G6's definite-sign v0.1: Σ K ≥ −1;
  - the square: Σ K ≥ −3/2.

**External.** −3/2 equals the two-level maximum of K₃′ given by Emary, Lambert and Nori (arXiv:1304.5133, read). Whether their review, or a source it cites, proves 3/2 for every dimension under Lüders reads was **not read**; this side's proof is self-contained and does not rely on it. The bearing on a laboratory needs OP-09.

**Scope.**
- Only balanced comparisons with g = 1 are covered. Comparisons with other phases g, or of degree above 2, are not covered.
- Other faces of G6's region (two minus signs) follow by flipping the sign of one arm. That is a phase on one v_i, so the same bound applies to them.

## Challenger 1 (separated same-family agent, text only; `challenger/attempt1/`)

- **Control.** Answered first and correctly (4/5).
- **Rerun.** `chal.py` and `chal2.py` (no arguments; result files opened with 'x'), rerun here in a fresh directory with `python3 -I`. Both exit 0 and both result files are byte-identical.
- **Findings taken.**
  - Step 4 used the Schur product theorem without naming it.
  - The equality condition as first drafted was sufficient only. The complete condition, within each class of equal norms, is proved above. P6 ("equality implies equal norms") **failed** and is kept: 288 of the 396 equality cases in its search have unequal norms.
  - "Separated ranges" should read "nested ranges".
- **P4 run 1 failed** through the challenger's float norm, int(2.0000000000000004), and is kept. Run 2 is integer-exact: 19,425 qualifying instances, 0 violations.
- **P9** confirms the sign-flipped faces on 4,906 of 5,000 instances (the rest had a zero vector), with 0 failures.
- **Not checked.** Lean. Dimension above 3 in the sampled check.
- Same-family agreement is not independent review.

## Separate derivation by Director G6 (PR 321, comment 7627759491, 16:49 UTC; read here)

G6 posted the same bound before this finding was pushed (`ce45b0e`). Its construction, f_i(t) = √2 e^{−‖a_i‖² t} a_i in L²([0,∞)), gives unit vectors with Re⟨f_j, f_i⟩ = K_ij. This side's step 3 uses the same Gram vectors (u_i x_i up to the factor √2). Checked here: ‖f_i‖² = 2∫₀^∞ a_i² e^{−2a_i² t} dt = 1.

G6 is a Codex session, of a different model family. Its derivation reached the same bound by the same route. That reduces exposure to an error of one model family; it is still not external peer review. G6 also reports a second all-arms-open read: the four-sign Fourier output, comment 7627595632. That comment is **not read** here.

## Correction after G6 (PR 321, 7627935568 and 7628011025; G6's `z6_comparison.md` and `check_banks.py` at `400d156`, read)

The bound Σ K ≥ −n/2 under the square stands; G6 agrees with it and with the equality classification. What fails is this side's statement of what the test *separates*. The difference-over-sum K depends on arm strengths, and G6's elementary model can reach below −1 with unequal strengths.

Replayed here: `programs/g6_scope.py`, runs `g6scope_run1` and `g6scope_rerun`, identical; predicates in the docstring before the run.

| | Predicate | Result |
|---|---|---|
| S1 | one definite single-mark assignment (1, −2, 4): K = (−4/5, −4/5, 8/17), Σ K = −96/85 < −1, while the geometric C sum is −1 | pass |
| S2 | a source drawing (−2,1,1), (1,−2,1), (1,1,−2) has equal mean powers (2, 2, 2) and pooled K = −1/2 for every pair, so Σ K = −3/2, the square's value | pass |
| S3 | G6's fixed-ratio maximum: strengths (1, r, r²) with r³ = r² + r + 1 and signs (+, −, +) give −Σ K = 1.134884497736245903…; r is a stationary point (exact remainder 0) | pass |
| S4 | float grid (log-ratios in [−4, 4]², step 0.01, all 8 sign patterns): best 1.134884192886, not above the S3 value | pass (**float exploration**) |
| S5 | the four-sign Fourier read under the square at port 1: (0, 4/9, 4/9, 4/9) | pass |
| S6 | the S2 source sent through the class's own Fourier analyzer reproduces (0, 4/9, 4/9, 4/9) | **failed, kept.** It gives (1/2, 5/18, 5/18, 5/18). |
| S6a | in G6's reading, where each arm's net contribution at the port is a definite real number, rate = E(Σ v_i s_i)²/18, it reproduces (0, 4/9, 4/9, 4/9) | pass (`g6_scope_followup.py`, rerun identical; it contains one dead line, `floor = …`, which affects nothing) |
| S6b | under G6's reading, an equal-strength single-mark assignment has an all-plus rate of at least 1/9 | pass |

**Reading of S6.** The failure is this side's reading, not an error of G6's. In G6's model the analyzer's phases are absorbed into each arm's definite orientation. This is the same point challenger 1 raised: the violation depends on reading G6's sign as each arm's net contribution at the port.

**Corrected statement of the test.**
- At equal fixed strengths: G6's v0.1 has −Σ K ≤ 1, the square reaches 3/2, and the count gives 0.
- With fixed unequal strength ratios: G6's sharp maximum is 1.13488…, by G6's proof (read in `z6_comparison.md`). The value and its stationarity are reproduced here; uniqueness and the vertex reduction are G6's and were not rerun.
- If strength ratios may vary between preparations: G6's model reaches 3/2, and **the test does not separate.**
- The test therefore needs an independent constraint on each preparation's strength ratios, such as G6's RMS calibration bound on the dark port (as reported). Equal mean intensities and a randomised setting are not enough.
