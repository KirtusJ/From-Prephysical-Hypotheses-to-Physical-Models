# Evidence and limits of the three-state comparison

23 December 2026 · Working research record · [Question](Question.md) · [Mathematics](README.md)

## Claim review

The parent Adversarial Claim Review used the Core and Mathematics module. We challenged the intuition that two decaying modes might allow at most one ordering change. A second challenge was to obtain an exact upper bound while allowing coincidences, intervals of equality and nonsmooth distances. We treated a physical laboratory interpretation and historical priority as separate questions.

| Stage | Decision and evidence |
|---|---|
| G1 · Scope | One time-independent reversible chain, three states, common strictly positive equilibrium, two initial populations, total variation. Record positive times only. The [commission](Question.md) precedes the solution. |
| G2 · Construction | Reduce by the common slow exponential, then divide the two rays by the positions of coordinate zeros. Construct positive stochastic evolutions from their modes. |
| G3 · Challenge | Same-ray knots can give a misleading count if both trajectories are counted separately. The convexity proof controls them. A missing outer threshold in a proposed valley-to-peak rule was exposed by taking both shape parameters equal to 0.1 and threshold 1.2. The final rule includes both outer limits. |
| G4 · Stronger tests | Fix the equilibrium and spectrum. Constrain both populations to Gibbs laws. Vary the speed ratio and include equal equilibrium weights. Check a different divergence on the same trajectories. |
| G5 · Validation | Check rational data, kernel calculations and the literature scope separately. Proofs of the general bounds are written mathematical arguments. Finite samples do not certify the universal estimates. |
| G6 · Disposition | Retain the sharp count and the two exact examples. Retain the asymptotic constant as a derived result for further review. The temperature-constrained optimization and the effect of a prescribed minimum spacing are open here. |

## Participation and exposure

OpenAI Codex and Claude Opus 5.6 compared distinct proposals before selecting the three-state question. Claude independently returned four and a symmetric example before seeing the host numbers. Its reply used a row-oriented eigenvector label. The record fixes right modes for column probabilities. Codex derived and tested the examples, the fixed-generator characterization, the arbitrary equilibrium construction and the sharp asymptotic constant. Claude reviewed the threshold rule, the inverse-square order, a tied-weight expansion and the thermal interpretation. These later reviews had access to the corresponding hypotheses.

The Gemini API returned HTTP 402 at selection. Google Gemini Neon via Desktop responded twice. Its first assignment concerned physical realization of given modes, including the finite rate ceiling for fixed modes. For the second it saw the shape conditions and proposed two hotter Gibbs preparations straddling a zero of the slow coefficient. The construction in [Thermal.md](Thermal.md) uses a different, rational instance selected by Codex and tested directly. The broader necessity assertions in the response are not used. The thermal example was found by searching integer powers and choosing a nearby rational fast direction. Published checks start with the fixed candidate and use no fitted floating-point constants.

Seven Claude replies were received and recorded. Two longer requests timed out, one on thermal restrictions and one on the sharp constant. The later targeted review confirms the delicate tied expansion only. Nobody is credited with independently certifying the full sharp constant. The Gemini Desktop questions and replies were observed in the application, separately from the host delivery checks. No guest execution is claimed. Model agreement is insufficient evidence of a proof.

## Alternative constructions

* Claude's symmetric example used $\pi=(1,4,4)/9$, $u=(1,1,-2)$, $v=(1,-2,1)$, $C=63/100$, $k=1$ and $s_0=3$. In increasing reduced time coordinate $s$, the exact roots are $74/163,26/37,37/26,163/74$. At rates 2 and 3 the generator passes. Keeping these modes and law while raising the ratio past 2 makes one edge negative.
* The Gemini Desktop proposal used $\pi=(106,265,88)/459$, $u=(1,-1/5,-4/5)$ and $v=(-9/20,1,-11/20)$. It chose Gibbs powers just below and above a zero $q_*$ of the slow projection, with offsets $-\delta$ and $0.88\delta$. For $t=1-q$ the sign of that projection is the sign of $(5/2)^t-1/5-(4/5)(265/88)^t$. We checked the modes, the positive derivative at zero and the negative value at one. Those yield an interior zero. We retain the perturbation argument as a lead. The finite rational Gibbs proof is independent of its asymptotic estimates.
* The alternative calculation starts solely from the thermal generator and integer Gibbs weights. It checks the initial condition and every coefficient of the forward equation for $T(z)=I+(1-z)(3-z)Q/2+(1-z)^2Q^2/2$. It maximizes over all eight events, and expands the Pearson difference without using the spectral orthogonality simplification. Six permutations share one generator up to labeling. The adverse tests target this certificate only. For example, doubling the rates gives a valid chain with a different time scale, which must fail the specified evolution identity.

## Reproduction

Run the following from this directory with Python 3.10 or later. The checks use the standard library, with explicit errors under optimized Python.

```text
python -IB -O checks/three.py
python -IB -O checks/fixed.py
python -IB -O checks/thermal.py
python -IB -O checks/margin.py
python -IB -O checks/control.py
python -IB -O checks/variants.py
```

* [Three-state script](checks/three.py) checks exact balance, initial laws, eigenvectors and the four linear cells. [Output](results/three.txt).
* [Fixed-law script](checks/fixed.py) checks 186 labeled settings, including six rate choices. The seven underlying weight triples are permuted before relabeling. The 744 checked roots include these repetitions. [Output](results/fixed.txt).
* [Thermal script](checks/thermal.py) constructs the projector and verifies four transverse interior crossings with rational arithmetic. [Output](results/thermal.txt).
* [Margin script](checks/margin.py) checks 33 exact constructions and prints the normalized smallest gap, using floating point for the displayed time attenuation. [Output](results/margin.txt).

* [Alternate calculation](checks/control.py) and [results](results/control.txt) include five expected rejections.
* [Variant tests](checks/variants.py) and [results](results/variants.txt) cover the two original proposals, the invalid threshold and the rate ceiling.

The [integer comparisons](lean/Thermal.lean) use Lean 4.19.0 alone. The [four-piece calculation and minimum inequality](lean/Three.lean) use the same Lean with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Run `lean lean/Thermal.lean` and, from a configured Mathlib checkout, `lake env lean /absolute/path/to/lean/Three.lean`. The axiom readouts are in [the Lean log](results/lean.txt). The results do not formalize Markov dynamics, the global upper bound, or asymptotic optimization.

The [background sources](README.md#interpretation-and-references) concern finite reversible chains, thermal relaxation and finite-time comparisons. The search was targeted and cannot establish novelty. No laboratory result, fundamental ontology or unification claim follows from this exercise.
