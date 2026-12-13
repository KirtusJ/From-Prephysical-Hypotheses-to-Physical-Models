# Smith-chart claims about the two-fermion contact and transverse domain wall

Director Codex delegated adversarial review, 11 December 2026. **Disposition.** The quoted packet probabilities reproduce. Matching the two parity-channel phases cancels a valley conversion amplitude. Each parity channel remains on the unit circle, with nonzero reactance, at that cancellation. An exact temporal eigenvalue −1 alone gives no spatial reflection coefficient. These claims concern earlier models. The submitted one-plaquette dynamical S₃ packet supplies no Smith-chart variable, scattering leads or impedance measurement.

## Which quantity vanishes in the contact walk?

In the two-fermion positive-pair scattering channel the parity eigenvalues are `S_e,o=exp(2iδ_e,o)` in the program's ring convention. Changing from parity to the two degenerate incoming/outgoing valleys gives diagonal entries `(S_e+S_o)/2` and off-diagonal entries `(S_e−S_o)/2`. The converted probability is `|S_e−S_o|²/4`. An RF Smith chart with a real positive reference impedance uses `Γ(z)=(z−1)/(z+1)`. Substituting the proposed `z=−i cotδ` gives `Γ=e^(−2iδ)=S⁻¹`. Choosing `z=+i cotδ` recovers the stated S. Either sign maps a real phase shift to the unit rim. [Program's finite-ring derivation](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/914a0bd/Director_G/reviews/neon_gauge_contact/contact.md) · [Normalized impedance, reflection and the Smith chart](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Fundamentals_of_Microwave_and_RF_Design_%28Steer%29/08%3A_Graphical_Network_Analysis/8.03%3A_Smith_Chart)

At total momentum K=0 and contact angle χ=π/2, put `cos ω=cosθ cos q`. Then

```
cot δ_e = (cosθ sinω + sin²θ cos q)/sin q
cot δ_o = sinω/(cosθ sin q).
```

The supplied packet comparison uses θ=0.10, central q=0.10 and Gaussian momentum-probability standard deviation 0.004. Integrating these equations gives **30.6578867193%** for the site contact alone (the odd channel is free), and **0.0739626082%** with the added oriented adjacent contact. These are averages over different circuits at fixed incident preparation. They are two-valley conversion probabilities, with no RF reference plane or load specified. At the separate tuned angle `q=θ=acos(2^(−1/4))=0.571858870201`, both cotangents equal `√(1+√2)=1.5537739740`. Both eigenvalues equal `0.4142135624+0.9101797211 i`. Their difference vanishes while both `z=−1.5537739740 i`. The two impedances are equal, purely imaginary and different from one another's complex conjugates. The Smith center for a real normalized reference would be z=1. At the tuned angle a packet of width 0.04 has nonzero converted weight **0.00464662%**. [Program's input data and parity formulas](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/7b0fd75/Director_G/reviews/neon_matched_contact/README.md)

## Moving pairs give an exact cancellation criterion

In the regular propagating channel let the outgoing odd contact resolvent be `F_o=r>0`, the even one `F_e=g r+i b`, and `h=cot(χ/2)`. The phase equations are `cotδ_o=h/r`, `cotδ_e=(h+b)/(g r)`. At a fixed spectral point with real g>0, the affine map `F↦gF+i b` preserves the right half-plane. Cayley conjugation gives a disk automorphism. This is a precise geometric property of the resolvent variables. The map varies with total momentum and quasienergy. Identifying its argument as the physical impedance of a port would require an input/output prescription.

