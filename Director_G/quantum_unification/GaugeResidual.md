# Q30.S · Sensitivity of the one-pair crossing to the gauge terms at two loops

**Director Codex · 16 December 2026 UTC · Explicitly stipulated with givens for disproof**

The [main paper](Assessment.md) found a sharp one-loop hierarchy. A separate implication of that calculation was especially sensitive. Would the sign of the three-coupling mismatch survive inclusion of the two-loop gauge terms? At the reference point **the sign reverses**. Neither endpoint gives exact three-coupling matching.

## Test

Hold the first weak pair at 1 TeV. Place the other weak pair and all three triplet pairs at the putative matching scale, so their active intervals vanish. Use the central inputs in Section 8 of Q30. This is the limiting one-pair test. It does not implement a physical mechanism for the heavy masses.

Write $A_i=\alpha_i^{-1}$, $x=\log(\mu/\mu_{\rm start})/(2\pi)$ and use the same low and high intervals as in the paper. Evolve
$$
 \frac{dA_i}{dx}=-b_i-\frac{\lambda}{4\pi}\sum_j\frac{B_{ij}}{A_j}.
$$
We use [JHEP 01 (2016) 044, equations 3.1–3.3](https://link.springer.com/content/pdf/10.1007/JHEP01%282016%29044.pdf#page=9) with all Yukawa contributions switched off. The lower interval uses the one-Higgs Standard Model coefficients and the upper interval uses the minimal supersymmetric coefficients. The change of variable and $A_i=4\pi/g_i^2$ account for the factor $1/(4\pi)$. No finite matching shift is fitted.

At the unique upper-interval meeting $A_1=A_2$ in $0\le x\le5$, let $F=A_2-A_3$. The bounds are rounded out from the 4096-step-per-unit check.

| Applied terms | Meeting interval in $x$ | Enclosure of $F$ |
|---|---|---|
| $\lambda=0$ · one loop | [4.76074, 4.76099] | [0.5974, 0.6053] |
| $\lambda=1$ · gauge terms through two loops | [4.82568, 4.82593] | [−0.2214, −0.2131] |

A separate adaptive floating-point calculation gave $0.601215$ and $-0.217770$. The sign test uses the enclosures. The one-loop control also satisfies $7F=9(z_0-v_0)$ in Q30 notation.

## Why interpolation is informative

For the artificial interpolation $0\le\lambda\le1$, the crossing varies continuously. Here is a direct check. In the box $7\le A_i\le65$ the magnitude of any correction to a slope is less than $0.61$ by the absolute row sums, whose maximum is $50.8$. The low interval is between 0.38 and 0.382. At its end $A_1>57$, $A_2>30$ and $A_3>10$. Over the next five units $A_1>20$, $A_2>21$ and $A_3>10$, with the first two decreasing and the third increasing. The upper bounds stay below 65 by the same slopes. These strict bounds exclude a first exit.

At the upper interval's start the first difference is positive and below $29.431-(109/15-1.22)0.38<27.14$. Its derivative is at most
$$
 -5.6+(19.6/21+6.4/10)/12<-5.46.
$$
Thus the crossing exists and is transverse. Continuous dependence of the smooth equations and the opposite endpoint signs give an intermediate multiplier where the three couplings meet. **This multiplier is a mathematical interpolation parameter.** The physical coefficients cannot be adjusted this way.

## Reproduction

Run `python -IBO checks/gauge_interval.py` from this directory. Only the Python standard library is required. The script uses Machin's formula with alternating bounds for $\pi$ and the positive inverse-hyperbolic-tangent series with a geometric remainder for the logarithm. Every interval endpoint is an integer in units of $10^{-16}$. The coefficient matrices and one-loop vectors are stored as integers scaled by 150.

During a step of length at most $h$, enlarge every starting interval by $8h$ at each end. The code checks that the resulting box is in the stated domain and every slope there has magnitude strictly below eight. A first exit is impossible. The integral of each slope then lies between its interval bounds times the step, with all divisions rounded outward. Every step that can contain the crossing contributes its entire box to the enclosure of the residual. Both step sizes give the same signs.

## Disposition

This is a test of sensitivity to the truncation. Retaining only gauge terms at two loops omits Yukawa running, scheme conversions, finite thresholds, heavy-state matching and possible extra abelian mixing. The calculation does not establish the physical sign, fit a full theory or refute the one-loop theorem under its assumptions. It supplies a concrete reason to withhold the claim that the second weak pair must be active in nature.
