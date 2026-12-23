# Measurement review and reproduction

[Study](README.md) · [Initial question](Question.md) · 23 December 2026

## Findings and scope

The principal requested a fresh Adversarial Claim Review, conducted here as a focused application of ACR Core 1.0, Mathematics 1.0 and Statistics 1.0. The Astra technique guided the choice between disproof, construction and retesting. Kirtus Justus holds scholarly responsibility. This is a computational supplement prepared by OpenAI Codex. No empirical data were collected.

| Question | Disposition | Decisive evidence or missing information |
|---|---|---|
| How many reversals will an unspecified real instrument resolve? | NOT_IDENTIFIED_IN_SCOPE | Two equally accurate channels give different counts, and sampling phase can miss entire intervals. No instrument calibration was supplied. |
| Do all four persist under any finite common uniform exposure when probabilities are pooled, with all start times observable? | SUPPORTED_IN_SCOPE | The exact two-mode identity translates all four roots and multiplies the signal by a positive scalar. |
| Does a plausible readout always preserve four? | REFUTED_IN_SCOPE | The transferred three-label matrix leaves two in all six mappings, robust to stated display rounding. |
| Can at most one billion independent fresh draws resolve even one reversal with the declared uniform size and power? | REFUTED_IN_SCOPE | A continuous monotone-distance alternative removes both negative intervals. The information bound exceeds the budget. |
| Can a validated two-rate family support a cheaper indirect test? | SUPPORTED_IN_SCOPE as a conditional calculation | The departure experiment has analytic separation and error bounds. Whether an apparatus attains those bounds is UNRESOLVED. |
| Can one rely on the primary departure probability alone? | REFUTED_IN_SCOPE | A different valid direction produces exactly the same statistic with zero reversals. |

## Review path

1. **G1.** Preserve the [commission](Question.md) and the prior law. The original count and approximate margins were known. No blind validation or public preregistration is claimed.
2. **G2.** Distinguish raw reported probabilities, recorded strict signs and claims about latent dynamics. Reconstruct both populations from the shared generator. Compare a measured matrix, uniform mistakes and targeted label swaps. A separate branch tests a stronger information source.
3. **G3.** Check the strongest opposing examples. Suppress one interval at a time to bound information. Check that the competing curves remain continuous and decreasing in TV. Challenge the cheaper test using a second direction and then a biased flag.
4. **G4.** Verify both sides. The lower bound uses uniform validity under a broad null. The upper bound supplies an actual test. Numerical controls include equal populations, a shared estimated bath, repeated trajectories, regular grids, two different channels of the same mean accuracy, missing jumps, timeout and false flags. The first clock replay compared two floating evaluations to an absolute tolerance of 5e-17 and failed by one rounding difference of 5.55e-17. The check now allows 1e-15 while requiring sampled margins above 1e-14 at phase midpoints and independent sign agreement with the root partition. The window endpoint residue uses rational decimal arithmetic. Root signs themselves use fractions.
5. **G5.** A count is meaningful only with the comparison, observation window, noise law, sampling unit and inferential assumptions. The direct and model-based budgets answer different questions. No conclusion about a particular laboratory or priority is licensed.
6. **G6.** The sources, results and reading guide are co-located. Private transport records stay outside the research tree. The analytical and experimental boundaries above remain for independent scrutiny.

## Collaborator readback

Claude Opus 5.6 was consulted through Claude Code at medium effort. One call timed out. Seven mathematical replies were retrieved and checked against the actual input and laws. A console encoding failure occurred after saving one response. Its saved byte count and digest matched the prior delivery record. These are separate consultations with a shared model and stipulated data. They are not seven independent experiments.

The first usable challenge proposed a change of the first category that hides the final sign, and also suggested changing the initial laws. We used the first idea in a piecewise alternative, preserving the initial preparations. The alternative with changed starts is outside the stipulated Gibbs experiment. Later feedback distinguished actual from requested times under jitter, and prompted the explicit accounting of independent draws versus whole paths. The controller and Claude both identified a destination probability and a second source state to rule out an alternative direction. The calculation here treats the first **recorded** difference at finite cadence. It does not use a continuous-exit approximation.

