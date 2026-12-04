# A scalar clock for quantized homogeneous volume

**Research question.** Does the classical flat Friedmann constraint, together with the choice of a scalar clock, determine a probability law for a volume reading? Two self-adjoint quantizations of the same classical principal symbol give distinct clock-dependent volume distributions. One admits an exactly transported family. The construction quantizes a gravitational degree of freedom after symmetry reduction. Its assumptions have no standing as prephysical primitives in the [ontology gate map](../ontology_gate_map.json).

## Givens and choices

Take classical Einstein gravity with Newton constant G>0, a homogeneous minimally coupled massless real scalar φ, zero cosmological constant and a flat isotropic spatial three-torus. Choose units c=1. V is the **whole torus's** positive proper volume; homogeneous shear, gravitational waves and scalar gradients are excluded. Let p_V, p_φ be canonical momenta. With the usual lapse the Hamiltonian constraint is

    C = −6πG V p_V² + p_φ²/(2V) = 0.

This follows by Legendre transformation from L=−(dV/dt)²/(24πG N V)+V(dφ/dt)²/(2N). Choose a fixed positive volume V_ref and put x=log(V/V_ref), p_x=V p_V, κ=√(12πG), τ=κφ, p_τ=p_φ/κ. The canonical one-form becomes p_x dx+p_τ dτ. Multiplication by 2V/κ² gives p_τ²−p_x²=0 on V>0. On the sheet p_τ=−|p_x| the reduced generator is |p_x|. On p_x>0, dx/dτ=1. Reversing the momentum reverses the slope. For p_φ=0 the scalar fails as a clock; that classical solution is outside this reduction. The densitization precedes quantization. Nothing here proves that the two operations commute.

