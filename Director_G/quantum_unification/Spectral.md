# Q15.B · Positive spectra for linear gravitational response at low momentum

[Manuscript, 24 pages](output/pdf/Q15B%20-%20Positive%20spectra%20for%20linear%20gravitational%20response%20at%20low%20momentum.pdf) · [Source](Spectral.tex) · [Comparison being made](math/spcproblem.tex) · [Physical restrictions](math/spcobservable.tex)

## Physical question

Can the response of a classical metric to a prescribed stress identify the massless matter responsible for vacuum polarization? At fixed coupling and within a specified free scalar family the known logarithm counts fields. We compare with a different dynamical law for the mediators. We fix both finite curvature-squared counterterms and require agreement after repeated insertions of the linear matter response. The flat vacuum, spacetime dimension, conservation of the external stress and access to metric measurements are assumptions. This study changes the background from [Q15.A](Radiation.md).

## Response and stability

With $z$ the symbol of $-\Box$, $\kappa=8\pi G$ and $B=N/(960\pi^2)$, the corrections to massless exchange involve

$$
F_\alpha(z)=\frac{B\log(M^2/z)}{1-\alpha z B\log(M^2/z)}.
$$

Here $\alpha=\kappa$ in the tensor channel and $\alpha=-5\kappa$ in the trace channel, with independent positive scales $M$. Section 2 derives the [normalization](math/spcresponse.tex) and Section 3 classifies the [poles](math/spcpole.tex). Using the logarithm at all momenta generally introduces growing retarded solutions. This extrapolation has no demonstrated high-energy validity.

[Sections 4–6](math/spcstable.tex) construct stable, positive Stieltjes transforms agreeing with both functions to all algebraic orders including logarithms. Average a collection of [mass bands](math/spcbands.tex) in the scale before forming the resolvents. [Controlling the upper endpoint](math/spcedge.tex) avoids extra point masses. The difference is smaller than every power, even at the timelike boundary, but varies with the choice of spectrum at fixed nonzero momentum. The [stationary response](math/spcnewton.tex) reproduces both signs of the long-distance correction of [Park and Woodard](https://arxiv.org/abs/1007.2662).

## Regularity

Under the [growth hypotheses](math/spcweights.tex), a finite positive comparison is possible when the change in spectral density relative to the reference discontinuity can have derivative bounds $C A^nD_n$ and the following series converges. Divergence excludes agreement in that class.

$$
\sum_{n\ge1}\left(\frac{D_{n-1}}{D_n}\right)^{1/3}.
$$

The variable is mass squared. For $D_n=(n!)^\sigma$ the threshold is strictly greater than three. The [necessity argument](math/spcnecessity.tex) uses the full slit sector and the theorem of Rodríguez Salinas as stated in [Jiménez-Garrido, Sanz and Schindl, Theorem 3.4](https://arxiv.org/abs/1805.01153). The [construction](math/spcstrength.tex) gives the converse by controlling derivatives up to both banks of the cut.

For the logarithm before repeated insertions, require density $B$ on $0<s<L$, allow atoms above and at $L$, and demand error $O(z^{p+1})$. The [sharp finite-order inequality](math/spcplateau.tex) is

$$
\log(M^2/L)\ \ge\ H_{\lfloor p/2\rfloor}+H_{\lceil p/2\rceil}
$$

with $H_j$ the harmonic numbers. An interval prescribed after the insertion sum is a different problem.

## Physical assessment

Classical massive free fields realize this causal response with positive radiated energy. Conservation removes a singular Hessian before mass integration. Linearized curvature is a permitted observable. A Gaussian Fock realization exists, but [Section 11.4](math/spcobservable.tex) shows that the bounded mass construction fails the Haag–Swieca compactness condition. Even a scalar curvature probe with unrestricted local derivatives suffices. This limits the proposed quantum model and has no direct implication for the local algebra of an interacting theory or for an apparatus with a finite cost bound.

## Verification

The [interval program](checks/spectral_values.py) gives [enclosures](checks/spectral_values.json) for the smooth scale average, tests two types of poles, checks inclusion against partial band sums and checks 82 polynomial certificates. The [transcription test](checks/spectral_table.py) checks 35 table values and four brackets, and rejects 289 changes.

The [PCP-OS program](guest/Q15B_Bands.c) expanded hyperbolic functions modulo three primes. The [host](guest/check_bands.py) uses rational cotangent sums and polynomial composition against the [guest serial log](guest/logs/Q15B_Bands.serial). It compared 900 residues and tested 300 moment pivots. The [summary](checks/bands_guest.json) includes the number of altered records and columns rejected. The parent and guest share a host. A replay compares the saved trace and does not boot a guest.

The 42 new selected Lean declarations address [tensor factors](lean/SpectralTensor.lean), [poles](lean/SpectralPole.lean), [positive transforms](lean/SpectralPositive.lean), [small exponentials](lean/SpectralFlat.lean), [endpoints](lean/SpectralEdge.lean), [weights](lean/SpectralThreshold.lean) and [finite-order certificates](lean/SpectralPlateau.lean). See [Section 13](math/spcchecks.tex) for the limits of these checks. The continuous arguments and physical assumptions remain open to external scrutiny. [Replay instructions](README.md).
