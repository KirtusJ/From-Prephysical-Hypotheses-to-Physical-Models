# Dimension and energy coherence for binary decisions with a quantum clock

15 December 2026 UTC · Q16.C · Director Codex

[Manuscript](output/pdf/Q16C%20-%20Dimension%20and%20energy%20coherence%20for%20binary%20decisions%20with%20a%20quantum%20clock.pdf) · [Typesetting source](Timing.tex) · [Assumptions](math/timsetting.tex) · [Limits of inference](math/timlimitations.tex)

A time displacement has unknown magnitude in $[1,R]$. A single quantum system and a fixed binary measurement must identify its sign. The target success probability $(1+D)/2$ applies separately to every allowed positive and negative displacement.

## Costs at fixed bias

Write $L=\log R$ and use nats. The [dimension theorem](math/timbounds.tex) gives order $R^D$ distinct occupied energies. One spectrum of bounded width suffices at each range. For a pure state the minimum entropy of the energy distribution is $DL+O_D(1)$. Mixed preparations reduce the minimum relative entropy of time-translation asymmetry to $DL-(1-D+o(1))\log L$. At fixed multiplicative overhead over minimum dimension this saving stays bounded. The intermediate expression is in [Section 3](math/timbounds.tex).

The lower bounds follow from an [ordered block transform](math/timfilter.tex), an [entropy bound by determinants](math/timentropy.tex) and a [trace exponential estimate](math/timgibbs.tex). The construction uses [random consecutive gaps](math/timangle.tex) to prove existence of [one device](math/timconcentration.tex). The gap distribution is not resampled between measurements.

## What the reference changes

Suppose a measurement commutes with the sum of the two clock Hamiltonians and only the first clock receives the unknown shift. At a guaranteed 75 percent success rate, the results give these comparisons.

| Initial state | Occupied levels on one side | Cost on the other side |
| --- | --- | --- |
| [Independent](math/timproduct.tex) | Order $\sqrt R$ | Order $R$ at optimum |
| [Stationary pure](math/timstationary.tex) | Order $\sqrt R$ | Order $\sqrt R$ is attainable |
| [Stationary separable](math/timseparable.tex) | $R^{1/2+o(1)}$ | $R^{1/2+o(1)}$ is attainable |

For the independent case, [conditional energy spread](math/timspread.tex) and a [finite inequality for sums of independent variables](math/timheat.tex) give a quantitative dimension tradeoff. A [weighted sum over scales](math/timtransfer.tex) controls the loss. For the separable construction we count the [shared labels](math/timlabels.tex) in both dimensions. Its logarithmic factors remain. Matching exponents alone do not certify entanglement. If the unknown shift acts on both sides equally, all these invariant readouts have constant expectation.

## Finite comparison

For $R=256$, a symmetric mixture on [twelve irregularly spaced levels](math/timdisplay.tex) guarantees more than 59.05 percent success. Twelve consecutive equally spaced energies with any input and readout cannot reach 56.73 percent. The [finite reference test](math/timtest.tex) fixes the signal and the measurement rule. Its uniform reference first achieves bias $0.18$ at length 15,104. A reference with sine amplitudes passes at 6,000. Only the first value is a minimum within the stated family.

* [216-bit interval calculation](checks/timing_values.py) and [data](checks/timing_values.json). The continuous bound includes the cells between all 4,081 samples on the positive side.
* [Table and curve comparison](checks/timing_table.py) with 1,282 plotted points and 2,582 single-field comparator tests.
* [Separate C calculation](guest/Q16C_Timing.c), [serial record](guest/logs/Q16C_Timing.serial) and [comparison](guest/check_timing.py). The guest reported 255 groups of minima and checksums over five columns of rounded readings. The sine reference used host intervals only. A guest boot shares the host and these checksums are not collision-proof.
* [Lean build plan](checks/verify_lean.py) and [record](checks/lean.json). The files beginning with Timing cover selected steps. Examples include the [geometric mode identity](lean/TimingModes.lean), [block Schur bound](lean/TimingSchur.lean), [scalar determinant estimates](lean/TimingRank.lean), [weighted overlap](lean/TimingOverlap.lean), [sine amplitudes](lean/TimingSine.lean) and [interpolation](lean/TimingInterpolation.lean). They do not verify all of the analysis. [Build and replay instructions](README.md).

## Physical application

In the [cylindrical model](math/timranges.tex) two intervals of a field energy label separated by a gap reduce to a sign comparison. The [apparatus prescription](Drives.md), boundary time and access to the readout are hypotheses. Including both clocks under the same energy conversion does not supply the required one-sided shift. No derivation of the apparatus, experiment or claim of unification follows.
