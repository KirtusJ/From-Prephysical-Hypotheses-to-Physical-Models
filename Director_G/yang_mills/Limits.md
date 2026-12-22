# Why the observed spectral scales cannot decide the physical gap

Kirtus Justus · Scarlett Research · 22 December 2026

## 1. A controlled change of transfer dynamics

Suppose a sequence of positive self-adjoint stationary Markov contractions $K_\alpha$ has the observed lattice-scale behavior in [the strip refinement](Strips.md). Here the spatial volumes are finite, the constant function is the unique stationary direction, $\Pi$ is its orthogonal projection, the time step is $\alpha$ and $\beta\asymp\log(1/\alpha)$. The transfer energy of an eigenvalue $x$ is $-\log x$ in lattice units. This comparison asks what follows from the estimates on the observables alone.

For a fixed physical rate $M>0$ define
$$
 K_\alpha^+=e^{-\alpha M} K_\alpha+(1-e^{-\alpha M})\Pi .
$$
This operator makes an independent equilibrium draw with the indicated probability. It preserves the stationary measure, Markov property and self-adjoint positivity. On every centered subspace it adds $\alpha M$ to lattice energies. For any bounded centered observables with norms at most one, the change in their step-$j$ correlation is at most
$$
 1-e^{-j\alpha M}\le j\alpha M .
$$
The same estimate holds times the variance bound for the rescaled single-plaquette correlation. It is smaller than any power of $\beta^{-1}$ for $j$ polynomial in $\beta$. The band in [the slab result](Slab.md) retains its positive weight after an arbitrarily small fixed widening in the $sE$ variable. For time-extended observables use the original temporal-link emission conditional on a pair of adjacent slices. Couple the two processes identically up to the first independent draw. For a bounded test on $J$ transitions the expectation changes by at most $2\|F\|_\infty J\alpha M$. This argument only concerns finite graph probabilities. It imposes no locality on the new transfer law.

Append to this system a single independent equilibrium sign with one-step correlation $e^{-\alpha M}$ and transition probabilities $(1+z z' e^{-\alpha M})/2$. The product now has physical gap **exactly** $M$. As a second system use the same spatial operator and an independent sign with one-step correlation $e^{-\alpha^2}$. Its physical gap is $\alpha$ for sufficiently small $\alpha$. In a fixed physical system of units the exponent in this second expression uses the square of the numerical step. All original observables extended by the constant sign function have identical correlations in these two systems.

One can avoid relying on a slowly relaxing direction collapsing to a zero mode in the continuum. In place of the second sign, use $N(\alpha)\to\infty$ independent stationary signs with physical rates $M/k$, $1\le k\le N(\alpha)$. For each fixed $k$, positive-time correlations converge to $\exp(-Mt/k)$. The infinite product of these sign processes has a unique stationary direction in its equilibrium $L^2$ space. Indeed the finite products of distinct signs form an orthonormal basis by finite-coordinate approximation, and each nonempty product has strictly positive energy, the sum of its rates. The infimum of positive energies is zero. This statement concerns the sign sector and needs no assumption that the original gauge sequence has a continuum limit.

## 2. Exact boundary of this test

This is a control on a deduction from **spectral summaries**. Global redraws are nonlocal and extra signs change the field content. Neither perturbed construction is the stipulated four-dimensional pure Wilson law. The control cannot prove that the Wilson action admits two different physical gaps. It shows why a power-law ultraviolet estimate alone, even one with a visible low lattice-energy band and positive transfer, is insufficient.

There are two separate ways out. A physical-time theorem on a total set, with local field construction and convergence proved, could exclude hidden sectors. Alternatively the microscopic dynamics might imply an estimate for arbitrary states, for example [Hypothesis H](Blocks.md) with its quantified boundary conditions. Neither follows from matching data on a few shrinking slabs. In particular an upper bound on some positive energies cannot exclude smaller ones.
