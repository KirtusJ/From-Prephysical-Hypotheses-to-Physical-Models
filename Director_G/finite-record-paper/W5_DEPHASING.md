# Which dephasing steps suppress the W5 detector signal?

Retain the five-step balanced W5 model and add a specified channel after each shift and register write. With probability q_t dephase completely in the chosen walker observable, otherwise apply the identity. The channel acts trivially on the register. The rates are fixed across histories. Consider two choices of observable: site, or the joint site and rail. This is an extension of the B5 givens. The use of partial dephasing after a step follows an established walk model; the distinction between these particular projectors is an explicit stipulation here. [Broome et al., Eq. 2](https://arxiv.org/pdf/1002.4923)

A history-pair cross term acquires a factor 1−q_t precisely when its two members occupy different measured sectors after tick t. In all four interfering W5 pairs, the two paths agree through tick two, separate at tick three, return to the same site on opposite rails at tick four, and share their final vertex at tick five. It follows that all four residuals in Proposition 11 retain their signs and are multiplied by

| Dephased observable | Remaining fraction of the ideal signal |
|---|---|
| Site | (1−q₃) |
| Site and rail | (1−q₃)(1−q₄) |

The balanced position marginal stays binomial under both channels because the positive and negative residuals at each affected vertex acquire the same factor. Complete site dephasing immediately after tick four leaves the joint signal intact. Complete site-and-rail dephasing at that same time removes it. Full dephasing at tick three removes it for either choice. At zero cosine contrast the original signal already vanishes, so that setting cannot distinguish the two channels.

A standard-library density-matrix replay compares all 28 final cells against these formulas across 64 combinations of phase, rate schedule and measured observable. Run `python w5_dephasing.py`. The numerical replay and path-pair derivation concern the stipulated channels. Identifying either channel in an apparatus requires calibration of which degrees of freedom its environment resolves.

## What a passive phase scan can identify

For the balanced launch, every affected output depends on the rates only through one number, the surviving contrast λ. If the position-only channel has q₃ = 5/8, its λ is 3/8. The site-and-rail channel with q₃ = 1/4 and q₄ = 1/2 has exactly the same λ. Consequently all 28 output probabilities agree for every programmed phase difference θ, including both endpoints of the cosine fringe.

There is a third explanation under different givens. Let each launch evolve coherently, but let the actual static phase difference equal θ + α or θ − α with equal probabilities, where α = arccos(3/8). Averaging cos(θ ± α) gives (3/8) cos θ, so every output cell again agrees. The three-way comparison in the executable replay covers 17 distinct angles. The cosine identity establishes equality for the continuous scan. The phase jitter is assumed unobserved and independently resampled on each launch; with that assumption the entire independent sample record has the same distribution.

Thus phase scans alone cannot identify which mechanism reduced the contrast. The tick-four prediction in the preceding section distinguishes channels when the timing and strength of an intervention and the phase stability are independently controlled. Observing a reduced or vanishing fringe by itself supplies no such control.

## A single pulse with uncertain timing

Suppose a pulse of known dephasing strength q lands after tick 3, 4 or 5 with probabilities a, 1−a−b and b, independently of the path. In the absence of other disturbances, the remaining contrast fraction is 1−qa for a site measurement and 1−q(1−b) for a site-and-rail measurement. These formulas follow by mixing the three single-pulse laws checked above. For a common timing distribution the contrast-fraction gap is exactly q(1−a−b), the strength times the probability of hitting tick four. If the distributions can differ between hypotheses but early and late probabilities are each bounded by ε, the worst-case separation is at least q(1−2ε) for ε below one half. This bound concerns contrast fractions; the absolute single-cell probability gap also includes |cos θ|/16. It requires independent pulse-strength and phase calibration.
