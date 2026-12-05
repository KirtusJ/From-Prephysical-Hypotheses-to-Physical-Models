# Finite torus challenge

Use a prime d > 2, field arithmetic including division by two, and the primitive root w = exp(2πi/d). For a positive trace-one kernel ρ define

    W(q,p) = (1/d) Σ_t w^(−pt) ρ(q+t/2,q−t/2).

Conjugate symmetry makes W real. Summing over p returns ρ(q,q); summing over q gives the probability of momentum p in the basis with components w^(px)/√d. Fourier inversion gives ρ(q+t/2,q−t/2) = Σ_p w^(pt) W(q,p). Thus the change of representation loses no information. Positivity of ρ requires additional constraints on a proposed phase-space array. Positivity of the array itself need not hold.

Multiplication by w^f(x) adds f(q+t/2)−f(q−t/2) to the Fourier exponent. For f(x) = bx²/2+ax+c, the increment is (bq+a)t. Hence W_after(q,p) = W_before(q,p−bq−a). This is the pullback by the inverse of the classical momentum shear. A drift in position requires a momentum-diagonal quadratic unitary. With the stated momentum basis the analogous momentum phase w^(−bp²/2) gives the forward position drift q ↦ q+bp. Swapping Fourier signs or reversing kernel indices changes the sign assignment. An ordinary half-integer phase on integer representatives can fail at the periodic boundary.

For f(x)=ax³ and a nonzero, the symmetric difference is 3aq²t+at³/4. The initially uniform *coherent* wave has W(q,p)=δ(p,0)/d. A q-dependent deterministic kick would leave one momentum per q, forcing the conditional Fourier factor to be a linear character of t. For primes d ≥ 5, t³ cannot agree with a linear polynomial for every t: their nonzero difference has degree three, strictly below d. In d=3, x³=x as a function; the unitary instead gives the ordinary kick by a. The formal derivative 3ax²=0 misses that kick. In d=2 this definition has no midpoint inverse. A spatially uniform incoherent mixture I/d commutes with the pulse and cannot witness the effect.

## A readout at d=5

Prepare the zero-momentum wave, apply w^(x³), and measure momentum. At p=0 the amplitude is (1/5) Σ_x w^(x³)=0 because cubing permutes the field. The derivative-kick model p=3q² predicts p=0 with probability 1/5. The identity pulse supplies a positive control with p=0 of probability one; a linear phase w^x gives p=1 with probability one, testing sign and orientation. A numerical direct sum gave quantum momentum probabilities (0, 0.523606798, 0.2, 0.2, 0.076393202) within roundoff. Any fixed kick from five equally weighted q values gives integer multiples of 1/5, excluding all such kicks from the same momentum histogram. This prediction assumes independently calibrated preparation, phase, and Fourier measurement. No measured counts are supplied.

At q=0,p=2 the phase-point value is −√5/25. It can be reconstructed as 1/5 times the mean of the displaced parity observable (Aψ)(x)=w^(2p(x−q))ψ(2q−x), using independent preparations. This is a signed expectation. The direct position histogram stays uniform before and after the kick. A sequential sharp position then momentum measurement destroys the phase correlations used in the prediction.

## Scope

Quadratic covariance supplies an exact finite symplectic transport law. For a nonnegative initial W and measurements with classical response functions this has an ensemble interpretation. Covariance also transports signed W by permutation, so it cannot establish classical joint probabilities for every input. A continuum derivation would require a specified sequence of physical scales, states, observables and time intervals with a convergent evolution law; none follows from the finite identity. The local displaced-aperture construction in “A displaced aperture prepares two rested classical arrivals and suppresses fair counting” studies a separate scaling and ring walk. “Testing detector orientation at one clock with a cubic phase” uses two rails and does not test the five-site pulse. The present argument concerns this representation, initial preparation and deterministic-kick model. It establishes neither an exhaustive physical ontology nor an exclusion of all hidden-variable models.
