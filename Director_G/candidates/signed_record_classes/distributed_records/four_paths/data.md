# What the four-output marker measurements calibrate

Zhao et al. prepared each of four tetrahedral single-photon polarization states and its orthogonal counterpart, then measured all eight preparations with the same four-outcome analyzer. Beam displacers and polarization rotations implemented a quantum walk whose output positions labelled the analyzer outcomes. Triggering on one photon from a down-converted pair prepared the other. Coincidences accumulated at approximately 40,000 per minute. The two interferometers in the SIC setup had visibility above 0.993. Each table row was normalized over coincidences at positions 0, 2, 4 and 6. The paper reports normalized counting rates and their uncertainties. Per-setting numbers of launches, heralds and no-click events are unavailable in these tables. [Published experiment](https://doi.org/10.1103/PhysRevA.91.042101) · [Open manuscript, Fig. 3 and Tables IV–VII](https://arxiv.org/pdf/1501.05096#page=6)

| Tag at input | Position 0 | Position 2 | Position 4 | Position 6 |
|---|---:|---:|---:|---:|
| 1 | .1662(19) | .1654(19) | .1934(20) | .4749(26) |
| 2 | .1585(18) | .1571(18) | .5220(27) | .1625(20) |
| 3 | .5015(26) | .1676(19) | .1695(19) | .1614(19) |
| 4 | .1885(20) | .4843(25) | .1623(19) | .1649(19) |
| Orthogonal to 1 | .3341(24) | .3367(25) | .3289(24) | .0003(01) |
| Orthogonal to 2 | .3182(23) | .3283(24) | .0051(04) | .3485(24) |
| Orthogonal to 3 | .0040(03) | .3209(24) | .3671(25) | .3080(23) |
| Orthogonal to 4 | .3152(24) | .0005(01) | .3647(24) | .3196(24) |

Uncertainties in parentheses apply to the final displayed digits. The ideal aligned row is a permutation of $(1/2,1/6,1/6,1/6)$. The corresponding ideal orthogonal row has zero at the first row's favored port and $1/3$ at each other port. The table shows both contrasts under the same analyzer. SHA-256 of the source PDF is `77a70059332fbc2855c5fba1533b87e8191dff84a7e542fb8f191a4cf2c7f481`. [Zhao et al., Tables IV and V](https://arxiv.org/pdf/1501.05096#page=6)

## Applying the table to a proposed eraser

Let $P_{ik}$ be the probability of obtaining outcome $k$ on marker $i$. For a coherent four-path input with equal populations, fixed pure markers and a complete marker POVM $E_k$, define
$$
B(P)=\frac{1}{16}\sum_k\left(\sum_{i=1}^4\sqrt{P_{ik}}\right)^2.
$$
Conditional phase control yields return at most $B(P)$ because $|\langle e_j|E_k|e_i\rangle|\leq\sqrt{P_{ik}P_{jk}}$. Known rank-one effects and pure marker vectors allow all phases to be aligned separately on each outcome. In that case the upper bound is attained. Which phases to apply is extra information beyond this probability table. [Gregoratti and Werner, Proposition 8](https://arxiv.org/pdf/quant-ph/0209025)

For a numerical check, divide each printed row by its sum to account for decimal rounding and compute $B$ separately for the top and bottom four rows. This gives **0.9346991083** and **0.7863635388**. The corresponding ideal-instrument values are **0.9330127019** and **0.7500000000**. These two plug-in numbers use detected-coincidence frequencies. Neither is a measured four-path return, a confidence bound, or evidence of performance above the ideal optimum. Zhao et al. prepared each marker separately and recorded a marker analyzer output. The distinct experiment needed here must preserve coherence between four equal-amplitude paths that write those markers, apply the outcome-dependent phase corrections and count returns for the complete trial population. [Zhao et al., optical setup and detection](https://arxiv.org/pdf/1501.05096#page=3)

A direct control illustrates the gap. After writing each tag, leave an additional orthogonal copy of its path label in an inaccessible register. The entire analyzer table $P$ is unchanged. Tracing out that register makes the four paths incoherent. Any marker measurement and conditional path phases then give return $1/4$. Even an exact analyzer table cannot establish that the apparatus preserved the coherence needed for the eraser calculation.

## Attribution of the ideal limit

For the aligned tetrahedral case, Szymusiak's theorem at Rényi index $1/2$ maximizes the pure-state branch overlap sum, with equality only on a tetrahedral vertex. The unrestricted return $(2+\sqrt3)/4$ under measurement and conditional recovery, and the necessity of four outcomes, were also proved explicitly in a public December 2026 research record. That record describes a mathematical protocol. The experimental table above supplies a separate apparatus calibration. [Szymusiak, Theorem 2 and Remark 2](https://arxiv.org/pdf/1701.01139) · [Earlier exact four-path calculation](https://github.com/the-omega-institute/trureturing-requests/issues/1559)
