# Yang–Mills existence and the spectral gap

Research supplement · Scarlett Research · Kirtus Justus · 22 December 2026

This investigation takes up [problem 6 in the programme's Millennium record](../candidates/edge_record_walk/millennium.md). The [Clay statement by Jaffe and Witten, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) calls for a nontrivial continuum theory on four-dimensional Euclidean space for every compact simple gauge group, with the required axiomatic properties and an open interval above zero containing no Hamiltonian spectrum. The interval may depend on the group. [Clay lists the problem as unsolved](https://www.claymath.org/millennium/yang-mills-the-maths-gap/).

**Disposition. The Millennium problem remains open.** The calculations give proposed upper bounds on selected positive energies in lattice units. A solution requires a positive lower bound in physical units and construction of a nontrivial continuum theory. Those are different mathematical tasks.

## Main calculation

For a fixed compact matrix gauge group of positive dimension, with its faithful representation fixed, let $\beta$ be the Wilson inverse bare coupling parameter, $\alpha$ the lattice spacing, and $E$ the dimensionless energy per time step. Use periodic dyadic boxes in four dimensions, taking infinite time first. The [last refinement](Strips.md) uses spatial side lengths at least twice the largest power of two below or equal to $\beta^{1/4}$.

The strongest proposed result is a bounded gauge-invariant probe with a fixed amount of spectral weight between $u/s$ and $v/s$ for positive constants $u<v$, where $s$ is of order $(\beta/\log\beta)^{1/16}$. A difference of reflected correlations eliminates any zero-energy contribution. The probe changes with the cutoff. Under a logarithmic running assumption $\alpha s\to0$, and even the lower endpoint $u/(\alpha s)$ of this particular band goes to infinity in physical units. The method gives no exclusion of states below it.

| Argument | Result and scope |
|---|---|
| [Local action](Wilson.md) | A uniform exponential estimate for sets of plaquettes, with explicit seam loss and a massless control. |
| [Linearized curvature](Curvature.md) | Direct comparison on small tiles without an entropy transport theorem. |
| [Energy distribution](Transfer.md) | A reweighted Gamma law for the field energy seen by a single spatial plaquette on intermediate lattice scales. |
| [Mean action](Entropy.md) | Extension by relative entropy and Gaussian transport. Includes comparison with closely related prior work. |
| [Reflected slab](Slab.md) | An explicit observable and a bound on positive spectral weight independent of the cutoff. |
| [Rectangular strips](Strips.md) | The largest proposed range. Uses an additional second-moment argument. |
| [Bare paths](Holonomy.md) | Loss of bounded-energy weight for functions of certain sparse graphs. |
| [What the data leave open](Limits.md) | Transfer controls exhibiting opposite physical gap behaviors outside the fixed Wilson action. |

The arguments are hand derivations. The [review record](Review.md) identifies objections, repairs, external sources, and the steps that have yet to be verified. No priority is asserted.

## Independent questions

* [Physical-size regions](Blocks.md) give a sufficient conditional mixing estimate. The required uniformity over exterior conditions remains open.
* [The Gaussian bridge](Bridge.md) factors the transfer step. [A six-state example](Switch.md) identifies a loss in a proposed optimization. [Calibration examples](Calibration.md) include an exactly solvable gauge theory on a spatial circle.
* [The fixed-window question](Target.md) and [its proposed two-sided solution](Visibility.md) quantify how much low-energy weight can hide in a finite-precision Euclidean correlation. Here the measures vary freely. They are not required to come from the Wilson model.

## Reproduction

From the checks directory with the [listed dependencies](checks/requirements.txt), run **python -IBO replay.py**. Read the [numerical scope and controls](checks/README.md) and [Lean instructions](lean/README.md) separately. Nine selected declarations have been checked. Neither replay covers the entire analytical argument.

This research supplement is outside the programme's issued edition. The [parent catalogue](../README.md) and [adversarial review](Review.md) record the programme context and AI assistance.