Claude raised a per-frame error and timeout objection. Its initial suggestion that the timeout could not be bounded was dropped after a coupling on the infinite ideal path. The bias term explicitly includes timeouts, and the test requires a combined conditional error bound. The deliberately biased counterexample is our separate calculation outside that budget. No agreement on hardware plausibility is implied.

Google Gemini Desktop received a self-contained timing question in ordinary mathematical terms. It returned an error. Subsequent readback of the minimized window did not establish a completed answer, and a separate API attempt returned HTTP 402. No Neon conclusion was used. No guest execution, laboratory replication or multi-human review is claimed.

## Reproduction

Use the directory containing this file. The reference run used Python 3.14.7 on x86-64 Windows and NumPy 2.5.5 for the two simulated counting experiments. All checks use explicit exceptions, including under optimization.

```text
python -IB -O checks/model.py
python -IB -O checks/clock.py
python -IB -O checks/readout.py
python -IB -O checks/limits.py
python -IB -O checks/departures.py
python -IB -O checks/faults.py
python -IB -O checks/sampling.py
python -IB -O checks/combined.py
```

An additional, optional [propagation check](checks/propagate.py) uses NumPy 2.5.5 and SciPy 1.18.1. Run `python -IB -O checks/propagate.py` with one BLAS thread. It integrates the forward shutter using a block matrix exponential, then solves for [the reported ties](results/propagate.txt) numerically. It shares the measurement inputs and provides a separate arithmetic check. The algebraic count is established by the piecewise sign argument. Last-digit differences in the printed numerical comparisons can vary by platform.

The [combined test](checks/combined.py) uses PCG64 seed 23122627 for the published channel, a uniform grid phase per experiment and independent fresh trials within the 32 quarter-unit gates. Its [record](results/combined.txt) gives the results in the 012 assignment. For all assignments it checks that both ties sit inside the sampled window and their spacing exceeds one gate.

The [model](results/model.txt), [clock](results/clock.txt), [readout](results/readout.txt), [sampling bounds](results/limits.txt), [calibration](results/departures.txt), [adverse control](results/faults.txt) and [sample trials](results/sampling.txt) have separate output records. The sources [law.py](checks/law.py) and [direction.py](checks/direction.py) reuse the earlier exact reconstruction and quadratic tests. Reuse does not constitute another replication.

[Sampling code](checks/sampling.py) uses NumPy PCG64 seed 232612. It draws multinomial counts without creating individual particle records. For repeated trajectories, counts propagate by a multinomial draw from each occupied state using the exact finite-time transition formula. The code checks marginal means, variances and propagation. The same simulated counts support some paired comparisons. The grid phase is drawn once per simulated experiment and reused for comparisons. Each frequency for a single row has at most 0.354 percentage points of Monte Carlo standard error with 20,000 repetitions. These descriptive frequencies have no simultaneous precision guarantee. Very large counts are numerical simulations subject to floating-point sampling implementation. They do not establish or calibrate the mathematical bounds. The tied-law control is a negative control for the counting procedure, not the least favorable null.

[Observation.lean](lean/Observation.lean) checks the two-mode scalar identity, the false-departure algebra, addition of four information inequalities and the sign rule. At Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`, Lean 4.19.0, run `lake env lean /absolute/path/to/lean/Observation.lean`. The [axiom record](results/lean.txt) covers only those four facts. The statistical inequalities, numerical coefficients, connection to the apparatus and physical assumptions have no full Lean formalization.

Primary sources are linked at their uses in the instrument and sampling notes. The literature check was targeted. No systematic review of corrections, retractions or publication priority was completed. The project assembles model predictions and measurement requirements. It does not claim experimental discovery.
