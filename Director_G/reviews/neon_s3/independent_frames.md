# Certifying four-fragment entanglement without aligned label frames

**Question.** The preceding two-basis GHZ witness needs a shared orientation of the three local labels. Suppose each of four fragment sites instead has an independent, unknown S₃ permutation frame. Which entanglement claims can be tested using only operations invariant under those local permutations? The candidate source is σᵥ=v|C⟩⟨C|+(1−v)Σⱼ|jjjj⟩⟨jjjj|/3 with |C⟩=Σⱼ|jjjj⟩/√3. Copies stored at any one site must experience the same local frame during a collective operation. No shared orientation between different sites is required. [Aligned-frame baseline](fragment_resource.md)

## Why one copy cannot certify an unrestricted source

On one qutrit the permutation representation splits as the trivial line plus one standard plane. Averaging an arbitrary operator over S₃ preserves the trace weight in each sector and replaces the state there by the normalized projector. This is a local measure-and-prepare channel. Twirling independently at all sites therefore yields a fully separable state for every input. Every one-copy measurement invariant under the four independent transformations has identical probabilities on the input and this separable surrogate. Such readings can still estimate a parameter of a trusted source family. They cannot certify entanglement against arbitrary sources. This conclusion assumes no external frame carriers or prior entanglement supplied to the detector. [Reference frames and superselection rules](https://arxiv.org/abs/quant-ph/0610030)

## Two copies expose a local invariant qubit

At each site coherently project its two stored qutrits onto the space spanned by E=Σᵢ|ii⟩/√3 and D=Σᵢ≠ⱼ|ij⟩/√6. These are the uniform vectors of the equal- and different-label orbits. Each vector is fixed by any simultaneous local permutation. Keep a neutral success flag without learning whether the state was E or D. The all-site success event is heralded before selecting a logical measurement.

For σᵥ⊗σᵥ the surviving state is supported on |E⟩⊗⁴ and |D⟩⊗⁴. Its unnormalized matrix in that order is

$$\frac1{11664}\begin{pmatrix}
48+96v^2 & 48v+24v^2\\
48v+24v^2 & 6+12v+18v^2
\end{pmatrix}.$$

The success probability is (9+2v+19v²)/1944. Conditional fidelity to the balanced logical GHZ state is ½+(8v+4v²)/(9+2v+19v²). At full coherence the yield is 5/324 and the fidelity is 9/10. At v=0 the yield is 1/216 and fidelity is ½. The fidelity exceeds the biseparable ceiling of ½ for every v>0 in the ideal model.

A successful local filter cannot create genuine four-party entanglement from a biseparable input **across the four parties of the two-copy block**. This certifies the block when the measured conditional fidelity exceeds ½. Arbitrary biseparable states can activate genuine multipartite entanglement across multiple copies; the block test alone does not establish that an unrestricted individual copy is genuinely four-party entangled. [Activation of genuine multipartite entanglement](https://arxiv.org/abs/2106.01372)

## A separate test of the original preparation

Assume independent, identically prepared copies of an unknown state ρ. Define P=tr ρ². For one side A of a bipartition define pₐ=tr ρₐ² and tₐ=tr ρₐ³. Use two experimental settings on fresh blocks:

1. On two copies, each site measures the local swap. Products of the reported signs estimate P and every marginal purity pₐ.
2. On three copies, each site measures the eigenvalue of the local three-cycle. Multiply the complex eigenvalues on the chosen sites and take the real part **after** the multiplication to estimate tₐ. The copy order and cycle direction must be coordinated.

The local permutation of *copies* commutes with every common change of *label frame* at that site. Both tests use all trials and require coherent local memory. The measurement identities follow by contracting a permutation cycle against a tensor power of ρ. [Direct estimation of density-operator moments](https://arxiv.org/abs/quant-ph/0203016)

A biseparable state is a mixture of pure states that may be product across different cuts. For a component |a⟩|b⟩ across A and its complement B, its overlap with ρ is bounded by ⟨a|ρₐ|a⟩ and also by ⟨b|ρᵦ|b⟩, by positivity. Average these overlaps with the decomposition weights to obtain P. It follows that P is at most the largest, over cuts, of the smaller of the two marginal largest eigenvalues. This argument allows the cut to change between mixture components.

Each largest eigenvalue L obeys L≥pₐ and

$$t_A-p_A^2=\sum_i\lambda_i(\lambda_i-p_A)^2
\ \geq\ L(L-p_A)^2.$$

Consequently an observable ceiling for biseparability is the maximum over cuts of min(Bₐ,Bᵦ), where Bₐ=pₐ+√[(tₐ−pₐ²)/pₐ]. A statistically resolved P above that ceiling certifies genuine multipartite entanglement of the **individual iid preparation**. The witness is sufficient; failure is inconclusive.

For σᵥ all proper marginals have pₐ=1/3, tₐ=1/9. The ceiling is exactly 1/3, while P=(1+2v²)/3. This detects every v>0 at exact precision without assuming a repetition-code input when applying the criterion. At v=0.05 the margin is only 1/600; finite data require uncertainty bounds on the moments, especially the square-root term near zero. [Independent marginal spectra and biseparable-mixture control](frame_moments.py)

**Counterexample to dropping iid.** Draw a random local permutation independently at each site, once per block, and apply those same four permutations to every copy in that block before delivery. All local replica-permutation statistics are unchanged, yet the one-delivery marginal averaged over the random frames is the fully separable local twirl. Here the source has deliberately correlated the copies; a stable, unknown measurement frame on an iid source is a different premise. Fresh blocks, temporal stability within each local measurement and control of preparation correlations are part of the interpretation.

## Computational check

Lean 4.19 checked the filter matrix polynomial, threshold and marginal-moment comparison on the host. The PCP-OS C program summed the projected two-copy density terms and emitted the following SVG. An independent NumPy matrix replay matched both observables at 49 visibilities after rounding to one part per million. The guest transmitted the figure over serial. [Filter proof](frame_filter/FrameFilter.lean) · [Moment inequality](frame_filter/MomentCap.lean) · [Guest receipt](frame_filter/verification.json)

![Two-copy heralding probability and conditional GHZ fidelity as coherence increases](frame_filter/frame_free.svg)
