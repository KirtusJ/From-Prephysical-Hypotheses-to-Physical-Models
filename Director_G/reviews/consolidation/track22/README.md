# Does the central-cut entropy budget show string breaking?

**Disposition.** The supplied half-chain representations imply 864 diagonal singlets and the three-term entropy identity. The four rows are consistent at the stated rounding with their time-averaged entropy sums. The data favor a reduced sign-sector population at the sampled coupling 0.4. A channel-resolved transition, a mechanism of Higgs pair creation, or a conversion of edge entropy into matter entanglement requires more information than these averages contain. This audit used the inline submission; the named evolution script, operator matrices and trajectories were unavailable.

### Which parts are exact

Write each supplied 72-dimensional half as ⊕ᵣ Mᵣ⊗Vᵣ. The multiplicities in trivial, sign and standard order are 12,12,24, and the representation dimensions are 1,1,2. The diagonal-invariant space of the two halves therefore has dimension 12²+12²+24²=864. Within a pure invariant state, a populated sector is a multiplicity-space state times the unique normalized invariant on the two representation factors. Partial trace gives blocks pᵣ ρᵣ⊗I/dᵣ and hence

$$S_A=H(p)+p_{\mathbf2}\ln2+\sum_R p_R S(\rho_R).$$

Here ρᵣ is the *normalized multiplicity reduction* and all entropies are in nats. With only the standard sector populated and a product multiplicity state this gives ln 2 entirely from representation dimension. A stretched-string preparation must be shown to have these properties. The dimension count presupposes the half representations; the derivation does not verify that an unspecified original lattice gauge fixing preserves this cut and its observable algebras. A central electric operator can assign 0, 3, 2.25 to the sectors, but finite-group symmetry permits other central eigenvalues. The Hamiltonian convention and implementation need separate checks. [Donnelly](https://arxiv.org/abs/1109.0036) · [Ghosh, Soni and Trivedi](https://arxiv.org/abs/1501.02593)

The operational distillation result uses pure bipartite states and specified local gauge-respecting operations on the multiplicities. Additional constraints on matter number, fermion parity, controls, sector flags or how copies transform can change attainable rates. The multiplicity degrees of freedom can include gauge and matter contributions. Calling their entropy *matter entanglement* needs an explicit matter-accessible readout or extraction map. A time average of pure-state entropies is also not the distillable entanglement of the statistical mixture obtained by forgetting the time. [Van Acoleyen et al.](https://arxiv.org/abs/1511.04369)

The [representation replay](representation.md) constructs the class projectors and shows why a mean Casimir alone cannot identify a string. The [dynamics review](dynamics.md) checks the reported changes and the fermionic representation constraints separately.

### What the reported changes say

| Comparison | Arithmetic from rounded rows | Supported interpretation |
|---|---|---|
| J=0 to 0.4 | Mean sign falls 2.40 percentage points (30.2% relative), trivial rises 2.02 points, standard rises 0.38 points. | Redistribution across three time-averaged populations. Different Hamiltonians and time averages do not define trajectories between the two distributions. |
| J=0.4 versus 0.8 | Peak trivial probability is 29.85% versus 28.36%. The latter is below the 28.53% zero-coupling peak. | Best sampled coupling depends on the observable. An optimal interval and its boundaries have not been determined. |
| Initial state to J=0 time average | Representation contribution falls by 0.17425 nat, about 25.1% of ln 2. The classical and multiplicity terms together grow by 1.4685 nats. | These are not balanced transfers; the total bipartite entropy also grows by about 1.2943 nats. |
| J=0 to 1.2 time averages | Multiplicity contribution increases by 0.7859 nat, while the representation contribution decreases by only 0.0023 nat. | The cross-coupling comparison supplies no conserved entropy source. |

There is an exact counterexample to inferring resource transfer from the entropy identity. Within the standard sector apply a joint unitary on multiplicities taking a product state to a maximally entangled state of Schmidt rank K≤24, leaving the invariant color pair untouched. The edge term remains ln 2 while the multiplicity entropy rises by ln K. This operation commutes with the diagonal gauge action and acts across the cut. It illustrates freedom allowed by the symmetry, without claiming it is a gate of the submitted chain. Likewise, a fixed multiplicity product in every sector permits changing the representation and classical terms with zero multiplicity entropy. [Numerical and rounding checks](budget.py)

**A quantity the table does determine.** Sample a time T with the same weights used in the reported averages, then read the central sector R. The mutual information is I(T;R)=H(average p)−average H(p). The four rows give approximately 0.0500, 0.0510, 0.0447 and 0.0460 nats in ascending coupling order. The positive differences exceed rounding error. If the summaries share the same time weights, the sector read contains some information about the sampled time. This inference needs no assignment of a transition path.

### A discriminating replay

The sign fusion rule permits sign × sign → trivial. A sign charge alone cannot screen an isolated standard endpoint, since sign × standard is again standard. Demonstrating string breaking needs an endpoint screening observable and an independently defined string preparation. On one finite chain a trivial central sector alone identifies only that cut. Stronger evidence includes endpoint–matter singlet or dressing projectors, Higgs and quark occupations, source-off and hopping-off controls and a separation scan. An observed rise in multiplicity entropy needs a distinct operational test.

For a declared time segment H, a useful unmeasured sector diagnostic is
$$\dot p_R=\sum_{S\ne R}2\,\mathrm{Im}\langle\psi|P_R H P_S|\psi\rangle$$
in units ℏ=1. Integrating these antisymmetric currents for the actual split generators, with the gate order, can distinguish sign → trivial flow from pathways via the standard sector. Report signed flow and any backflow, state the split convention, and compare the same observable after disabling the Higgs hopping. A projective read in the middle defines a different experiment. Replaying all 164 states would additionally require the initial vector, embedding, fermionic conventions, split gates, partial-trace prescription, sector projectors and timestamps. The quoted 1.57×10⁻¹³ maximum is the submitter's residual, not an independently reproduced dynamical accuracy.
