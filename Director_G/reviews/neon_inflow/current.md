# Which cut carries the charge?

Take the packet's negative-argument sea on the 12 by 20 torus. The wall counting region is layers 15 through 19 and 0 through 4. Orient both cut currents in the direction of increasing layer index. In each tick, record the population of the positive transverse rail at site s just before the forward conditional shift. Subtract the population of the negative rail at s+1 just before the backward shift. All remaining gates act within layers. Hence the sum of this signed population over ticks is the expected net current J(s) across that bond. The exact lattice continuity equation is ΔQ = J(14) − J(4).

| Threaded flux, 120 ticks | J(14), negative-mass bulk | J(4), positive-mass bulk | Wall charge change |
|---|---:|---:|---:|
| +2π | −0.00333791 | −1.00413324 | +1.00079533 |
| 0 | 0 | 0 | 0 |
| −2π | +0.00333791 | +1.00413324 | −1.00079533 |

Here the cut in the Chern bulk supplies the charge to the wall region. Reversing the flux reverses the current. This addresses the physical mechanism more directly than summing the two complementary region occupancies, whose sum is conserved for every number-preserving walk. Run **currents.py** with NumPy and SciPy. The checker rebuilds the two shifts, fills the Schur subspace with negative eigenvalue argument, and checks the continuity equation independently against endpoint occupancies.

**What a number measurement reads.** For the half-filled Slater determinant, let P be its occupied projector and B the one-particle projector on the wall region. The variance of its second-quantized number is tr[PB(I−P)B], obtained by contraction of the two fermion creation and annihilation pairs. The initial and final number variances are 2.27445934 and 2.27533652 at positive flux. One can also test the Hermitian integrated current observable by replacing B with K = U†BU − B in this formula. Its variance is 4.38508147 (3.51272654 in the undriven control). This last quantity concerns an operator on the initial state. A protocol that first measures wall charge projectively changes that state and defines a different pair-of-readings experiment. The packet reports an expectation shift.

**No-Wilson control.** At zero longitudinal Wilson angle the longitudinal shift changes sign under k→k+π. At matched momenta away from zero and π eigenphases, the negative-argument initial projectors are complementary. Any common flux schedule preserves complementarity since the propagators differ only by a scalar sign at each tick. The sum of their region densities is constant. On the submitted even circumference, all momenta pair; the cancellation is enforced for the entire momentum mesh. This proof presupposes the complementary filling rule at any exact crossing. Changing which side of the quasienergy spectrum is filled reverses the pump.

The simulation tests a free-fermion lattice realization of inflow in an externally varied background. A synthetic atomic Hall cylinder has independently realized Laughlin pumping with a different carrier and instrument. [Callan and Harvey](https://doi.org/10.1016/0550-3213(85)90489-4) · [Fabre et al., experimental Hall cylinder](https://doi.org/10.1103/PhysRevLett.128.173202)
