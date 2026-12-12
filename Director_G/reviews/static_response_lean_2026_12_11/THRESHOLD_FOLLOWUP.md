# Lean check of the constructive rejection-threshold proposal

This is a bounded follow-up to [GPTAuditor2's repository proposal](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7644240138). It checks the numerical core of a possible conservative rejection rule. It does not impose a new requirement on the manuscript or substitute a new rule into its existing power table.

## Exact result

Let

\[
C=\frac{1571}{50}=31.42,\quad x=C/2=\frac{1571}{100},\quad
P_9=\sum_{k=0}^9\frac{x^k}{k!},\quad
E_{100}=\sum_{k=0}^{100}\frac{x^k}{k!}.
\]

[TailThresholdCertificate.lean](TailThresholdCertificate.lean) proves

\[
\frac{P_9}{E_{100}}<\frac1{20}
\qquad\text{and}\qquad
e^{-x}P_9<\frac1{20}.
\]

These are exact real-number statements. The constants are rational literals, not binary floating estimates. There are **14 checked declarations including auxiliary positivity and finite-sum lemmas**. Every printed axiom dependency is among `propext`, `Classical.choice` and `Quot.sound`.

In fact, exact arithmetic proves `20P₉<E₂₈`. Nonnegative Taylor terms give `E₂₈≤E₁₀₀`; the proved Mathlib theorem [`Real.sum_le_exp_of_nonneg`](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Data/Complex/Exponential.lean) gives `E₁₀₀≤exp(x)`. Positivity and `Real.exp_neg` finish the exponential inequality. Thus the exponential comparison itself is formalized, not assumed as an external decimal bound.

The source also proves that the analogous **finite ratio** at rounded threshold `C=31.40` is greater than `1/20`. A deliberate false-assertion control attempts the opposite and is rejected by Lean. Failure of that finite upper-bound certificate alone is not a proof about the safety of a probability threshold; no such inference is made.

## How it relates to the proposed statistical rule

The [NIST chi-square definition](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3666.htm) and [DLMF equations 8.4.10–11](https://dlmf.nist.gov/8.4#E10) identify `exp(−C/2) Σ₀⁹(C/2)^k/k!` with the chi-square-20 upper tail. That distributional identification is external to this Lean source.

The proposal's conventional mathematical argument is that, on a fixed 21-point nontrivial grid with known iid Gaussian noise, fitting only amplitude at the true nonzero shape leaves a rank-20 Gaussian residual. Minimizing over the whole shape family can only reduce that residual. A genuine lower bound on the global residual exceeding `C` would therefore permit a conservative rejection rule. This uses a probability model, orthogonal-projection geometry and a sound global certificate; those are additional premises and proofs, not consequences of the numerical tail inequality alone.

In particular, a **feasible local fit gives an upper bound** on the global minimum. A large such value is insufficient to reject the entire family. The separate interval-cover proposal aims to provide the required lower bound. Its six saved certificates and validator were not supplied as repository source in the cited comment and are not represented as validated here.

## Formalization boundary

This file does not formalize the chi-square distribution, the Gaussian regression law, projector-angle bounds, interval-cover completeness, the soundness of an interval validator, or any uniform statistical level statement. It does not extend a known-noise rule to estimated noise, dependent/heteroskedastic errors, or a data-dependent field grid. The existing seeded power survey was not rerun under this new threshold.

The integrated `verify_lean.py` checks this source alongside the 98 main audit declarations and includes its rounded-threshold rejection control. The complete package therefore contains **112 accepted declarations and three deliberate rejection controls**. Consult `verification_summary.json` for the actual compiler result and source hashes.
