# Q13.B · When does an energy bound guarantee recovery?

[Working study, 48 pages](output/pdf/Q13B%20-%20When%20does%20an%20energy%20bound%20guarantee%20recovery.pdf) · [Source](Spectrum.tex) · [Starting assumptions](math/tailcontract.tex) · [Checks](math/tailchecks.tex) · [Preceding inverse problem](Stress.md)

**A fixed amount of excitation energy can hide a relative sign to any prescribed finite order.** Each state individually needs only finite order. The distinction matters whenever we choose an observation strategy before we know the preparation.

We keep the flat three-torus, canonical massless free scalar fields, arbitrary smooth means, and an unknown common centered Gaussian Hadamard background with independent copies. Give the observer exact connected stress correlations on every configuration of distinct sites on one time slice. Order means the maximum number of sites in one correlation. Recovery targets the number of copies, the mean gradients up to one orthogonal transformation and the centered two-point derivatives.

## Which budget makes a difference?

Charge the expected occupation of a nonzero mode of frequency $r$ a price $r^s$, and charge kinetic energy for the zero mode. For spatially homogeneous backgrounds ordinary excitation energy already suffices by [Q13.A](math/noiseenergy.tex). With arbitrary spatial variation the tests give

| Uniform guarantee at every positive budget | Exact power threshold | At equality, multiply by $\log^\beta(2+r)$ |
| --- | --- | --- |
| Finite recovery order | $s>4$ | Exactly $\beta>1$ |
| All sufficiently near pairs have a direct derivative correlation | $s>8$ | Exactly $\beta>1$ |

For $s>4$ the worst required order grows as $1+E^{1/(s+3)}$ up to weight-dependent constants. [Theorem 1](math/tailcontract.tex) and [Theorem 3](math/tailrate.tex) include dyadic weights beyond powers.

## Why this is possible

* A [two-link argument](math/tailwedge.tex) integrates a minor of two spatial Hessians. It tolerates zeros that would break a pointwise direct-link proof.
* A [pure construction](math/tailnested.tex) places successive gaps around a small region, reusing infinitely many [shell coordinates](math/tailpacket.tex) of the very same field. The position covariance can remain constant in its inner argument. Every measured derivative across the gap vanishes. [Opposite sign choices](math/taildistance.tex) therefore agree until paths can connect the packets.
* A [count across many regions](math/tailcount.tex) and [adaptive subdivision](math/tailmesh.tex) avoid charging each location the whole budget. A different [finite-range pure state](math/tailrange.tex) proves the matching lower order and needs a mixed position-momentum term within its translation-invariant construction.

## Adverse checks

One wrong input to a shear keeps the finite marginal and both barriers, but loses purity. Changing another coefficient keeps purity and the new barrier while exposing the old one. The [PCP-OS calculation](guest/logs/Q13B_Shell.serial) and [exact host inverse](guest/check_packing.py) compare both blocks. The [finite ring test](checks/profiles.py) distinguishes an isolated zero from an actual end of support. These checks and the selected [Lean identities](checks/lean.json) leave the continuum arguments to analytical review.

The gap construction uses smaller and smaller regions. A new state can be chosen for each order. No procedure to prepare it at finite resolution has been shown. A positive observation interval, correlated species, dynamics of the metric or a non-Gaussian state could change the answer. These results do not turn a mean metric into a measurement of full stress statistics.
