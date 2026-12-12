# What biased susceptibility measures when excited sites interact

The [independent-site relation](../README.md) predicts a short-time exchange probability from the curvature of an equilibrium susceptibility. Its equal transition energies are essential. If they split, two phase-resolved static measurements still determine an exact quantity: the inverse-energy-weighted strength for adding a second excitation. A pulse of known duration tests different weights on those same energies.

### Premises and measurement

Take the finite hard-core sites of the previous review with a unique vacuum at energy zero. Assume number conservation, a positive gap to all other states, and a common one-excitation energy ω. Permit an arbitrary positive Hamiltonian H₂ in the two-excitation sector. Use the same normalized port operators for field preparation, readout and probe exchange. Write |a⟩=Bₐ†|0⟩, r=⟨a|b⟩ and |ab⟩=Bᵦ†Bₐ†|0⟩. The raising operators commute on different sites and square to zero on each individual site. The two-excitation eigenstates of energy Δⱼ have strengths wⱼ=|⟨j|ab⟩|².

Apply static fields x at A and y at B. The B field couples to exp(iφ)Bᵦ†+exp(−iφ)Bᵦ. On a fresh equilibrium preparation define χ_BB(x;φ) as minus the second derivative of ground energy with respect to y at y=0. Measure the curvature with respect to x at x=0. Average the two curvatures for φ=0 and π/2, calling the result K. Rotating this quadrature needs coherent control and a common amplitude calibration. A purely electrostatic device with access to only one quadrature cannot automatically implement this protocol. Sum-over-states nonlinear response and its dependence on transition energies are standard. [Orr and Ward](https://doi.org/10.1080/00268977100100481)

### Derivation

Let |v⟩=x|a⟩+y exp(iφ)|b⟩ and |w⟩=(xBₐ†+y exp(iφ)Bᵦ†)²|0⟩. Perturbative elimination of the excited sectors gives the fourth-degree correction to the vacuum energy,

$$E^{(4)}=\|v\|^4/\omega^3-\langle w|H_2^{-1}|w\rangle/\omega^2.$$

The second term follows the route vacuum → one → two → one → vacuum. The first is the normalization correction from returning to the vacuum. Higher-number sectors require at least six field insertions. This expansion concerns the isolated ground energy under weak bias.

The coefficient of x²y² in the first numerator is 2+4[Re(exp(iφ)r)]². The second numerator contributes 4⟨ab|H₂⁻¹|ab⟩ plus an interference term between the twice-A and twice-B preparations. That last term changes sign when φ increases by π/2. Multiplication by −4 converts the coefficient to the mixed fourth derivative with the susceptibility sign. Averaging yields

$$K=-8(1+|r|^2)/\omega^3+16M_{-1}/\omega^2,\qquad M_{-1}=\sum_j w_j/\Delta_j.$$

The short-time exchange coefficient R is Σwⱼ. The static experiment fixes R exactly if there is a single known accessible energy Δ, since R=Δ M₋₁. If the accessible energies lie in [Δ_min,Δ_max], the valid interval is Δ_min M₋₁≤R≤Δ_max M₋₁. M₋₁ is nonnegative, giving an immediate calibration consistency test. The earlier independent-site result for real ports used a single in-phase quadrature. Its curvature and this two-quadrature average are distinct observables even in the equal-energy limit.

An independent exact calculation with complex profiles and a nondiagonal interacting sector gives unequal single-quadrature readings and reproduces their predicted mean. The PCP-OS guest also evaluated 205 rational quantities in a two-site example. At two-excitation gaps 1, 2 and 5 the curvature is 8, 0 and −4.8, with exchange strength one throughout. [Exact recursion](phase_cycle.md) · [Guest calculation and plot](guest/README.md)

### A pair of carriers the static check cannot distinguish

Let ω=1 on three sites. Port A excites only site 1, and B only site 2. Start both models with the same free number Hamiltonian. Keep it in the first. In the second, give (|12⟩+|13⟩)/√2 energy 3/2 and (|12⟩−|13⟩)/√2 energy 3; leave their orthogonal complement unchanged. The extra interaction is confined to the two-excitation sector. Both models have r=0, R=1, M₋₁=1/2 and K=0. All vacuum linear spectra and one-excitation gate evolutions agree. In the split model the two nonzero strengths are each 1/2. Thus those calibrations do not identify the spectrum needed by a finite-duration probe.

Prepare |a⟩ and a fresh excited probe of gap ν. Apply a weak exchange of strength κ for a square pulse of duration τ. First-order transition amplitudes, summed over orthogonal final carrier states, give

$$\lim_{\kappa\to0}\frac{P_{\downarrow}}{\kappa^2}
=\tau^2\sum_j w_j\,\mathrm{sinc}^2[(\Delta_j-\omega-\nu)\tau/2],\qquad \mathrm{sinc}(x)=\sin(x)/x.$$

At ν=1 and τ=4π the unsplit transition is resonant. Both split transitions lie at zeros of the filter. The two limiting coefficients are 16π² and zero. For a finite κ=0.01, exponentiating the full probe–carrier Hamiltonians gives probabilities **0.01570842** and **7.10×10⁻¹⁰**, respectively. The small finite probability in the second model matters: a zero first-order amplitude is not an exact finite-coupling dark state. [Explicit Hamiltonians, finite-bias response and pulse replay](spectral_control.py)

**Disposition.** A physical comparison needs a separately measured gap and phase reference, equilibrium ground preparation for the static measurement, and pulse shape and frequency calibration for the time-domain measurement. Interactions can leave vacuum susceptibility and one-excitation coherence unchanged while altering this comparison. This constrains one possible common carrier. The Hamiltonian, control law and probability of an individual record remain stipulated.
