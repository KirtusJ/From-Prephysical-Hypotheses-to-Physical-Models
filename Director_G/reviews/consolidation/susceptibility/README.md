# What finite-frequency susceptibility measurements leave open

**Question.** Can passivity, a known total oscillator strength and finitely many exact complex response readings bound the zero-frequency response? In the scalar Lorentz model there exist fixed data for which the compatible static responses have no upper bound. This is an identifiability result. The argument uses a calibrated field and a physical frequency scale from the outset.

**Givens and stipulations.** Choose frequency units, a scalar linear time-invariant response, zero high-frequency background, positive squared resonance frequencies b and nonnegative strengths f. With the exp(−iωt) convention, set s=ω²+iγω and χ=Σ f/(b−s). A common γ>0 gives damped causal poles and positive absorption for every real ω>0. With γ=0 use the retarded lossless limit away from resonance. The known total strength constrains the leading high-frequency term. The static susceptibility is Σ f/b. These are established dielectric-response assumptions. The sum rule and the static Kramers–Kronig relation weight the absorption spectrum differently. [Dressel and Grüner, chapter 3](https://www.pi1.uni-stuttgart.de/img/head_of_institute/DresselGruner.pdf#page=79) · [Lorentz oscillator and oscillator strengths](https://archive.nptel.ac.in/content/storage2/courses/115101007/modules/P1M3/lec1/1.3.html)

### Three positive modes and two exactly transparent probes

Choose squared resonances a, 2 and 8 with 0<a<1. Take the response

$$\chi_a(s)=\frac{(1-s)(4-s)}{(a-s)(2-s)(8-s)}.$$

The strengths are (1−a)(4−a)/[(2−a)(8−a)], 1/[3(2−a)] and 14/[3(8−a)]. They are positive and sum to one. Every model gives zero at ω=1,2 in the lossless convention, while χ(0)=1/(4a). Changing a from 1/2 to 1/32 changes the static response from 1/2 to 8. A lower resonance bound b≥b_min>0 would instead imply χ(0)≤Σ f/b_min. The counterexample locates a missing physical assumption.

[Lean 4.19](Response.lean) checked the four real identities throughout 0<a<1. The PCP-OS guest summed all three modes with signed rational arithmetic for 31 choices of a. Independent evaluation of the factored transfer function matched all 93 outputs. [Scientific receipt and replay](guest/README.md)

![Static response and two transparent frequency probes in the three-oscillator model](guest/susceptibility.svg)

### The ambiguity survives absorption and calibrated complex readings

Fix any finite nonempty set of distinct positive probe frequencies ω₁,…,ωₘ and a common damping γ>0. Let sⱼ=ωⱼ²+iγωⱼ and N(s)=∏(s−sⱼ)(s−s̄ⱼ). Choose 2m+1 distinct fixed positive squared frequencies bₖ above a fixed a_max>0. For 0<a≤a_max form the *difference* of two responses

$$H_a(s)=\frac{N(s)}{(a-s)\prod_k(b_k-s)}.$$

Its residues in the convention 1/(b−s) sum to zero because it decays as 1/s². It vanishes at every probe. The soft-mode coefficient N(a)/∏(bₖ−a) is strictly positive. Each hard-mode coefficient is N(bₖ)/[(a−bₖ)∏_{j≠k}(bⱼ−bₖ)] and has bounded magnitude over the whole interval. Choose a *fixed* baseline on the hard modes with each strength larger than that bound. Adding Hₐ to this baseline yields strictly positive strengths throughout, the same total strength, and the same full complex responses at all probes. Meanwhile the static increase Hₐ(0)=N(0)/[a∏bₖ] diverges. Every member with a>0 is stable. The class has no uniform lower relaxation rate. The constructed data have positive absorption at all probes.

The [exact symbolic control](damped.py) takes γ=1, ω=1,2 and hard squared frequencies 2,3,5,6,8. It checks equality of complex readings, positivity and conservation of strength. At a=1/n the static excess over the fixed baseline is n/36. This is an existence construction for each finite probe design. A particular measured data set can have tighter bounds through additional constraints. A measurement with finite bandwidth integrates a different kernel and needs a separate analysis.

**Consequence for the prephysical claim.** A predictive bridge would have to supply, independently, a clock and field normalization, the coupling to the measured dipole and control of unresolved low-frequency spectral weight. Reproducing a finite probe panel and its sum rule still permits the incompatible static responses exhibited here. No empirical spectrum has been fitted in this test.
