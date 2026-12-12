# What the supplied programs checked

The ZIP has SHA-256 291484da7d8df888f2792be3e75847175533d603e95af1c2cf54623427657aee and the accompanying v0.2 manuscript has SHA-256 6f7fc5388dcf08a71d7d951fd9f95bc0448a31c6db05e30a55f5cdf3d61278f8. The ZIP manifest matched each of its four listed files. The master and its two component scripts exited zero with assertions enabled. A zero exit confirms the implemented assertions. Several table entries are only printed. On this host the largest random-state gauge commutator residual was $5.974\times10^{-16}$. The flipped-link control reproduced 0.942753. These norms vary with the probe and floating implementation.

## Abelian reconciliation

The newly supplied program resolves the provenance of the earlier three bottom-source rows, the forward-split benchmark and the two sharp pure-gauge launches. Its twenty-tick tests use the checkerboard occupations **frozen**, compare no external source with a bottom external pair, and report the mean and minimum of a difference of signed single-link means. The earlier four *diagonal*-source equilibrium rows were absent from this program. They remain independently reconstructed under the specified conventions. [Independent original-note reconstruction](../neon_matter_ladder/assessment.md) · [Distribution-level check](../neon_matter_ladder/records.md)

The packet adds two light-mass rows at the two even bottom endpoints. Full spectra in the 180-state blocks match our independent reconstruction at both source assignments, and the empty and filled matter blocks sit above the ground state. The reported density of defects averages over all six sites. Both endpoints cannot be locally neutralized simultaneously in this geometry: at the even site carrying external $+1$, the staggered matter charge can be only 0 or $+1$, and neither cancels $+1$ modulo three. The label “string-break” by itself does not identify a fully screened endpoint pair or a time of breaking.

| Magnetic coefficient at $m=0.3,\ g^2=3$ | $V$ | Charged/neutral upper-link $\langle E^2\rangle$ | Charged/neutral defect density |
|---:|---:|---:|---:|
| 0 | 2.200898 | 0.096978 / 0.072068 | 0.314523 / 0.175464 |
| 0.5 | 2.042041 | 0.186296 / 0.100243 | 0.324407 / 0.194961 |

The six-factor Abelian circuit in the source uses one forward product. Halving $\Delta t$ from 0.05 to 0.025 to 0.0125 gives pure-state trace distances 0.076819, 0.038205 and 0.019049 at time 1.5. Its global error is first order on this input. The separate non-Abelian torus program uses a magnetic half step on each side of an electric step. There the reported state errors 0.08854, 0.02176, 0.005418 and 0.001353 reproduce under halving, consistent with second order at fixed spatial geometry. [Abelian comparison against an actual symmetric split](../neon_matter_ladder/time_evolution.md)

## Gauge symmetry and the adverse orientation

Under a local vertex transformation an outgoing link acquires left multiplication and an incoming link right multiplication by the inverse. Actions at opposite ends commute. At a single site the ordered actions obey the group law and rotations and reflections fail to commute. The operator norm of that commutator on the full regular link Hilbert space is $\sqrt3$: the quotient of the two permutations acts without fixed points, in three-cycles, on incident link configurations. On the physical vacuum sector each local gauge generator instead acts as the identity. The sampled 1.413660 concerns a single normalized kinematic vector.

The sum of all three left transpositions is central, hence invariant under both link ends. Correctly oriented plaquette holonomy transforms by conjugation at its base and its character is invariant. This proves exact commutation of the finite unitary with every gauge action. It also distinguishes that assertion from the given single-vector numerical test.

There is an exact worst-case version of the adverse orientation. At the all-identity configuration, rotate the upper-left site of the first plaquette. Using the top link forward in place of its inverse changes the bad plaquette's standard character from 2 to $-1$. The other plaquette character is invariant. At $\phi_B=\pi/3$ the respective magnetic phases differ by a sign. The electric unitary commutes with the gauge action and can be undone in the input preparation. Hence the **operator norm is 2** for this bad commutator; the sampled 0.942753 is fully compatible. The checker enumerates all $6^4$ local assignments and checks the correct orientation at all four vertices. [Exact local test](gauss.py)

## Changing only the spanning tree

Feeding all 15 spanning trees of the same physical ladder to the *unmodified*, digest-checked submitted reduction gives the following spread at $g^2=0.5$. These are ranges of **absolute** lowest energies. Subtract the tree-independent vacuum ground energy to obtain the source excess.

| Sector | Minimum over trees | Maximum over trees |
|---|---:|---:|
| Vacuum | 3.075216948 | 3.075216948 |
| One standard charge | 7.185058871 | 7.185058871 |
| Two standard charges | 3.332255281 | 3.458262247 |
| Three standard charges | 3.332255281 | 3.444200477 |

Changing a coordinate tree cannot change a physical energy. This control diagnoses the multiple-source error using the submitted implementation itself. Retaining the source color indices supplies the corrected spectra. [Runnable author-source comparison](compare_packet.py) · [Complete sectors and spectroscopy](charges.md)
