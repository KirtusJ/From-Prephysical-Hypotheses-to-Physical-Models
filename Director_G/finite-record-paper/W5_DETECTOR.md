# A finite-sample readout for the five-step walk

Optional operational consequence for Kirtus Justus's finite-record paper. The calculation compares two specified distributions: the ideal W5 Born law and the stochastic path comparator with the same launch and record writes. It assumes independent launches and counts every launch, including outcomes outside the four interfering cells. It gives predictions for a calibrated readout; no hardware data were supplied.

## The observation

Use the two-bit realization in the [construction](two_bits.tex). Here u marks the mixed prefixes LR and RL, and v distinguishes them when u=1. For each final site x, rail a and memory pair (u,v), record one of the following labels. The names bright and dark refer to the zero-phase setting.

| Label | Required outcome | Classical probability | Quantum probability |
|---|---|---:|---:|
| Bright | u=1 and either (x,a,v)=(+1,+,1) or (−1,−,0) | 1/8 | (1+C)/8 |
| Dark | u=1 and either (x,a,v)=(+1,+,0) or (−1,−,1) | 1/8 | (1−C)/8 |
| Other | All other outcomes | 3/4 | 3/4 |

Here C=cos[V(+1)−V(−1)]. Within each interfering pair the quantum-to-classical likelihood ratio is 1+C or 1−C by the two-path calculation. Within a singleton the ratio is one. These relations also hold as probability identities for cells of zero mass. The two classical masses in each of the bright and dark categories are p/8 and (1−p)/8, where p is the probability of the first right step. Thus the displayed distribution is independent of p. In particular, the balanced launch can give identical position histograms under both laws while retaining this distinction in memory.

For a fixed shared launch p the three labels retain the entire likelihood ratio. For independent runs at fixed C, its value is (1+C) raised to the number of bright outcomes times (1−C) raised to the number of dark outcomes. This proves the sufficiency statement for the two specified hypotheses directly. If only the bit v and position x are available, their signed differences still separate the four affected cells by sign. This simpler readout preserves the one-launch total-variation distance |C|/8, though it can mix affected and unaffected cells with different likelihood ratios.

## Two predeclared decision rules

**Ideal zero phase.** Declare the stochastic comparator if any dark outcome appears and the quantum model otherwise. The errors under the quantum and classical models are respectively zero and (7/8)^N. Thus 23 independent launches suffice for both errors to be at most 5% under these assumptions; 22 fail for this rule. With equal priors the same rule minimizes average error: any dark outcome excludes the ideal quantum model, and in its absence the likelihood ratio is at least one. The average error is (7/8)^N/2. This ideal test loses its zero-error property under readout faults.

**A stated calibration envelope.** Suppose C≥0.9 and the probability that the recorded dark/not-dark flag differs from its ideal value is at most 0.01 per launch under either hypothesis. This bound must include any handling of lost outcomes; discarding unregistered launches changes the experiment. Then the dark probability is at least 23/200 under the classical model and at most 9/400 under the quantum model. Use 77 independent launches and declare the stochastic comparator if at least five dark outcomes are recorded. The respective error bounds are

* classical: Pr[Bin(77,23/200) ≤ 4] = 0.04984735 (rounded);
* quantum: Pr[Bin(77,9/400) ≥ 5] = 0.03002244 (rounded).

Monotonicity in each Bernoulli probability gives the same bounds for independent, nonidentically distributed launches satisfying the envelope. Enumerating the exact binomial tails shows that 77 is the first qualifying sample size among deterministic integer thresholds on the dark count using these worst-case bounds. Other decision rules can use bright outcomes as well. Common-mode detector errors, unmodeled changes to the quantum dynamics and the adequacy of the two chosen hypotheses require separate evidence. At C=0 the two ideal joint distributions coincide and no number of these launches separates them.

The [executable check](readout_test.py) propagates the two-bit joint state and stochastic weights separately and checks every joint cell for six launch choices and five phase settings. Threshold and sample-size comparisons use integer or rational arithmetic.