The quantum hypotheses are complex linear amplitudes, ħ>0, the Schrödinger representation for x, a choice of positive generator for scalar-time evolution, a physical inner product and Born probabilities for position bins at a specified clock reading. The inner product and the record prescription are supplied. This is a reduced Schrödinger quantization. A separate equivalence to another physical inner product would require a unitary map of its observables. The massless-scalar clock and contrasting singularity behavior in Wheeler–DeWitt and loop quantizations are developed by Ashtekar, Corichi and Singh. Their loop construction changes other ingredients and has its own generic bounce result. [Original paper](https://doi.org/10.1103/PhysRevD.77.024046)

## Two stipulated quantizations

**Flat measure.** At one clock slice take L²(ℝ,dx). Quantize p_x² as the nonnegative closure of −ħ²∂²_x on smooth compactly supported functions, with domain H²(ℝ). Evolution has generator H₀=ħ|D|, D=−i∂_x, domain H¹(ℝ). In the unitary Fourier convention each mode evolves by exp(−i|k|τ). The full line in x requires no boundary condition at V=0. The relational projector for V in a Borel set B⊂(0,∞) is U(τ)† 1_B(V_ref exp(x)) U(τ) on initial data. This definition uses bounded operators and applies even if the mean volume diverges.

**Weighted measure and ordering.** For dimensionless μ∈ℝ, take L²(ℝ, exp(2μx) dx) and order the same classical symbol by the divergence expression −ħ² exp(−2μx)∂_x(exp(2μx)∂_x). Its form on compactly supported smooth functions is ħ²∫exp(2μx)|ψ′|²dx. Multiplication Tψ=exp(μx)ψ is unitary onto flat measure. Direct differentiation gives TΘ_μT⁻¹=ħ²(−∂²_x+μ²); the closure and positive square root have transported domains T⁻¹H² and T⁻¹H¹ respectively. The transformed generator has multiplier ħ√(k²+μ²). T commutes with every volume bin. Compare identical transformed initial data and the same clock and bins. A weighted measure with an operator obtained solely by transporting Θ₀ would give identical results; the stated divergence ordering is the changed physical premise. The sign of μ is invisible to these comparisons. Both generators have the same fixed-nonzero-p classical limit as ħ→0.

## Discriminating records

Choose b>0 and the normalized positive-k initial amplitude g(k)=2b^(3/2) k exp(−bk) 1_{k>0}. Its zero trace at k=0 gives a finite position variance. The transform integral ∫₀∞ k exp(−uk)dk=u⁻² gives the flat-order density

    ρ₀(x,τ) = 2b³ / [π(b²+(x−τ)²)²].

The mean of log-volume x is τ and its variance is b². The bin [τ−b,τ+b] therefore has probability 1/2+1/π for all τ. These are single-clock marginals from matched preparations; a sequence of projective reads would define another experiment. The packet has polynomial tails in x, so its mean of V_ref exp(x) is infinite at each finite τ. Retaining this outlier prevents a spurious mean-volume law. For every positive fixed threshold the probability of being below it tends to one as τ→−∞. This statement concerns a threshold in a sequence of marginals.

For the rival, differentiation of the Fourier phase in the position first moment gives d⟨x⟩/dτ=∫|g(k)|² k/√(k²+μ²) dk. This derivative is constant in τ. For b|μ|=1 the positive-k variable q=bk has mean 3/2. The strictly concave function q/√(1+q²) thus gives speed strictly less than 3/√13, whereas the flat model gives exactly one. The separation is at least (1−3/√13)|τ| in the means. Two probability measures with finite first moments and unequal means must differ on a finite interval. The analytic conclusion needs no numerical inversion. The supplied numerical control also compares the Fourier densities directly at one position; continuity converts a strict point-density separation into a sufficiently narrow interval separation. No apparatus or cosmological data were used.

**One finite-aperture witness.** Set b=|μ|=1 and τ=2. At x=2 the flat Fourier phases align. The rival phase is θ(k)=2(k−√(k²+1)), increasing from −2 to 0. Put w(k)=k exp(−k). The difference of the two densities at the center is (2/π)∬w(k)w(l)[1−cos(θ(k)−θ(l))] dk dl. All pairs contribute nonnegatively. Retain the two ordered cross terms from I=[1/4,1/2], J=[3/2,2]. Their phase separations lie between 2+√5−√13>3/5 and 2<π. Thus the cosine deficit exceeds 1/8 (the fourth-degree Taylor upper bound for cos(3/5) suffices). On I and J the integrals of w exceed 1/32 and 3/32 respectively, by using the minimum k and the minimum exp(−k) on each interval. The center density gap exceeds 3/(2048π). Each density has absolute derivative ≤8/π, since |ψ|≤2/√(2π) and |∂_xψ|≤4/√(2π) by the respective Fourier L¹ bounds. The gap therefore exceeds 1/(1024π) throughout [2−2⁻¹⁵,2+2⁻¹⁵]. The flat model assigns this named bin at least 1/(2²⁴π) more probability than the rival. This conservative analytic gap certifies a model discriminator even though a finite experiment could require many preparations and a calibrated narrow bin.

Changing V_ref to exp(δ)V_ref translates preparation and aperture by −δ, preserving both probability laws; confusing the two coordinate conventions changes the reported odds. This relabeling does not test changing the size of a fiducial cell. The whole-torus convention fixes that issue by assumption. Relative to the repository's [edge-record expansion benchmark](../candidates/edge_record_walk/cosmology.md), this model supplies a different stress-energy content and clock. A similar expansion curve alone could not select either origin.

## Classical concentration and its boundary

Choose k-space packets as smooth bumps in **p=ħk** supported in [p₀−s,p₀+s], with p₀>0 and s proportional to √ħ in fixed reference units. Translate the initial center to x₀. A fixed normalized real bump dilated to width s has Δx=O(ħ/s), Δp=O(s). For H₀ the packet translates rigidly to x₀+τ. The rival velocity is p/√(p²+ħ²μ²); for s<p₀/2 its absolute difference from one is ≤ħ²μ²/[2(p₀−s)²]. In the Heisenberg picture x(τ)=x+τ v(p) on these packets. The RMS distance from x₀+τ is bounded by the initial RMS width plus |τ| times the velocity bound. Thus at fixed clock intervals the normalized volume converges **in probability** to exp(x₀+τ) by continuity. No moment bound for exp(x) follows. The bound ceases to be uniform near p=0 or at unbounded clock intervals. The earlier broad packet with b|μ|=1 deliberately targets the sensitive low-momentum scale and is a different preparation.

## Open obligations

| Obligation | Evidence needed |
| --- | --- |
| Ordering and clock selection | Derive or independently calibrate the measure, divergence ordering, branch, clock and bin response. Reconstruct relational records with clock uncertainty and model the low-momentum preparation. |
| Physical range of the reduction | Bound the errors from shear, inhomogeneous modes and discarded gravitational constraints for a named state and observation time. Prove the comparison to the unreduced quantum dynamics under a specified map. |
| Classical correspondence | Supply rods and clocks relating V and φ to observations, absolute scales, lapse reconstruction and error estimates over the intended interval. |
| Root emergence | A common prephysical rule must select geometry, scalar matter, canonical brackets, complex amplitudes, Born weights and detector access. This reduced gravity example presupposes them. |
| External grounding | The separate [rendezvous disposition](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/293#issuecomment-7421910092) concerns a field-theoretic quantization-map and commutator problem. This homogeneous model has no radial frequency modes. The resolution-uniform commutator estimate in that study remains outstanding. |

Run `python -I -B check_gravity.py` in this directory. It compares direct quadrature of the Fourier evolution to the analytic flat-order density, tests normalization and the bin integral, checks the rival speed against the analytic bound, and tests both the matched and mismatched volume-reference shifts. The finite quadratures are regression checks. The continuum estimates above carry the mathematical conclusions.
