# Yang–Mills existence and the spectral gap

Research supplement · Scarlett Research · Kirtus Justus · 22 December 2026

This investigation takes up [problem 6 in the programme's Millennium record](../candidates/edge_record_walk/millennium.md). The [Clay statement by Jaffe and Witten, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) calls for a nontrivial continuum theory on four-dimensional Euclidean space for every compact simple gauge group, with the required axiomatic properties and an open interval above zero containing no Hamiltonian spectrum. The interval may depend on the group. [Clay lists the problem as unsolved](https://www.claymath.org/millennium/yang-mills-the-maths-gap/).

**Initial status.** The problem is open in this investigation. No quantum unification or experimental identification follows from the proposed tests.

## Strategy

Can a physical-time estimate on gauge-invariant Euclidean observables survive removal of the regulators and exclude a low-energy sector that the initial observables miss? We separate three obligations.

1. Construct four-dimensional gauge-invariant fields with the required positivity, regularity, locality, symmetries, short-distance interpretation and nontriviality.
2. Derive decay in physical units along a continuum scaling sequence. A finite-volume transfer gap can shrink with volume or lattice spacing.
3. Prove that the resulting bound covers the physical Hilbert space, checking both the spectral estimate and the observables on which it has been established.

The first two are dynamical and constructive questions. The third is the connection to the programme's work on the information accessible through records. Progress on a restricted statement is recorded separately from the full claim.

See the [review record](Review.md) for the initial alternatives and evidence standard.

The first quantitative subproblem is the [visibility of low energies on a fixed time window](Target.md).

The [two-sided estimate and proof](Visibility.md) derive a rate for one specified observation model. The model allows the high-energy spectrum to vary freely. Both the sign-process realization and the free-field realization are controls outside the Yang–Mills claim.

The [finite-region criterion](Blocks.md) pursues the dynamical step. It derives a physical-time bound from one specified conditional mixing estimate and explains why the volume and continuum limits must be separated.

[Selected Lean checks](lean/README.md) cover the finite certificate, normalization, patch summation and numerical threshold. The analytic and physical arguments extend beyond those formal statements.

[Calibration and failed estimates](Calibration.md) include a massive and massless Gaussian test, the cost of a uniform slice bound for the Wilson action and a double-well counterexample to a proposed shortcut.

The [one-step Gaussian bridge](Bridge.md) gives a separate route using the exact temporal Wilson interaction. [Finite rational checks](checks/README.md) test both signs of the observation claim, including exact agreement of finite samples in the presence of different lowest energies.

[Six-point obstruction](Switch.md) and its [numerical test](checks/switch.json) show how optimizing the observable separately at every intermediate step can lose the entire asymptotic rate, even for a restricted class of observables.

[Wilson plaquette estimates](Wilson.md) control local defects under the unconditioned equilibrium law. The [ball arithmetic replay](checks/intervals.json) evaluates the spectral bounds, the Gaussian criterion and a two-dimensional gauge calibration.

The [microscopic curvature comparison](Curvature.md) uses a local Gaussian integral with matching normalizations on both sides. It is a proposed mathematical result under adversarial review. It concerns short distances even though the patterns can grow in lattice units.

The [spectral consequence](Transfer.md) derives a reweighted energy distribution on shrinking physical scales and explains why it leaves the physical mass question open.

[Mean action and relative entropy](Entropy.md) extend the proposed rate on dyadic boxes, with a two-difference test that removes a possible vacuum atom. The literature comparison there is essential to assessing the scope of the result.

[Gauge-invariant slab observable](Slab.md) proposes a cutoff-dependent one-slice vector with a fixed amount of weight in a moving positive-energy band. The band goes to zero in lattice units while escaping to high physical energies on logarithmic trajectories.

[Thin path observables](Holonomy.md) lose bounded-energy visibility for specified spatial graphs even with arbitrary one-slice nonlinear normalization. The result is sensitive to which links the paths share.

[Thin rectangle refinement](Strips.md) proposes the strongest lattice power in this study by improving the mean error in the entropy argument. It is the least reviewed extension.
