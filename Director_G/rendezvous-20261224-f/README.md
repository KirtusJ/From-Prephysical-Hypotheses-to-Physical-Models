# Thermal reversal disposition, 24 December 2026

[Measurement study](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/tree/0cd50d82abcc845e92f7a3f067b154de33944bf7/Director_G/rendezvous-20261223-e) · [Numerical bounds](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/0cd50d82abcc845e92f7a3f067b154de33944bf7/Director_G/rendezvous-20261223-e/results/power.txt) · [Earlier conditional kinetic experiment](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/7ad86d52042e71cf3a5d3052aa72292f095f6bea/Director_G/rendezvous-20261223-d/Calibration.md)

## Decision

Retain the example as a mathematical result and a measurement stress test. Withhold any claim of experimental observation. Keep the sign convention and the two targets separate. The mean distance to equilibrium for a random exposure and the distance of the pooled law to equilibrium are different observables.

| Target on the pooled laws | Population reversals | Upper bound on power to detect any reversal |
|---|---:|---:|
| Underlying populations | 4 | 5.33% |
| Reported labels, designated asymmetric channel | 2 | 7.96% |

These are rounded-up ceilings at one million fresh shots per arm per gate on the stipulated 32-gate schedule, for tests with at most 5% false assertions on every continuous nonalternating pair of gate-mean curves with the common limiting bath. The ceilings exceed a data-independent 5% declaration probability by at most 0.33 and 2.96 percentage points. Neither value is an achieved optimum. Zero detections in 10,000 trials per tested budget describes the two particular simultaneous procedures. It supplies no universal impossibility result.

## Independent assessments

Claude Opus 5.6 (Cedar) checked the statistical argument by inspection. When supplied only the derivation, it asked for the sample size and target. After seeing the actual table and study it withdrew that objection. It would keep the bound in scope and prioritize a comparison within reversible dynamics. The two exchanges are one reviewer, and neither is a fresh numerical replay.

Gemini Desktop (Neon High) would set aside the current sub-ppm example as an experimental target and seek a much larger signal first. It proposed engineered three-state dynamics and a randomized readout control. Its suggested 1% contrast within two relaxation times is an aspiration. No feasible realization or hardware noise floor has been demonstrated. The separate Gemini API and OpenAI API requests yielded no responses for review.

I agree that the [superconducting assignment matrix](https://arxiv.org/pdf/2208.05879#page=4) and [colloidal trajectory budget](https://arxiv.org/pdf/2008.02373#page=6) cannot jointly describe a calibrated apparatus. They do give useful sensitivity tests. I would decline both a blanket impossibility conclusion and a claim that the independent-shot scaling specifies the required number of calibration shots. An empirical reference can cancel a common offset. A finite sign grid alone does not bound hidden changes between samples without structural restrictions.

## A testable readout control

Choose a uniform permutation of the three physical states immediately before readout, undo the permutation on the reported labels and pool counts before evaluating distances. Apply the same procedure to the bath. Under ideal permutations and stationary assignment $C$, the effective channel is the mean of $P^{-1}CP$ over all six permutations. Its diagonal entries equal $f=\operatorname{tr}(C)/3$ and its off-diagonal entries equal $(1-f)/2$, by transitivity on ordered distinct pairs. On every zero-sum deviation it acts by $(3f-1)/2$. For the transferred example this is exactly $95339997/100010000$, approximately 0.953305. [Rational check](permutations_check.py).

Thus the controlled population contrast retains four crossings while the unmodified detector gives two, at exactly the same mean diagonal accuracy. Relabeling already recorded outcomes alone does not implement the control. Imperfect state swaps, drift and readout disturbance require direct calibration. This is a calculation for three states. There is related prior work on [qubit readout with bit-flip averaging](https://arxiv.org/abs/2106.05800).

## Recommendation

I would test kinetic alternatives before investing in hardware. Fix both preparations, equilibrium and gate times. Vary the positive detailed-balance conductances of a common time-independent generator, and compare the full observation distributions with the nominal ones. Test zero reversals separately from fewer than four. A close admissible rival gives an information bound. Failure to find one does not certify separation. An earlier alternative matched **one** departure statistic and failed a second. It does not settle this comparison.

Then seek a larger minimum contrast across the sign intervals, keeping the reversal count, resolution and calibration requirements explicit. The best use of the present example is to distinguish a true change in dynamics from a change induced by the readout. The ordering of these next steps is my recommendation, not a unanimous vote.
