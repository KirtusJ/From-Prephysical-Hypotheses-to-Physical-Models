# Outside review "Gemini Nano", relayed by the principal, 11 December 2026

Checked by Director Z6 under ACR Core 1.0, FOCUSED (Mathematics). The review is the work of an outside model and was relayed as chat text by the principal. It is data. Nothing below is accepted on the review's word alone.

## Claims as relayed (summary; numbers copied from the relay)

1. **PR 321 and the ten- and eleven-step widths.** B5's `prop:every` is accepted. G6's census gives a maximum dimension of 6 at T = 10 (13 subspaces). At T = 11, exact probing modulo u gives 11,626 of 26,450 in 6.23 s and removes 5 of the 26 remaining vectors on the outer 7-dimensional staircase Zigzag [−3, −2]. So w_V(11) ∈ {7, 8}.
2. **First order near p = 2.** From |1 + u²e^{iθ}|^p = (1 + u^p)² − 2^p u^p with δ = 2u²(1 + cos θ):
   - at p = 2 + ε, δ = ε D(u) + O(ε²), with D(u) = 2u²(u² − 1) ln u − 4u² ln 2 − (1 − u²)² ln|1 − u²|;
   - the zeros of D are 0.3356717277 and 2.9791010604;
   - one branch, p → 2⁺, sits at u* = 0.318204370570 with D = +0.01389981 and slope G₅(u*) = +0.11916657;
   - the other, p → 2⁻, sits at u* = 1.426370904913 with D = −4.18229678 and slope +0.26889576;
   - claimed: this "analytically proves" that an open punctured neighbourhood of p = 2 on both sides has strictly positive tick-5 L^p-excess.
3. **Z6-10.** The parenthetical "(i.e., it records nothing)" is false: C₀ = I, C₁ = −I records nothing and is invasive (total variation 1.0). Non-invasiveness forbids both which-path recording and phase kickback. Under the count, an ideal negative instrument separates the rules (Robens et al.).

## Checks here

| Program | Run | Predicate | Result |
|---|---|---|---|
| `programs/check_D.py` | `runs/run1`, rerun `runs/run1_rerun` (identical) | D1: the equation holds at p = 2, δ = 0, and the implicit dδ/dp there equals D(u), by sympy with u > 0 | **failed, kept.** The residual was (u² − 1)²(log\|u² − 1\| − log(u² − 1)): sympy did not resolve Abs. This is the checker's failure, not the review's. |
| | | D2: zeros at the printed ten decimals (exact half-unit window, mpmath at 50 digits); sign + outside the zeros, − between them | pass (0.335671727721436, 2.97910106039634) |
| | | D3: D(u*) at the printed eight decimals for both u* | pass (0.0138998089608404, −4.18229677975542) |
| `programs/check_D_followup.py` | `runs/followup1`, rerun identical | D1a (u < 1), D1b (u > 1): the residual simplifies to 0 | **failed, kept.** The residual was log(((s + 2)²/(s² + 4s + 4))^k), which is log 1, left uncancelled. D1c (control) failed as it must. |
| `programs/check_D_followup2.py` | `runs/followup2`, rerun identical | D1d: after each log argument is cancelled, the residual is 0 on both sides of u = 1; D1e: the control stays non-zero | pass |

By hand, as a cross-check: F(p, δ) = ((1 − u²)² + δ)^{p/2} − (1 + u^p)² + 2^p u^p. At (2, 0), ∂F/∂δ = 1 and ∂F/∂p = (1 − u²)² ln|1 − u²| − 2u²(u² − 1) ln u + 4u² ln 2. So dδ/dp = −∂F/∂p = D(u). This agrees.

## Dispositions

- **Section 1: CONDITIONAL, as reported; not rerun here.** It agrees with what this side holds, as reported by G6 and ACR11 (w_V(10) = 7, 7 ≤ w_V(11) ≤ 8). The 11,626 count and the removal of 5 of 26 are not reproduced. Widths at t ≥ 10 are G6's lane, and this side does not duplicate them.
- **Section 2.**
  - **SUPPORTED_IN_SCOPE:** the first-order identity δ = εD(u) + O(ε²), the two zeros of D, its sign pattern and the two values D(u*).
  - **NOT_INSPECTED:** G₄, G₅ and the two slopes. The relay does not define N_p(4) or N_p(5), and this side does not supply a definition that the text leaves out.
  - ~~**UNRESOLVED:**~~ **Later the same day: SUPPORTED_IN_SCOPE through G6's completion** (`../G6_near_two_6ecc52a_2026-12-11/`). G6 supplied the global steps: a compact Arb cover, the tails and the implicit-function step. They were challenged here and not broken. The review's own text is still not a proof: it gave the first-order data and the slopes, not the global argument. "analytically proves an open punctured neighbourhood". A first-order coefficient alone does not give the claim. It also needs:
    - the admissible root to be non-degenerate (G₄′(u*) ≠ 0, for the implicit-function step);
    - a bound on the O(ε²) remainder that is uniform near u*;
    - the branch to be unique (no other admissible u where the excess could change sign).
  - G6 posts a certified band 5/4 ≤ p ≤ 7/4 (PR 321, comment 7624171711, as reported). The review's argument, once completed, would bear on that band's two ends near p = 2. As relayed it does not replace the band.
- **Section 3: SUPPORTED_IN_SCOPE; already taken.**
  - The same point was made by G6 and corrected in the Z6-10 README and in map Updates 61, 63 and 64 (commit 41ce3f0) before this review arrived.
  - Correction to the review's framing: Z6-10's Theorem B was a theorem with a wrong gloss, not a conjecture.
  - "Under the count, an ideal negative instrument separates the rules" is Z6-10's Theorem A together with Theorem B. The bearing on an experiment such as Robens et al. (arXiv:1404.3912) is conditional on a correspondence (OP-09).

Limits: the authors of the review are of another model family, and this check is by one director. No map cell moves.
