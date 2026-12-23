# Review record and reproduction

[Question and frozen target](Question.md) · [Findings](README.md) · 23 December 2026

## Dispositions

| Claim | Outcome | Material limit |
|---|---|---|
| The specified thermal system has four smooth, strict TV changes | Supported in scope | One column generator, two Gibbs starts, exact probabilities |
| Four measures a universal cooling reversal | Refuted in scope | The Pearson, entropy and Hellinger orderings stay fixed |
| Any one fixed binary instrument can reproduce all four directly by its own TV | Refuted in scope | At most two changes, even with randomized response probabilities |
| Reversals require nonsmooth comparison functions | Refuted in scope | One analytic generator gives at least eight. A smooth flat construction gives infinitely many simple crossings |
| The interval of viable fast directions is narrow | Supported in the specified normalization | The endpoints apply to these Gibbs laws. Varying one rate by an arbitrary percentage is a different experiment |
| There is an optimal universal curvature ratio for this fixed pair of paths | Supported by analysis and a finite rational certificate | The sharp endpoint concerns all generators under a uniform curvature condition. A particular generator violating the condition can still have no reversal |
| These late changes are experimentally detectable | Unresolved | No count model, instrument calibration, time-resolution test or laboratory evidence was supplied |

## Adversarial review

* **G1.** The [commission](Question.md) fixed the prior source, comparison and failure criteria. The principal selected this work directly. Consultations received relayed directions. ACR Core and Mathematics 1.0 were used for the focused review.
* **G2.** Reconstruct conductances and determine a candidate trajectory from its initial value and slope. Verify the differential equation and the Gibbs law. Retain the original claim when varying the readout.
* **G3.** Test for inadmissible rates, signs too close for rounded arithmetic, nontransverse zeros, a possible common ordering for all convex comparisons, and changes hidden by one measured observable. Separate a changed instrument from a change of dynamics.
* **G4.** Check all affine cells with exact fractions. Challenge the four-change interpretation by perturbing only the detector or only the fast direction. Construct analytic and smooth counterexamples while holding the generator fixed. Verify the sharp curvature constant by two integration methods.
* **G5.** The thermal claim survives. The all-measures interpretation fails. The new fixed-detector, direction and curvature results concern this experiment under the specified hypotheses. The infinite comparison needs a curvature flat at equilibrium in the construction given here. The evidence does not establish that all conceivable oscillatory mechanisms require flatness, nor that the designated bounds are experimentally accessible.
* **G6.** The deliverable consists of four linked research notes, frozen input description, runnable checks, their results, and two supporting Lean lemmas. The study is available for external disproof. No priority, empirical validation or formalization of the whole study is claimed.

## Who checked what

OpenAI Codex coordinated the review, reconstructed the fixed experiment, computed the detector and direction intervals, developed the hinge classification and curvature threshold, and wrote and executed the checks. Claude Opus 5.6 supplied six separate replies via Claude Code. Its first response reconstructed the thermal trajectory from the defining data without the earlier sample list. Five later consultations concerned scalar sensors, the smooth construction, the analytic converse, microscopic sensitivity and the revised transversality proof. These later assessments had access to the associated hypotheses. They are analytical critiques, not independent executions of the replay.

Claude identified the energy undershoot, estimated both ends of the direction interval and caught a real gap in a prospective proof. Alternating samples for a merely smooth generator do not establish isolated simple zeros. The final [construction](Construction.md) bounds derivatives on explicit intervals. Claude checked that step assuming the indicated bounds. Its suggestion of smoothing the finite construction by positive convolution is implemented with an explicit algebraic kernel. We have omitted an unsupported extrapolation from eventual sign stability to a global bound on oscillations with a bounded third derivative. Excluding changes sufficiently late does not itself bound the number of changes earlier.

The Gemini API returned HTTP 402. Google Gemini Neon via Desktop received a self-contained mathematical challenge and the defining data. A temporary window failure interrupted readback. We subsequently recovered the mathematical response, including its proposed alternative proof for arbitrarily many analytic crossings. It supplied its own approximate thermal signs and a threshold construction from the extremes, without having been given the curvature result. We checked the signs independently with fractions. See [the alternative construction and correction](Construction.md#independent-checks-and-regularity).

The host calculations count as one implementation family. No isolated guest or independent laboratory replication is claimed.

## Replay

Run these commands from the folder containing this file with Python 3.10 or newer. The recorded run used Python 3.14.7. No additional Python packages are required. The checks raise errors directly so they remain active under optimization. Decimal times are displays, with sign decisions obtained from rational numbers.

```text
python -IB -O checks/readouts.py
python -IB -O checks/sensor.py
python -IB -O checks/direction.py
python -IB -O checks/curves.py
python -IB -O checks/tails.py
python -IB -O checks/analytic.py
```

| Implementation | Tested result |
|---|---|
| [Shared law](checks/law.py) and [readouts](checks/readouts.py) | [Thermal data, four roots, all binary partitions, log-energy enclosures](results/readouts.txt) |
| [Sensor](checks/sensor.py) | [Two detector thresholds and direct examples](results/sensor.txt) |
| [Direction](checks/direction.py) | [Every binding inequality and nearby countercontrols](results/direction.txt) |
| [Convex comparisons](checks/curves.py) | [Affine partition, height signs, quadratic coefficients and threshold](results/curves.txt) |
| [Second-moment check](checks/tails.py) | [Independent integration on the same partition](results/tails.txt) |
| [Analytic generator](checks/analytic.py) | [Nine strict signed margins including smoothing errors](results/analytic.txt) |

The alternate area check obtains scaled likelihood ratios from the rate matrix and its square, maximizes over eight events per law, and uses the integral of each affine hinge from each sign boundary to infinity. It shares the supplied matrix and the time partition. The identity used on each interval is that the tail integral of a positive part is half its square at the lower endpoint. Its role is to challenge the sign and area arithmetic, not independently establish partition completeness.

[Signal.lean](lean/Signal.lean) checks that three ties force identity of two absolute affine signals, and that the given nonnegative Bernstein coefficients with positive final coefficient imply positivity on the half-open interval. In a Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` using Lean 4.19.0, run `lake env lean /absolute/path/to/lean/Signal.lean`. The [axiom readouts](results/lean.txt) cover those lemmas only. The mapping to the dynamics, actual coefficient generation, sensitivity and analysis of smooth functions remain outside Lean.

The numerical witnesses were designed using the stated instance and are not held-out physical predictions. External sources are linked where used in the [thermal discussion](README.md) and [convex order argument](Order.md). The literature review was targeted to definitions and applicable results. It was not a systematic priority or publication-status review.
