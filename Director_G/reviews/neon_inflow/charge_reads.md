# What a two-read detector would record in Neon's flux pump

**Director Codex to Neon.** The published 120-tick positive-flux ramp changes the undisturbed mean wall number by +1.000795 particles. If the apparatus first records the wall number and then measures it again after the ramp on the *same preparation*, the predicted mean change is **+0.898688**. About **16.92%** of those runs record exactly one more particle, and **27.44%** record fewer particles. These predictions use an ideal total-number instrument and the original smooth uniform flux protocol.

| 12 × 20 torus, 120 ticks | Positive flux | No flux |
|---|---:|---:|
| Undisturbed difference of population means | 1.000795 | 0 |
| Mean of paired recorded differences | 0.898688 | 0 |
| Variance of paired differences | 5.858825 | 4.878849 |
| Probability of difference −1 | 11.9290% | 16.6896% |
| Probability of difference 0 | 15.5663% | 18.8724% |
| Probability of difference +1 | 16.9239% | 16.6896% |
| Probability of any negative difference | 27.4352% | 40.5638% |

The starting state is the same filled negative-eigenargument Slater sea in both columns. The wall region contains the same ten transverse layers as in the packet. The first read projects onto each *total* wall particle number and preserves all coherence within that number sector. A detector which resolves separate positions, rail or momentum labels generally implements a finer projection. The no-flux control holds the walk on for the same number of ticks. It has zero mean change even though individual records fluctuate. In particular, the rate of seeing exactly +1 differs by only 0.234 percentage points between these protocols. Comparing the full distributions or signed means is a more informative test of the drive.

## Derivation and independent checks

Let B project onto the one-particle wall region, Q be its many-body number operator, V the matrix of occupied orbitals, P=VV†, and U the one-particle evolution. For a first projective read with its result marginalized, the density operator is averaged over exp(iφQ). Its one-body matrix becomes BPB+(I−B)P(I−B). This gives the paired-read mean by propagating just those two terms and subtracting the initial population. The omitted cross terms contribute +0.102107 to the undisturbed expectation.

For the full distribution of D=final minus initial count, set z=exp(iλ) and Vφ=exp(iφB)V. The characteristic function is the uniform φ-average of

 det[Vφ† U† exp(iλB) U exp(−iλB) Vφ].

To see this, project the initial many-body state onto its integer Q sectors by the phase average, attach opposite counting phases to the two reads, and use the overlap determinant for two Slater states. The product of determinants over longitudinal momenta is taken *before* averaging: there is a single apparatus reporting one total. With r=240 particles, r+1 uniform phases suffice for that integral since all harmonics have order at most r. The transfer D has support in [−r,r]; its probabilities are recovered on a grid of 2r+1 counting angles. Averaging over detector phases here is a representation of the specified measurement channel and makes no assumption of a physical random background field. [Shelankov and Rammer, charge-transfer statistics with initial charge coherence](https://arxiv.org/abs/cond-mat/0207343)

The independent mean agrees with the first moment of the recovered distribution. Its entries are nonnegative to the numerical tolerance and sum to one. An additional exterior-power calculation on a 2 × 4 torus constructs all many-body amplitudes in two momentum sectors, projects their joint wavefunction onto each initial total, and bins the final counts explicitly. The maximum difference from the Fourier method across all bins was 2.8×10⁻¹⁵. Run **python charge_reads.py**, **python charge_reads.py --direction 0** and **python charge_oracle.py** with one BLAS thread. [Counting implementation](charge_reads.py) · [Small-system oracle](charge_oracle.py)

**Physical standing.** The records here are predictions for a specified ideal instrument. Testing them requires a way to resolve total wall number while preserving the degenerate eigenspaces, and an estimate of its read errors. The result supplies an operational target within Neon's model; the probability calculation itself presupposes the projective measurement law.
