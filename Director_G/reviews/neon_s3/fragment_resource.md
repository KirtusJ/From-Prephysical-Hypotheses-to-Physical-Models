# Does redundant recovery require quantum coherence between fragments?

**Disposition.** A shared classical random trit reproduces the entire one-fragment recovery test of the coherent qutrit phase record. Perfect recovery from several disjoint fragments rules out an independent local tagging model under the conditions below. Entanglement requires a separate witness. This qualifies the resource interpretation of the [earlier four-fragment simulation](fragment_recovery.md).

## A matched classical control

Let |Kₖ⟩=|k⟩⊗ᴹ and let |C⟩=Σₖ|Kₖ⟩/√3. Prepare the fragments in

$$\sigma_v=v|C\rangle\langle C|+(1-v)\sum_k|K_k\rangle\langle K_k|/3,\quad 0\le v\le1.$$

Apply the phase ω^[j=k] between the system label j and the first fragment label k, with ω a primitive cube root of unity. At v=0 this is equivalent to drawing one uniform trit k, giving the same k to every fragment and applying the diagonal error Dₖ to the qutrit. No quantum coherence between fragments is required. At v=1 it is the coherent phase record. The equality gate respects simultaneous permutations of the labels.

For every v, losing access to all fragments gives exactly complete dephasing. Any single fragment controls Dₖ† and restores an arbitrary input and its entanglement with an untouched reference. The proof is the operator identity on the repetition-code support: testing equality with one copy of k applies the same phase as testing equality with any other copy. It holds on off-diagonal environment matrix units as well as on a classical mixture. A proper fragment subset gives chance-level guessing of the original j for every v.

The *entire* environment is different. Conditional on j its density matrix is v|τⱼ⟩⟨τⱼ|+(1−v)Π_code/3, for three orthonormal phase tags τⱼ. These states commute, giving optimal frame-resolved label guessing (1+2v)/3. Thus the v=0 and v=1 records agree on every joint experiment on the system and a proper subset, yet only the coherent endpoint carries a perfectly readable copy of the original label in the whole environment. The recovery benchmark uses a coherent equality gate and an invariant dual reference. [Environment-assisted correction](https://arxiv.org/abs/quant-ph/0209025)

## A bound for independent tags

Consider a d-label, nondemolition interaction where basis input j gives a pure tag |eₐⱼ⟩ in fragment a, with conditional joint tag equal to their tensor product. Write γₐ,jk=⟨eₐₖ|eₐⱼ⟩ and Γⱼₖ=∏ₐ γₐ,jk. Use m nonempty pairwise disjoint sets of fragments. In separate preparations, allow an arbitrary deterministic recovery on the system and the chosen set Aᵢ, with the dual reference and other fragments inaccessible. Let Fᵢ be the resulting entanglement fidelity on a maximally entangled d-level input.

Tracing the complement of Aᵢ multiplies the off-diagonal branch j,k by the product of its discarded overlaps. The accessible branch operator has trace norm one before this factor. CPTP trace-norm contraction bounds its contribution to the final Bell overlap by the absolute product divided by d²; this follows for general matrix units from operator-norm contraction of the dual unital completely positive map. Each diagonal contributes at most 1/d².

For each j≠k, put xᵢ=∏ₐ∈Aᵢ|γₐ,jk| and r equal to the product on fragments outside all tested sets. Then

$$r\sum_i\prod_{t\ne i}x_t\ \le\ 1+(m-1)r\prod_i x_i.$$

Both sides are affine in each variable on the unit cube. At its vertices the left side is m if all factors equal one, at most one otherwise. Summing this inequality gives

$$\sum_i F_i\ \le\ 1+(m-1)\left[\frac1d+\frac{1}{d^2}\sum_{j\ne k}|\Gamma_{jk}|\right].$$

The bound is sharp for complete dephasing: one fragment performs a complete orthogonal copy and the rest remain blank. Access to the copying fragment permits reversal; all other disjoint recoveries reach only 1/d. Independent initially mixed fragments with controlled local unitaries also obey the bound. Purify each fragment independently and grant access to its own purifier with that fragment; this can only increase the optimum. The argument requires independent off-diagonal branch factors. Inferring that premise from separate basis-input histograms would be insufficient.

For d=3 and four disjoint single-fragment tests the mean fidelity is at most **½** under complete dephasing, or **(1+ε)/2** if every off-diagonal survival magnitude is at most ε. A small return at one interferometer phase does not bound those magnitudes; they require calibrated phase-sensitive checks. Shared classical randomness attains unit mean fidelity even at ε=0. A violation rejects the stated independent-tag model under the verified access conditions; a shared cause can arise either in the preparation or through later communication.

## A test that does certify entanglement

Test the resource before the coupling, or after undoing it using a surviving fragment. For every bipartition, |C⟩ has three equal Schmidt coefficients, so every biseparable state has fidelity with |C⟩ at most 1/3. For the stated σᵥ this fidelity is (1+2v)/3. Any positive v crosses the ideal threshold; finite-sample certification requires a lower confidence bound above it. A failure to cross the threshold is inconclusive for an unrestricted state. [Projector witnesses and Schmidt bounds](https://www.gtoth.eu/Publications/PhysRep09.pdf)

Two measurement settings suffice for a lower bound without assuming code-space support. Measure (1) whether all fragment labels agree in the computational basis and (2) whether the Fourier-basis outcomes sum to zero modulo three. Write the pass probabilities as p_code and p_shift. Their commuting projectors multiply to |C⟩⟨C|, so fidelity is at least p_code+p_shift−1. Hence **p_code+p_shift>4/3** certifies genuine multipartite entanglement. Both pooled events are invariant under a common S₃ frame; separated apparatuses need aligned or gauge-transported measurement conventions. Every fragment contributes to the pooled event. [Explicit 81-dimensional projector replay](fragment_source.py)

**Ontological scope.** Recoverability of an unknown state, failure of independent tagging, and entanglement of the record source are three different claims with different tests. The recovery observation alone leaves a classical shared-cause explanation for the fragments.

**Verification.** [Lean 4.19 with mathlib](fragment_source_test/ProductFragments.lean) checked the product inequality and qutrit thresholds. PCP-OS computed 150 values, all matching the independent reduced-state replay at the displayed precision. A control with four *independent* uniform keys, each imposing its own error on the qutrit, also completely dephases the loop. Regaining one of those keys gives recovery fidelity 1/3. Another control reads a shared key destructively and then corrects the qutrit: recovery remains perfect while the stored GHZ fidelity falls to 1/3. To witness the original resource after recovery, retain coherent control or test fresh preparations. [Guest code and measured receipt](fragment_source_test)

![Recovery and whole-environment tests as shared coherence varies](fragment_source_test/fragment_resources.svg)
