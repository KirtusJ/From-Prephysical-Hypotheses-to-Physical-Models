# Which dephasing steps suppress the W5 detector signal?

Retain the five-step balanced W5 model and add a specified channel after each shift and register write. With probability q_t dephase completely in the chosen walker observable, otherwise apply the identity. The channel acts trivially on the register. The rates are fixed across histories. Consider two choices of observable: site, or the joint site and rail. This is an extension of the B5 givens. The use of partial dephasing after a step follows an established walk model; the distinction between these particular projectors is an explicit stipulation here. [Broome et al., Eq. 2](https://arxiv.org/pdf/1002.4923)

A history-pair cross term acquires a factor 1−q_t precisely when its two members occupy different measured sectors after tick t. In all four interfering W5 pairs, the two paths agree through tick two, separate at tick three, return to the same site on opposite rails at tick four, and share their final vertex at tick five. It follows that all four residuals in Proposition 11 retain their signs and are multiplied by

| Dephased observable | Remaining fraction of the ideal signal |
|---|---|
| Site | (1−q₃) |
| Site and rail | (1−q₃)(1−q₄) |

The balanced position marginal stays binomial under both channels because the positive and negative residuals at each affected vertex acquire the same factor. Complete site dephasing immediately after tick four leaves the joint signal intact. Complete site-and-rail dephasing at that same time removes it. Full dephasing at tick three removes it for either choice. At zero cosine contrast the original signal already vanishes, so that setting cannot distinguish the two channels.

A standard-library density-matrix replay compares all 28 final cells against these formulas across 64 combinations of phase, rate schedule and measured observable. Run `python w5_dephasing.py`. The numerical replay and path-pair derivation concern the stipulated channels. Identifying either channel in an apparatus requires calibration of which degrees of freedom its environment resolves.
