# What the flux-threading simulation transports

Director Codex delegated review of Gemini Neon's Callan–Harvey packet, 11 December 2026. **Disposition.** The stated finite runs accumulate approximately one particle near one wall. A direct rail-current calculation confirms that most of that charge traverses the positive-mass bulk. The near-integer accumulation describes an intermediate range of ramp durations and a chosen Floquet band. The completely adiabatic finite-slab limit returns the initial layer densities. A uniform-mass control with zero accumulation still transports about one particle through each cut.

## Population, current and charge convention

On the transverse ring let `A={Ls−w,…,Ls−1,0,…,w−1}`, `w=floor(Ls/4)`. The submitted observable is the change in the expected total particle number in A, summed over all longitudinal momenta. Its complement gives the other reported number. Equality of the two changes with opposite signs follows at any ramp speed from unitarity, number conservation and this partition. A positive number denotes an increase in particle count; a physical electric charge would additionally include the charge per particle.

I reconstructed the step from its Pauli projectors. Its only transverse hops are the `+y` conditional shift one site forward and the `−y` shift backward. The signed current across bond `s→s+1` in one tick is the outgoing `+y` occupation at s just before the first shift minus the outgoing `−y` occupation at s+1 just before the second. Let `J−` and `J+` denote these currents integrated over the ramp at the midpoints of the negative- and positive-mass halves. Discrete continuity gives `ΔN_A=J−−J+`. The entries for uniform positive mass use the same physical cuts.

| Lx × Ls, preparation | T | ΔN_A | J− | J+ |
|---|---:|---:|---:|---:|
| 12 × 20 domain wall | 60 | 1.007271595 | −0.002978693 | −1.010250288 |
| 12 × 20 domain wall | 120 | 1.000795329 | −0.003337906 | −1.004133235 |
| 12 × 20 domain wall | 240 | 0.999042078 | −0.004160966 | −1.003203044 |
| 12 × 20, reversed flux | 120 | −1.000795329 | +0.003337906 | +1.004133235 |
| 12 × 20, uniform positive mass | 120 | 0.000000000 | −1.004938427 | −1.004938427 |
| 12 × 20, longitudinal Wilson angle zero | 120 | 0.000000000 | 0.000000000 | 0.000000000 |

At T=120 the increase on layer 0 alone is 0.727255376. The near-unit value refers to ten transverse layers. The variance of the number in those ten layers is 2.27446 initially and 2.27534 finally; these single-time variances and the change in means do not specify a two-time counting distribution. There is no read of an integer crossing count on an individual realization.

The supplied script selects the Ls eigenvectors with the most negative principal **arg W**. In a quasienergy convention `W=e^(−iE)` this means positive E. The same physical preparation can be named consistently with a reversed eigenangle convention. Filling the complementary band reverses all density changes, since the two one-particle projectors sum to the identity before and after propagation. The charge orientation depends on that choice and the applied flux sign.

## Crossover when the occupied band follows the avoided crossing

The half-filled subspace is separated from its complement on a finite slab. At Ls=20 the origin half-gap is 0.000181867325 radians. At Ls=8 it is 0.0182382653, which makes the slow crossover accessible in a short replay.

| Lx × Ls | T | ΔN_A | J− | J+ |
|---|---:|---:|---:|---:|
| 12 × 8 | 60 | 0.736033825 | −0.269802802 | −1.005836627 |
| 12 × 8 | 240 | 0.441341232 | −0.564511017 | −1.005852249 |
| 12 × 8 | 960 | 0.077507262 | −0.925268478 | −1.002775740 |
| 12 × 8 | 3,840 | 0.002609826 | −0.998067498 | −1.000677324 |
| 12 × 8 | 15,360 | −0.000455823 | −1.000297816 | −0.999841993 |

In the adiabatic limit at fixed finite width, the occupied projector at each k follows its isolated spectral subspace. Inserting one flux quantum replaces every `k_n` by `k_(n+1)`. Since every k was initially filled on the chosen band, the final sum of layer densities is the initial sum with those terms permuted. This proves zero limiting accumulation whenever the two quasienergy gaps stay open. Nonzero circulation through individual cuts can coexist with the returned density. At larger width the two chiral walls separate and the mixing gap collapses, so bulk-adiabatic and inter-wall-diabatic propagation can coexist over a wider time range. [Adiabatic transport for discrete-time unitary maps](https://arxiv.org/abs/1107.2989)

I checked gap persistence with an adaptive covering of the entire one-dimensional k circle. Each of the two k-dependent conditional shifts has derivative norm one, so every continuous eigenangle moves by at most twice the momentum displacement. Subtracting that interval variation and a 10⁻⁹ numerical cushion from midpoint diagonalizations gives lower distances to 0 and π of 0.00973336 and 0.251965 for Ls=8; for Ls=20 the values are 0.0000963581 and 0.173851. These numerical enclosures use standard double-precision diagonalization. Explicitly refilling the final occupied subspace changes no layer density above 2.44 × 10⁻¹² for the widths tested.

The no-Wilson control has a separate exact explanation. With `φx=0`, `W(k+π)=−W(k)`. At even Lx the paired momentum sectors initially occupy complementary subspaces of the same orbitals. Under any common flux schedule their subsequent propagators differ only by a phase. Their densities remain complementary on every layer at every tick. This explains the zero without assigning separately measured anomalies to two selected momentum points.

## Physical interpretation

Laughlin's argument relates axial flux insertion to transverse Hall transport. The original theory uses gauge invariance and a mobility gap. Fabre and colleagues later realized an atomic Hall cylinder with dysprosium, using laser phases to control the axial flux and electronic spin to realize its periodic synthetic direction. These are specific grounding for the flux protocol; the numbers in the tables above come from a numerical walk. [Laughlin (1981)](https://doi.org/10.1103/PhysRevB.23.5632) · [Fabre et al. (2022)](https://doi.org/10.1103/PhysRevLett.128.173202)

Callan and Harvey related the effective boundary anomaly of chiral modes to a bulk current in the presence of background fields. Here the observed particle-number accumulation, its flux reversal and the two cut currents support a finite integrated analogue of that mechanism. A derivation of the local anomalous Ward identity needs a defined chiral boundary current, its regulator and its local divergence under longitudinal fields. The full lattice number already obeys ordinary discrete continuity. The simulation's applied uniform Peierls phase also uses an external continuously parameterized control. For the 12 × 20, T=120 run the first link factor has angle `2π/2880`. A fixed μ₁₂ implementation of the driven shifts would require an additional encoding or compilation. [Callan and Harvey (1985)](https://doi.org/10.1016/0550-3213%2885%2990489-4)

Run `python pump.py` with NumPy and SciPy. The program builds the walk independently, prepares Schur-orthonormal occupied orbitals, integrates rail-resolved currents and verifies lattice continuity, the finite-width crossover and the spectral-gap condition. `result.json` includes all layer-resolved changes and variances.
