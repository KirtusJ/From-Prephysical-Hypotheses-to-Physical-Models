# Q14.B · Energy and observation time for spatial decorrelation of a free scalar field

[Research manuscript, 28 pages](output/pdf/Q14B%20-%20Energy%20and%20observation%20time%20for%20spatial%20decorrelation%20of%20a%20free%20scalar%20field.pdf) · [LaTeX source](Range.tex) · [Cost and hypotheses](math/gapstatement.tex) · [Numerical verification](math/gapcomputation.tex)

## Observation

Fix one canonical real Klein–Gordon field in four-dimensional Minkowski spacetime. Use centered quasifree Hadamard preparations. An inertial observer finds zero connected covariance of the energy densities for every pair at equal times farther apart than a distance $d$. Require this over an open interval of length $Td$ in units with $c=1$. The [previous calculation](Channel.md) allows such observations on a bounded laboratory at every mass, even when the separated measurements include higher connected orders.

Here the question is the least expected excitation energy required to produce the zeros. Measure lengths in units of $d$, set $\mu=md$ and multiply the stated densities by $d^{-4}$ to restore units. Compare two costs.

* On all of space minimize the constant energy density of a spatially homogeneous preparation, allowing time-dependent covariance.
* In a cube of side $L$ minimize the **total** free Hamiltonian expectation in vacuum Fock space, allowing arbitrary spatial dependence, and divide by $L^3$.

As the cube grows the second cost tends to the first. The result is unchanged if the same covariance must also vanish at unequal times whenever the spatial distance exceeds $d$ plus the light travel distance. A [spatial average](math/gapaverage.tex) gives the lower bound. A [localized exchange of two copies](math/gaplocal.tex) implements the upper bound with a boundary correction.

## Dependence on duration and mass

At $T\ge1$ the homogeneous cost equals the stationary one. At zero mass this is infinite, although every finite box separately admits finite total energy. For positive mass the [infimum](math/gapformula.tex) is finite and is approached by smooth vacuum differences. It is not attained in the homogeneous Hadamard class.

For $T<1$ time dependence strictly reduces the cost. The improvement at fixed positive mass is [quadratic](math/gapelapsed.tex) to leading order in $1-T$. At zero mass the cost grows instead as approximately $5.1964861(1-T)^{-2/3}$ as $T$ increases to one. The [joint limit](math/gapscaling.tex) explains how the regimes meet. It leaves open an exact expression at general intermediate durations.

The earlier [existence result of Sanders](https://arxiv.org/abs/2304.03120) and [local preparation method of Fewster](https://arxiv.org/abs/2508.21426) enter the comparison. These calculations impose stronger zeros than mere separability. They supply no bound for all separable states or a self-consistent gravitational solution.

## Reproducibility

* [Arb interval calculations](checks/gap_cost.py) and [results](checks/gap_cost.json) cover seven positive masses. The appendix gives the truncation and quadrature bounds. [Table comparison](checks/gap_tables.py) tests the 12 numerical rows and 268 altered result digits.
* The [PCP-OS experiment](guest/Q14B_Range.c) and [serial log](guest/logs/Q14B_Range.serial) can be checked with the [host column formulas](guest/check_range.py). The 190 integer results illustrate the discrete approximations. They do not establish the continuum limits.
* The [six Lean files](lean) beginning with `Gap` cover 45 declarations. In particular [GapBeam](lean/GapBeam.lean) verifies the sharp clamped second-difference inequality for all finite sizes. Quantum field theory and the continuum arguments are in the manuscript.

[Research index and replay instructions](README.md) · [Program obligations](Gates.md)