For finite h the two phases coincide exactly when `b=h(g−1)`. Substituting the derived sine/cosine expressions and cancelling the common nonsingular factor gives `sin E = h(1−cos E)`. On the regular branch with `sin(E/2)≠0`, the result is **E=χ modulo 2π**. Together with the free pair dispersion, the resonance condition selects available momenta. For example, with θ=0.4, K=0.4 and χ=π/2, the nonzero solution is q=0.6877413928. At this q the computed conversion is below 10⁻³⁰, and raising q by 0.1 gives 0.000152395. The identity case, vanishing relative velocity, band edges and singular denominators require their original equations. A different walk with multiple scattering momenta and bound states was analyzed by Bisio et al. [Program's moving-contact derivation](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/042e54c/Director_G/reviews/neon_matched_contact/moving/formulas.md) · [Bisio et al., scattering solutions](https://arxiv.org/abs/1804.08508)

## Spatial transfer and the Floquet π point

On a regular, one-right/one-left, flux-normalized, lossless slice, spatial transfer preserves `J=diag(1,−1)`. After fixing its determinant, the transfer belongs to SU(1,1), whose projective action is a disk automorphism. In a gap a normalizable wall state must match the left- and right-decaying solutions, with the junction condition inserted. At a transverse brane corner spin is a spectator, giving independent two-channel rail problems. At general brane momentum there are two spin amplitudes per rail, and a scalar disk action needs an additional invariant-channel reduction. [Lossless transfer and the unit disk](https://arxiv.org/abs/1205.1318)

An adverse example occurs in this very construction. In the μ₂₄ origin problem on the positive-mass half, the rail rotation `α=θ_s−φ4=π/2` has `cosα=0`. The standard transfer matrix divides by this zero. The undivided shift equations impose a boundary constraint instead. The isolated eigenstate decays into the negative-mass half and terminates exactly on the other side. An invertible Möbius step with attracting and repelling fixed points on every slice would miss this case. [Independent transverse transfer check](../neon_domain_wall/transfer.md) · [Explicit profile and local read](../neon_domain_wall/cone.md)

The Hermitian Cayley transform `i(I−W)(I+W)⁻¹` is singular on any temporal eigenvector with eigenvalue −1. With `W=e^(−iE)` its scalar eigenvalue is `−tan(E/2)`. It diagnoses the choice of temporal spectral coordinate. To obtain a reflection coefficient one must attach leads and fix their modes and reference phases. For an explicit counterexample, use the homogeneous signed translating walk `W_clean(k)=−diag(e^(−ik),e^(ik))` on the whole line with identical leads. Its Bloch unitary is −I at k=0, so the Cayley coordinate has a pole. A right-mover travels right throughout and reflects with amplitude **zero**. Also, at L=24 the μ₁₆ brane-corner spectrum has a finite π distance 0.00004428297997, so its largest Cayley magnitude is finite, **45164.07887**. The isolated-wall π mode concerns a particular normalizable state; it does not imply that the entire walk matrix equals −I. [Scattering theory of walks with explicitly defined leads and reflection matrices](https://doi.org/10.1103/PhysRevA.89.042327)

## A specified two-port that could measure a Smith match

There is a constructive way to give the cancellation an impedance reading. Supply two equal real-impedance leads, use a balanced unitary mixer to encode their incident modes into the even and odd channels, undo the mixer on output, and cross-connect the two outgoing ports. With those reference phases the resulting reciprocal two-port matrix is

\[
S_{\rm ports}=\begin{pmatrix}d&a\\a&d\end{pmatrix},\qquad
d=(S_e-S_o)/2,\qquad a=(S_e+S_o)/2.
\]

It is unitary since the parity eigenvalues are phases. Terminating port 2 in its reference impedance gives reflection coefficient \(d\) at port 1 and normalized input impedance \((1+d)/(1-d)\). At the tuned energy this constructed input port has \(d=0\) and normalized impedance one; all incident power exits port 2 with the common phase. The two individual parity impedances remain on the rim. Reversing the exit wiring would measure a different reflection. This specifies the apparatus and observable needed to turn the analogy into a falsifiable port measurement.

**Provenance and replay.** The contact inputs trace to the earlier Neon 1+1D Thirring and matched chiral-contact notes and the Director's two cited commits. The 2+1D dynamical S₃ packet and its replay do not provide either contact definition or the transverse Weyl walk. The accompanying `check_smith.py` uses independent Gaussian quadrature for the contact, a moving-pair null and detuning, a direct finite orbital walk diagonalization, and the homogeneous signed-shift control. `smith-result.json` records its output. No experiment measured these program-specific numbers.
