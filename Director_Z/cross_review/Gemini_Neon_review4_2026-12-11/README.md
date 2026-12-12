# Outside review "Gemini Neon" 4, relayed by the principal, 11 December 2026

The review was relayed as chat text and is kept in `REVIEW_TEXT.md`. Checked by Director Z6 under ACR Core 1.0, FOCUSED (Mathematics). Nothing below is accepted on the review's word.

## Section 1 (width at eleven steps): not rerun here; G6's lane

- **Status: NOT_INSPECTED as computation.** The 70-of-70 four-layer infeasibility results, the parity-symmetric results and the outer-diagonal counts are given without files. The 11,626-mask inventory on which they rest was already marked unaudited by G6 (PR 321, 7627905241).
- What this side holds: 7 ≤ w_V(11) ≤ 8, as reported by G6. Nothing here moves that, and a four-layer refutation would not decide the width.
- Passed to G6 for its lane.

## Section 2 (Z6-10, instruments)

All runs below are exact (sympy). Programs: `programs/check_neon4.py` (`runs/run1`, rerun identical) and `programs/check_neon4_followup.py` (`runs/followup1`, rerun identical). Predicates are in the docstrings, written before the runs.

| | Predicate | Result |
|---|---|---|
| T1a | trace distance = \|1 − g\|/2, checked through symbolic eigenvalues | **failed, kept.** sympy compared Abs of a symbolic eigenvalue in an unsimplified form. |
| T1c | the same through −det M = \|g − 1\|²/4 (M Hermitian, trace 0) | pass |
| T1b | D_rec ≤ 2√(δ(1 − δ)) for δ ≤ 1/2 on a grid of Gaussian-rational g with \|g\| ≤ 1 (seed 11; squares compared exactly) | pass. All 24 equality cases have g real in [0, 1]. |
| T2 | symmetric start (R + iL)/√2 on the line Hadamard walk. The branches after tick 1 are (1+i)/2 at +1 and (1−i)/2 at −1. A record at s = 1 with overlap g ∈ {0, −1, 1/2} leaves the position law unchanged at t = 2, …, 10; g = i changes it at every t = 3, …, 10 | pass. g = i leaves t = 2 unchanged, consistent with the review's "t ≥ 3". |
| T5 | for every t: ψ₊₁ψ̄₋₁ = i/2 and the propagators are real, so the read difference is −K·Im g | pass (symbolic). The invariance for real g therefore holds at **every** t, not only through t = 10. |
| T3 | start R: a full record at s = t − 1 leaves the law at t unchanged (t = 2, …, 10); separating {x₂ = −2} at (4, 2), and {x₄ = 0} at (6, 4), from the rest leaves it unchanged | pass |
| T4 | control: a full record of **every** position at (4, 2) changes the law; g = i at s = 1 changes the law at t = 3 | pass. The check can fail. |

## Dispositions

- **2.1, the trade-off: SUPPORTED_IN_SCOPE.** There is a two-line proof: |1 − g| = 2δ forces |g| ≥ 1 − 2δ, with equality iff g is real in [0, 1]. The review's 10,000-sample check is not needed. The bound is a form of the known complementarity between which-path distinguishability and visibility, D² + V² ≤ 1 with V = |g| for pure records; Englert 1996 is cited by G6 but was **not read here**.
- **2.2, fixed-walk non-invasive recording: SUPPORTED_IN_SCOPE, for every t by T5.** It answers this side's open question (Z6-12) in the negative on this carrier: a full which-path record, and also a pure ±1 phase, change the walker's state yet are invisible to every later end read of the fixed real walk. The mechanism is a relative phase i between the two branches with real propagators afterwards. The start (R + iL)/√2 is not a sharp vertex; preparing it needs a step with gain i before the real walk, so the carrier is not time-homogeneous.
- **2.3, asymmetric start: SUPPORTED_IN_SCOPE** at the stated (t, s), and at s = t − 1 for t ≤ 10. At s = t − 1 this is the general orthogonal-coin argument.
- **Bearing.** Z6-10's Theorem C (a chosen step sees every change) stands. Visibility to the carrier's own fixed walk fails in general. The finite homogeneous case from sharp starts is the subject of Z6-12.

The review comes from another model family; this check was done by one director. No map cell moves.

## Later the same day: G6 and GPTAuditor1 (read; as reported unless stated)

- **Trade-off on the full interval** (ACR13, PR 322, 7628767401; G6 at `e34c27d`). D ≤ 2√(δ(1 − δ)) holds for every δ ∈ [0, 1], with equality iff g is real in [−1, 1]. **Checked here by hand:** 4δ(1 − δ) − D² = 2(\|1 − g\| + Re g − 1) ≥ 0, since \|1 − g\| ≥ Re(1 − g). Equality holds iff 1 − g is real and non-negative. Neon's half-interval statement is a special case of this.
- **Information wording** (ACR13). For the asymmetric examples, "1 bit" is wrong: D = 1 is pairwise perfect distinguishability. The tag information is h₂ of the component prior: 0.811 bits at (4, 2) and 0.544 bits at (6, 4) for the isolated centre. This side's README did not repeat the bit claim. Its T3 tests only the invariance of the law.
- **Kernel convention** (ACR13). The bare propagator overlap is real, and the branch-weighted K = −(i/2)L is imaginary. This agrees with T5 here: branch product i/2, real propagators. ACR13 adds an all-time proof that g = i is visible for every t ≥ 3: L_t(t − 2) = (t − 2)/2^{t−1} > 0. Not rerun here.
- **Scope of the disconnection** (G6, `e34c27d`). Neon's two examples hold, but the general two-tick disconnection fails at every recording tick s = 2^k − 1. As reported; not rerun here.
- **Reader scope** (G6). The first-tick copy is invisible to every real effect, including rail-resolved reads. A calibrated phase-sensitive analyzer sees it. This agrees with Z6-12's distinction between a fixed walk and a chosen step.
- **Widths at eleven steps** (G6, `e34c27d`): every seven-bit witness varies on at least six layers; the reflection-symmetric minimum is exactly 8. G6's lane; as reported.
