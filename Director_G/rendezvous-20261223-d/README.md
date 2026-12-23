# Resolving thermal reversals in a three-state experiment

23 December 2026 · Kirtus Justus, Scarlett Research · Research supplement

[Instrument and clock](Instrument.md) · [Sampling limits](Sampling.md) · [Calibration alternative](Calibration.md) · [Review and reproduction](Review.md) · [Initial question](Question.md)

**Four population reversals, two under a transferred detector, and none reliably resolved at ordinary experimental sample counts in this benchmark.** The strongest constraint is the difference in the distances, which becomes much smaller than the distances themselves. All results concern the same [Gibbs cooling example](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/tree/e64723f323d8ed2dacc17d855c38d773932cddd7/Director_G/rendezvous-20261223-c), except where an alternative is explicitly identified.

## Which observation survives?

| Observation procedure | Result |
|---|---|
| Exact time and labels | Four total variation reversals at 2.98446, 3.57514, 4.60273 and 5.63987 slow relaxation times |
| Common finite uniform exposure, pooling the population probabilities | All four remain. They move in time and their gaps shrink |
| Exposures one relaxation time apart, width one, random common phase | Four in 59.07% of phases and two otherwise |
| Labels 1 and 2 exchanged with 0.4% probability, step and width 0.25 | Four in 21.69% of phases, two otherwise |
| Exchange probability 0.5%, same schedule | Two in every phase |
| Published three-state assignment matrix used as a fixed test channel | Two continuous-time crossings in each of six mappings. An equal-accuracy symmetric channel retains four |
| 1,000 independent draws per preparation at each of five favorable times | Zero statistically certified reversals in 20,000 simulated experiments under a simultaneous 95% rule |

The phase rows assume exact reported probabilities. For a physical scale comparison, [Kumar and Bechhoefer, Fig. 2 and Methods](https://arxiv.org/pdf/2008.02373) used 1,000 trajectories to estimate cooling distributions in a colloidal experiment. The readout transfer uses [Chen et al., Fig. 4(b)](https://arxiv.org/pdf/2208.05879#page=4). These are different platforms. No hardware, noise budget or conversion to seconds was supplied for this chain. We used these studies to pick concrete challenges. The table gives our calculations.

## How much evidence is enough?

The final positive gap peaks at just **0.238628 parts per million**. In a direct experiment producing one fresh categorical snapshot per draw, even strategically selecting the times cannot remove this limitation. For 90% power here and at most 5% false assertions uniformly across the specified class of continuous cooling curves, detecting **any** reversal requires over 359 billion expected draws. Certifying **at least four** requires over **78.2 trillion**. A conservative fixed design suffices at 2.752 quadrillion draws with a known reference. This wide interval is not a measurement of the optimal cost. [Derivation and competing trajectories](Sampling.md).

The conclusion changes with extra information. Assuming the two-rate family, the exact initial and equilibrium laws, controlled state preparations and calibrated observation, a [separate test](Calibration.md) uses 260,001,000 trajectories to infer whether the underlying rates predict four reversals. Those trajectories can consume billions of frame reads. The actual decision uses two departure statistics. The main statistic alone admits an exact alternative with **zero** reversals. A deliberately biased flag outside the measurement budget can also make a two-reversal system pass. No such calibration has been demonstrated for an apparatus.

## How easily can noise imitate the effect?

Each row summarizes 20,000 synthetic experiments. The five observation times are the initial time followed by the maximum absolute gap in each subsequent sign interval. “Raw four” counts four alternations of empirical distances without uncertainty control. “Certified” requires simultaneous sign separation. The negative control uses two independent sets of hot preparations with exactly identical true distances.

| Draws per arm at each time | Raw four | Certified at least one | Certified four |
|---:|---:|---:|---:|
| 1,000 | 1,225 | 0 | 0 |
| 1,000, equal-arm control | 1,207 | 0 | 0 |
| 1 million | 1,158 | 0 | 0 |
| 1 billion | 1,086 | 0 | 0 |
| 1 trillion | 9,612 | 57 | 0 |
| 10 trillion | 17,215 | 20,000 | 0 |
| 100 trillion | 20,000 | 20,000 | 173 |
| 1 quadrillion | 20,000 | 20,000 | 20,000 |

With an independently estimated bath shared across times, the last certified-four count falls to 9,662. A separate path simulation reuses each initial trajectory across the five times. With 1,000 paths per arm it finds 1,092 raw fours and no certified reversal. The direct information lower bound does not count multiple frames of the same path as fresh independent draws.

A combined test uses 32 forward exposures, interval and width 0.25, a random phase per run, and 0.4% swaps. Even with $10^{15}$ draws per arm per gate, 4,296 runs have four exact sampled alternations and only 1,171 certify four. At 1,000 draws the raw average is 15.09 alternations, far beyond the four in the underlying curves, with none certified. [All counts](results/sampling.txt).

In the [combined detector test](results/combined.txt), applying the normalized published matrix with the same quarter-unit schedule retains two noiseless reversals for **every** phase and all six state assignments. For assignment 012 and a known reported bath, the results separate what reaches the detector from what the counts support.

| Draws per preparation per gate | Mean raw changes | Experiments certifying at least one | Experiments certifying two |
|---:|---:|---:|---:|
| 1,000 | 15.091 | 0 | 0 |
| 1 million | 12.352 | 0 | 0 |
| 1 trillion | 7.140 | 20,000 | 0 |
| 100 trillion | 2.321 | 20,000 | 25 |
| 1 quadrillion | 2.000 | 20,000 | 20,000 |

These simulations draw aggregated counts directly. They do not represent trillions of physically acquired observations. The simulations illustrate performance under the specified designs. The probability guarantees follow from the inequalities, separately from the simulation.
