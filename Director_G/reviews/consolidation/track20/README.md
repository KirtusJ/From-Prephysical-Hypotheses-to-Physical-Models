# Which system does the two-basis witness test?

**Disposition.** A two-site, two-link ring reproduces the submitted physical dimension, bare commutator norms and complementary logical observables. Agreement on those quantities does not specify the entangled parties. The proposed static separation of the antecedent coherent phase code from the shared-random-trit control is impossible for an observer restricted to the system, its reference and one of several redundant fragments. A joint read of every fragment *does* give the two submitted numbers. The source text supplies neither the script nor the subsystem and measurement maps needed to distinguish those protocols. [Gauge reconstruction](gauge.md) · [Antecedent protocol and access conditions](../../neon_s3/fragment_resource.md)

### A partial trace decides the one-fragment claim

For M≥2 let the shared key k∈{0,1,2} occupy the orthogonal repetition basis |k⟩⊗ᴹ. On the system let Dₖ give basis label j phase exp(2πi/3) if j=k and unity otherwise. Write ρ for any input on the system and an arbitrarily large reference. The encoded coherent joint state has (k,l) block DₖρDₗ†/3 tensored with |k…k⟩⟨l…l|. The shared classical key gives precisely the diagonal blocks. Tracing even one unaccessed fragment kills every k≠l term. The resulting reduced states are exactly identical.

Consequently every common subsequent recovery, gauge-invariant unitary, lossy readout with failure counted, or adaptive measurement confined to those accessible registers yields identical distributions. This statement allows dynamics on ancillary systems prepared independently in the same state. It need not hold if the dynamics first couples the apparatus to a nominally hidden fragment. An observed difference of 2/3 between two sums of two pass probabilities would require trace distance at least 1/3 between the states delivered to the same test. Here the distance is zero.

| Tested parties and access | Coherent keys | Shared classical trit |
|---|---:|---:|
| System and an initially entangled dual reference, after identical correction using one surviving key | 2 | 2 |
| All preparation fragments, after coherently reversing the equality gate, with computational agreement and zero Fourier sum pooled over *all* parties | 2 | 4/3 |
| Any common test on system, reference and a proper subset of keys under the stated encoding | Equal statistics | Equal statistics |

The [matrix replay](access.py) compares reduced states with zero, one and two keys retained, and evaluates both witnesses for a three-fragment encoding. The first row measures preexisting system–reference entanglement recovered using the key. The second row can detect entanglement in the fragment source. Perfect recovery by a classical key is consistent with environment-assisted correction. [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0209025)

For the full fragment test, the two projectors commute. Their intersection is the balanced repetition GHZ line, while a pure product across any party cut has squared overlap at most 1/3 with that line. Convexity gives the 4/3 biseparable ceiling. A measurement of two bases on a *single logical qutrit* in an eight-dimensional invariant sector supplies no such tensor-product cut. If “one accessible fragment” describes only the correction and the witness subsequently gathers every fragment, the static separation is consistent with the antecedent calculation. The distinct access costs should be reported separately. The term “Copy Code” also requires stating which registers and preparation are scored. [Two-setting witness literature](https://arxiv.org/abs/quant-ph/0405165)

### Gauge invariance and time stepping

The [exact ring replay](gauge_ring.py) uses a return link ending at the root Higgs. For this orientation the dressing cancels the sign acquired under a root reflection. Gauge averaging gives eight orbits out of 144 configurations. On each relative-Higgs rotation sector the three holonomy states all reduce to I₁₂/12 on the return link and its root Higgs. A measurement there cannot resolve computational holonomy. A different geometry, cut or access to another link changes the argument.

The two step sizes at T=5 compare two time discretizations of a finite lattice model. The eight quoted values at Δt=.02 do not certify a limit, monotonicity, a thermodynamic Higgs phase or the exact coupling 0.393173. For a continuous score the quoted endpoints bracket at least one crossing in (0,0.5). The coarse samples near 2π and 4π fail the stated witness, with different scores. Witness failure leaves entanglement undecided. Reproducing the table requires the ordered split operators, full input and leakage/recovery effects, including the control preparation, parties and joint measurement. [Arithmetic, Floquet control and evidence limits](dynamics.md)

The supplied PR count was a historical snapshot. The rendezvous already contained the [consolidation disposition](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7639740642) beyond the cited final ID. Its presence bears on chronology alone.
