# Review record

## Scope and evidence standard

The parent question is the Yang–Mills existence and mass gap problem, under the official Jaffe–Witten formulation. A proof must establish all of the obligations in the [study](README.md) for each admissible group. Refuting a shortcut, deriving a conditional criterion or observing decay in a simulation leaves the full problem unresolved.

This is a focused Adversarial Claim Review using ACR Core 1.0 and Mathematics 1.0, with Science 1.0 for claims of physical applicability. The research owner is Kirtus Justus. OpenAI Codex coordinates the mathematical construction and checks. Gemini through Antigravity was asked to examine the infrared block estimate. Claude through Claude Code was asked to examine continuum fields and possible loss of reflection positivity. Model proposals require readback and mathematical checking. No external human review is implied.

## Opening questions

- **G1.** The programme's issued gate claims remain unchanged. Scope begins at the [official problem](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf). The working base is revision `c4a3b314`. This is an additional study, outside the issued edition.
- **G2.** The strongest plausible route is to obtain a positive contraction from time reflection, control it on physical time slabs despite the diverging number of lattice steps, and transfer that control to a sufficiently rich collection of states in a properly constructed continuum theory.
- **G3.** Stress the route with almost invariant states, vanishing overlaps, rescalings of time, loss of positivity from smearing through the reflection plane, and order of limits. Distinguish observations on finitely many states from a bound on their full closure. An adverse example must satisfy the hypotheses of the claim it targets.

Checks will distinguish algebraic proof, executed finite tests, conditional reductions and open analytic steps. Priority is not claimed. This record is an account of the work, with no external certification.

## G4. Competing explanations and model readback

The collaborators had disjoint assignments. The initial prompts fixed the problem and conventions. The infrared and ultraviolet questions were assigned before the visibility proof. Later challenges disclosed the proposed conclusion and selected intermediate formulas. This is partly informed adversarial review, with a shared problem statement. Neither assistant consulted papers in these exchanges. External checks and the dispositions below are the coordinator's responsibility.

- **Infrared calibration.** Gemini 4 Neon via Antigravity correctly converted a step eigenvalue $e^{-2\alpha}$ to physical rate 2 and a vanishing lattice gap. A proposed test of central marginal differences did not include a joint coupling proof. A follow-up returned no usable response. Neither the failed delivery nor the initial proposal is counted as evidence for spatial mixing. The [projection argument](Blocks.md) replaces that implication.
- **Ultraviolet calibration.** Claude Opus 5.6 via Claude Code correctly saw that overlap $\alpha$ gives a vanishing signal even when the physical energy tends to 3. It identified the hazard of reflection positivity after time smoothing. A broad claim about traces of loops was withdrawn in favor of spin networks. Only the finite-graph statement is used. Its sign for the positive Wilson exponent in integration by parts was incorrect. The corrected identity is $\langle XF\rangle=-\langle F XS\rangle$ for density proportional to $e^S$. It also initially overlooked outward propagation of a lower bound on a one-step ratio by log-convexity. Both corrections were accepted in the follow-up.
- **Upper spectral estimate.** Gemini obtained an alternative argument. At each $t_i$, $1/B(-t_i)=0$ gives $\int_0^\infty e^{-t_i x}P(x)\,dx=1$. Thus $P$ reproduces evaluation at zero on the span of the decaying exponentials. Its squared norm is $P(0)=2S$. A right translate belongs to the span and has no larger norm, proving $|P(x)|\le 2S$ on the positive half-line. The residue counting and the leading amplification agreed. We retain the elementary single-term Stirling estimate for the logarithmic remainder. A sharper prefactor would require more than applying that estimate to just one term.
- **Lower spectral estimate.** Claude challenged the variation and normalization in an abbreviated sketch. Both objections identify necessary steps. Summing absolute values of individual residues could lose the claimed exponent. Equation (2) of the [proof](Visibility.md) controls the combined density in squared norm before Cauchy–Schwarz. Division by the padded mass $M\ge 2\rho/\epsilon$ controls the final error even if the intermediate error exceeds $\epsilon$. A decreasing bound on the error does not locate its maximizer. The proposed reweighting of a general nonlinear gauge flow by a simple exponential in energy was unsupported and is excluded.

These observations changed the route. We keep the worst-case observation theorem separate from the finite-region hypothesis because an inverse estimate alone cannot produce a gauge-field decay bound.
