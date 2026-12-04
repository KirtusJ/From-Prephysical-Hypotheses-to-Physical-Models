# Calibrating an interference phase against a fall distance

Can a quantum interference record and a mechanical trajectory use the same force, clock and rods at fixed action? Consider a uniform force on a one-dimensional particle. The two-pulse-interval phase measures a **recoil average of the second difference of position**. For quadratic kinetic energy this gives the Newton value exactly. For the reciprocal nearest-neighbour kinetic energy already used here it generally differs from the trajectory at the midpoint recoil. Both predictions can be calculated without fitting a separate acceleration to either read. [Origin and limits of the hopping generator](continuum_flight.md)

## Physical contract and derivation

Supply an infinite line or infinite lattice of pitch a, an elapsed-time clock, a position read X, and a Hamiltonian E(P)−FX with constant force F. Write ħ for the fixed dimensional action. Use a smooth dispersion E and v=E′ on the occupied momentum range. On the lattice, momentum is understood modulo 2πħ/a and E is smooth and periodic. An infinite lattice avoids defining a globally linear potential on the periodic ring. A finite ring needs its own bound on cut and wrap effects for this experiment.

Prepare matched ensembles with initial momentum near p. The trajectory read uses independent launches at 0, T and 2T; those measurements need not disturb any later flight. Define d(p)=x(2T)−2x(T)+x(0). Since the momentum translates by Ft, the velocity is v(p+Ft). Thus

    d(p) = ∫₀ᵀ [v(p+FT+Fs) − v(p+Fs)] ds.

The identity also gives the **mean-position** second difference after averaging d over the input momentum law. In momentum representation X=iħ∂ₚ and (i/ħ)[E(P),X]=E′(P), so this expectation statement requires finite initial position moments and no assumption of a point trajectory. Position bins and spatial spread need separate bounds for a single-launch trajectory claim.

For the fringes supply instantaneous coherent path splitting, interchange and recombination at 0, T and 2T. Choose one output port. Relative to the unshifted free-fall momentum, path A carries recoil q=ħk during the first interval; path B carries q during the second. The paths have the same final momentum. Pulses translate momentum with specified phases; subtract their independently known constant phase combination and scan the terminal phase. Along a momentum characteristic the free phase is −∫E dt/ħ. With the convention A minus B, and ΔE(u)=E(u+q)−E(u), this yields

    φ(p) = (1/ħ) ∫₀ᵀ [ΔE(p+FT+Fs) − ΔE(p+Fs)] ds,
    φ(p)/k = ∫₀¹ d(p+u q) du.

The second line follows by integrating E′ over the recoil interval. It holds for either sign of nonzero q. For a normalized momentum density f the measured complex fringe is ∫ f(p) exp(iφ(p)) dp, under ideal balanced readout and no additional path records. Its argument can differ from the mean phase; matching final momenta alone does not guarantee contrast. In particular, a phase gradient separates the packets in position. Clock scans or a small-force reference are needed to unwrap the phase. This protocol supplies pulse momentum, path erasure and the square-law pointer. No pulse synthesis on the finite issued walk is established here.

## Two dispersions on the same calibration

For E=p²/(2m), d(p)=FT²/m, so φ=kFT²/m for every initial momentum. The result holds at fixed ħ, finite recoil and finite T. The initial momentum distribution leaves the ideal visibility at one. Both records depend on F/m. Assigning the same acceleration to a separate falling material additionally requires a universality hypothesis and control of the local field.

For E=ħ²[1−cos(ap/ħ)]/(ma²), put b=aFT/ħ, c=aq/ħ=ak and sinc(z)=sin(z)/z with sinc(0)=1. Direct integration gives

    d(p) = (FT²/m) sinc²(b/2) cos(a(p+FT)/ħ),
    φ(p)/k = sinc(c/2) d(p+q/2).

Thus a trajectory prepared at p+q/2 predicts the *central incident momentum's* phase with a finite, dimensionless recoil factor. The ratio is independent of the chosen force and clock whenever the denominator is nonzero. At a velocity-curvature node both signals vanish and the ratio provides no calibration. At k=2π/a the recoil translation exp(ikX) is the identity on lattice sites: the fringe phase is zero even when the recoil-centered trajectory accelerates. This extreme control relies on independent knowledge of the optical k, rather than inferring it from its action on the sampled sites. At small |ak| the relative discrepancy starts at (ak)²/24. A bound on physical pitch would require measurement at a known nonzero signal with independently calibrated recoil and controlled systematic errors.

For an ensemble of variance σₚ² centered at p₀, the absolute error in the ideal complex fringe from using exp(iφ(p₀)) is at most sup|φ′| σₚ by the chord inequality. At a phase extremum it is at most sup|φ″| σₚ²/2. These bounds apply directly to fringe quadratures. An angle becomes poorly determined near zero visibility. A second recoil setting and a trajectory scan over p are useful since a single fitted acceleration can absorb a phase scale error. Even exact midpoint agreement for all recoils need not select quadratic energy: a cubic term makes d affine in p, for which recoil averaging is still exact at the midpoint. A separate observation of momentum-independent d/(FT²) across launch momenta and arbitrarily small force impulses would constrain E″ on that range, since d/(FT²) tends to E″(p). No claim is made outside the probed momentum range.

The trajectory read has a complementary width requirement. For either displayed band |v′|≤1/m. In the Heisenberg picture X(t)=X(0)+∫₀ᵗ v(P+Fs)ds, so its standard deviation is at most σₓ(0)+(t/m)σₚ. This follows from the norm triangle inequality on the centered operators and the Lipschitz bound on the momentum function. On three independently prepared launches the probability of any position missing its own mean by more than r is at most Σ over t=0,T,2T of [σₓ(0)+tσₚ/m]²/r². On the remaining launches the second difference differs from its ensemble mean by at most 4r, before detector errors. A proposed simultaneous phase and trajectory tolerance must admit an actual prepared pair of widths. Separate preparations for the recoil-centered and phase runs must also have the stated momentum offset and matched widths.

The [independent time-integral check](check_fall_and_phase.py) compares both path phases to the two velocity integrals for positive, negative and reciprocal-lattice recoil. In units a=m=ħ=1 there is also an exact loss-of-visibility control. Put q=π, T=π²/16 and F=16/π. The two momentum components at ±π/2 have phases ±π/2; equally weighting them cancels the complex fringe. These components are ideal sharp-momentum limits. Narrow normalizable packets can approach the cancellation while having large position width. Averaging the unwrapped phases would incorrectly return a definite zero fringe angle.

## External observation and open obligations

Peters, Chung and Chu compared a laser-cooled atom fountain with a falling-corner-cube gravimeter at their laboratory. They report an absolute atomic uncertainty of about three parts in a billion in their Nature article. Their comparison included a height correction; the two instruments interrogated different bodies. It establishes a physical example of comparing interference and fall measurements of local acceleration. It does not measure the same-atom recoil-centered trajectory or the two-recoil ratio derived above. No bound on a follows here from their quoted uncertainty. [Primary publication](https://www.nature.com/articles/23655) · [Authors' apparatus and comparison](https://s3.cern.ch/inspire-prod-files-9/99ad9b9db1776a0d120afcb025ce9dbb)

P7–P11 still require identifying the pulse and force couplings, common spatial and temporal references, recoil preparation, detector and force-gradient errors, and native implementation. Inferring a single packet's classical record also requires localization and a position-resolution budget. The stipulated classical force carries no dynamical gravitational degrees of freedom. The gravity-construction obligations remain separate. [Independent gravity models](gravity.md)
