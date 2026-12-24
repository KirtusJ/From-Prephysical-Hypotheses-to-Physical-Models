# Detector calibration and the observability of thermal reversals

[Mathematical analysis](Notes.md) · [Finite-sample results](results/calibration.txt) · [Power limits](results/power.txt) · [Earlier measurement study](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/tree/7ad86d52042e71cf3a5d3052aa72292f095f6bea/Director_G/rendezvous-20261223-d)

**At the three finite sampling budgets below, neither of two simultaneous procedures resolved even one reversal in 10,000 simulated experiments per budget.** Four remain in the underlying gate means. Two remain in the reported labels of the selected detector. The distinction is between the population observable and what a noisy experiment can support.

This is a simulation of a particular three-state cooling example. A reversal is a change in which of two preparations is closer to equilibrium in total variation (TV). Every trial uses 32 consecutive time gates a quarter of a slow relaxation time wide, with a uniform random initial phase within one step. Each gate averages probabilities before computing TV. Each shot reads a fresh preparation. No conversion to seconds or claim about an actual device follows.

## Finite measurements

The main procedure estimates the assignment matrix using 50,000 shots per prepared state, then corrects both arms relative to one independently measured bath histogram shared across gates. With n draws per arm per gate and n extra bath draws the cost is 65n + 150,000. The same calibration, hot and warm data also support a paired comparison against the theoretical bath. The latter needs no empirical bath shots. Neither procedure is given the exact cooling curves for its decisions.

| Shots n | Mean raw switches, matched | Exactly four raw switches | All 32 signs right | Trials certifying any reversal |
|---:|---:|---:|---:|---:|
| 1,000 | 15.2327 | 0 | 0 | 0 |
| 50,000 | 13.6019 | 2 | 0 | 0 |
| 1,000,000 | 12.2406 | 4 | 0 | 0 |
| Exact arm and bath means, same finite calibration | 4.0000 | 10,000 | 7,445 | 10,000 |

Counts in the last three columns are out of 10,000. A raw switch uses only the estimated sign. A certified switch requires opposite signs after removing gates whose simultaneous 95% intervals include zero. The final row isolates calibration error. With exact arm means but a theoretical bath subtracted **after inversion**, just 2 of the same 10,000 trials had four raw switches. Measuring the bath through the same detector cancels an offset. It does not eliminate sampling error. At 50,000 calibration shots even the exact-mean matched row never certified all four with either bound. The more sensitive Bernstein variant certified at least two in every such trial. At five million calibration shots and exact means this variant certified four in all 10,000. These idealized controls separate the sources of failure.

The result extends beyond a conservative confidence band. At one million shots per arm per gate, the **power of any direct 5% test of at least one reversal is below 5.33% for the underlying gate means**, or below 7.96% when the estimand is the reported-label curve for the designated assignment. This follows by comparing with continuous alternatives having no reversal. It requires uniform false-positive control over that broad family. It does not address fitting a known kinetic law. [Proof and scope](Notes.md) · [Power calculations](results/power.txt).

## Experimental grounding

- [Kumar and Bechhoefer, Fig. 2](https://arxiv.org/pdf/2008.02373#page=6) estimated cooling distributions from 1,000 trajectories. This motivates the small budget only. Reusing a trajectory differs from taking fresh draws at every gate.
- [Chen et al., Fig. 4(b)](https://arxiv.org/pdf/2208.05879#page=4) supply the printed three-state assignment percentages. The [50,000 repetitions per state for Fig. 4(a)](https://arxiv.org/pdf/2208.05879#page=5) motivate our calibration scale. Combining them is a stress test across settings. The two experiments involve different platforms.
- [Maciejewski, Zimborás and Oszmaniec](https://arxiv.org/pdf/1907.08518#page=7) discuss statistical limitations of inverse correction. Here the common measured bath and theoretical bath are compared on the same arm samples.

## Adversarial review

The fresh question was whether finite detector calibration or the method of combining exposures invalidates a count. The numerical tests were exploratory. There was no laboratory run or independent formal proof.

- Claude Code (Cedar) supplied a common-offset counterexample, challenged the simultaneous coverage argument and reviewed what a single-time lower bound can establish. I instantiated the counterexample on the actual tail, checked it rationally and derived the power bounds. The single-time ambiguity changes the sign with identical arm counts. A measured bath can distinguish the two worlds. [Witness](results/gates.txt).
- An earlier Gemini Desktop (Neon) reply suggested a two-impulse counterexample. Independent exact calculation with a rational decay factor yields six scalar-gap crossings versus four pooled-law crossings. The fresh Gemini API request failed with HTTP 402. No new Gemini audit is credited.
- The two confidence procedures were compared separately. Raw switches can proliferate under noise. Even a correct total can put some signs in the wrong places. Neither zero detections here nor the two reversals in reported labels would establish a universal rule for other observables or other thermal systems.

## Replay

Python 3.14.7 and NumPy 2.5.5 were used. The simulation and spectral regression use NumPy. From this directory run each script and compare stdout with the corresponding text file under [results](results/calibration.txt). A zero budget in the simulation record denotes exact probabilities. The very large finite budgets are numerical controls. The last five histogram entries count trials reporting zero through four certified reversals in the alternate analysis. The final number counts trials with any true contrast outside its interval.

```sh
python -IB -O checks/model.py
python -IB -O checks/readout.py
python -IB -O checks/gates.py
python -IB -O checks/power.py
python -IB -O checks/calibration.py
python -IB -O checks/spectral.py
```

The [model](checks/model.py), [generator](checks/law.py) and [assignment checks](checks/readout.py) are carried over unchanged. New calculations cover [two exposures and the alias](checks/gates.py), [direct power](checks/power.py) and [matched calibration](checks/calibration.py). A [second numerical route](checks/spectral.py) integrates the generator by reversible diagonalization, uses the half-sum definition of TV and constructs the competing gate means on 4,096 phases. Both [numerical divergence maxima](results/spectral.txt) fall below the analytic bounds. The phase grid tests the calculation without proving the continuous claim. The random seed is fixed. Identical pseudo-random output across arbitrary library versions is not assumed.
