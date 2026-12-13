# What escapes at irrational magnetic flux?

**Candidate physical model — stipulated inputs.** On the infinite triangular lattice the three outgoing rails move east (1,0), north (0,1), and southwest (−1,−1). A site unitary mixes incoming rails; each outgoing link then contributes a phase. In the homogeneous magnetic model the site unitary is constant and the straight-link phase for displacement (h,k) from (x,y) is exp[iΦ(x+h/2)k]. The endpoint coin has east-to-east amplitude −1/3.

**Claim under review.** At irrational Φ/(2π), can the infinite homogeneous network have a stationary, square-summable state? The following argument excludes one at every flux. It gives long-time *averaged* escape. Pointwise decay at irrational flux remains a separate question.

## An exposed corner excludes compact eigenvectors

Choose the largest occupied x-coordinate X in a putative finitely supported eigenvector, and then the smallest occupied y-coordinate Y in that column. The incoming southwest rail at (X,Y) originated to its northeast, outside the support. The incoming north rail originated directly below, also outside the support. Since the eigenvalue is nonzero, both rail amplitudes vanish. The east rail must therefore be occupied. Its east-to-east transmission sends a nonzero amplitude to the east rail at (X+1,Y). There is only one predecessor for that destination rail. This contradicts the choice of X.

This part permits arbitrary static link phases and site-dependent coins with nonzero east-to-east amplitude at each site. Replacing the coin by a cyclic rail permutation removes that assumption and gives closed three-tick orbits.

## Why a square-summable eigenvector would imply a compact one

For uniform flux, ordinary y translation and magnetic x translation both commute with the tick. For a ket at (x,y), the latter translates one site east and multiplies by exp(iΦy). Hopping north or southwest from the translated site picks up exactly the extra factor exp(iΦk) required by this gauge change. Commutation with both translations suffices; they need not commute with each other.

Fix an eigenvalue λ and let P project onto its eigenspace. Magnetic covariance makes the trace d of the three-rail diagonal block of P the same at each site. If P is nonzero then d>0, since each diagonal entry is a squared norm of a projected basis vector. In a square Λ of side L let Q restrict to all 3L² rail components. The compression QPQ* is a positive contraction of trace dL². Thus the dimension of the possible restrictions of eigenvectors is at least dL²: the range of QP contains the range of QPQ*, whose rank is at least its trace.

Impose zero amplitudes on the two innermost boundary layers of the square (all sites within one lattice step of its outermost layer in the maximum-coordinate norm). For L≥5 this costs at most 3[L²−(L−4)²] scalar constraints. For large L the volume term dominates, leaving a nonzero restriction with the desired zeros. Extend it by zero off Λ. At sites more than one layer in from the exterior the eigen-equation is unchanged because all predecessors lie in Λ. At the outermost layer and off Λ both sides vanish, since the remaining support is separated from the exterior by the two zero layers. This constructs a compact eigenvector, contradicting the corner argument.

This direct unitary proof follows the volume-versus-boundary idea used in the literature on equivariant finite-range Hamiltonians. It depends on magnetic covariance only in the constant diagonal-trace step. For nonuniform fields or arbitrary disorder the corner test still holds, but this promotion to all square-summable eigenstates requires a separate argument. [Lenz and Veselić](https://arxiv.org/abs/0709.2836)

## Observable consequence

The spectral measure between any initial state and any fixed output rail has no atoms. Wiener's theorem for Fourier coefficients of measures then gives zero Cesàro mean of the squared amplitude. Summing over a finite detector region preserves the limit. In particular the fraction of ticks with return above any fixed positive threshold tends to zero. Individual late revivals and singular continuous spectrum remain compatible with this irrational-flux result. The earlier rational-flux proof gives the stronger ordinary limit through absolute continuity. [Unitary RAGE and Wiener theorem](https://repo.uni-hannover.de/server/api/core/bitstreams/eb71aa12-62d3-41f6-aae6-685cf8b5d233/content#page=193) · [Rational-flux calculation](RationalFlux.md)

## What a finite-duration flux scan can distinguish

There is also a **uniform** escape statement. Fix a finite detector projection Q and let A_N be the average of U^(−t) Q U^t for t=0,…,N−1. Its operator norm is the largest average detection probability attainable by *any* normalized preparation. As N tends to infinity this norm tends to zero uniformly over all uniform fluxes, even if the preparation and flux are chosen anew for each N.

To see this, let conjugation by U act on the Hilbert space of Hilbert–Schmidt operators. A nonzero fixed operator K would give a nonzero compact positive operator K* K commuting with U. A positive eigenvalue of K* K would then have a nonzero finite-dimensional U-invariant eigenspace, forcing an eigenvector of U. The preceding argument excludes this. The mean ergodic theorem therefore gives convergence of A_N to zero in Hilbert–Schmidt norm at each flux. For each finite N this norm is continuous in Φ: every propagated detector vector has finite support, and each amplitude is a finite sum of continuous link-phase products. The link phases in the chosen gauge are 4π-periodic, giving a compact parameter interval. Averaging the two consecutive N-tick blocks gives ‖A₂ₙ‖ ≤ ‖Aₙ‖ in Hilbert–Schmidt norm. Dini's theorem now gives uniform convergence along powers of two. For general N, split the interval into blocks of a fixed dyadic length M and a remainder: the norm is at most supΦ ‖A_M‖ + (M/N)‖Q‖. Operator norm is bounded by Hilbert–Schmidt norm. Translating the observation window conjugates A_N by a unitary, preserving the bound. The detector size and junction are fixed throughout.

For a **single rail** h, the optimal average is the largest eigenvalue of the Gram matrix of h, Uh, …, U^(N−1)h divided by N (the backward orbit yields its conjugate and has the same spectrum). At the golden-ratio flux fraction and N=48, injecting h itself gives an average of 0.08179627; optimizing over every input raises it to 0.12278548. At half flux the corresponding optimum is 0.12470514. These finite-window values include tick zero. [Numerical Gram-matrix replay](detector_window.py)

From an origin input, before step s+1 the occupied sites have |x|≤s. Changing Φ by δ changes a single link factor there by at most |δ|(s+1/2). The coin is unitary, and distinct outgoing rails propagate to distinct destination rail states. Hence the same upper bound applies to the norm of the one-step difference on that light cone. Telescoping the two evolutions gives

$$\|(U_{\Phi+\delta}^{t}-U_\Phi^{t})\psi_0\|\leq |\delta|t^2/2.$$

The absolute difference in probability of any event is bounded by the trace distance of the two pure states, at most their vector-norm difference for normalized inputs. Thus at finite resolution and fixed duration one can choose a rational approximant indistinguishable by every such measurement. This bound is sufficient and can substantially overestimate the actual difference. It concerns prescribed flux in this model; material transport and the origin of the junction law remain outside the inference.

## Finite-time check in PCP-OS

At tick 60, from a single rail-0 input, the all-rail origin returns were 0.597689 at flux fraction (√5−1)/2, 0.505408 at 3/5, and 0.593614 at 5/8. The [guest](golden_flux/irrational_guest.c) evaluates integer fixed-point amplitudes on the triangular light cone, using interval-enclosed link phases. The constant half-link phase of each southwest move can be removed because the tick and site determine the number of southwest moves. The [independent simulation](golden_flux/reference.py) retains the straight-link factors in a different gauge and evolves full complex Cartesian arrays. All 60 sampled probabilities agree after rounding to one part per million. The conservative guest error budget, including phase, arithmetic and display rounding, is 19 parts per million through tick 60. [Lean arithmetic checks](golden_flux/GoldenFlux.lean) · [Measured run receipt](golden_flux/verification.json)

![All-rail origin return at three magnetic fluxes](golden_flux/irrational_return.svg)

## Junction test for multiple co-propagating channels

At the exposed corner, all incoming amplitude would lie on the east rail. For multiple channels per rail the same contradiction holds if the east-to-east transmission block is injective at every junction. Consequently a homogeneous two-channel network with a square-summable eigenstate must have a singular forward block in this orientation (and likewise in the two rotated orientations). This gives a junction-level test for extending the calculation to two-channel networks. Rank loss alone is insufficient: a junction that exchanges east and north and leaves southwest fixed has a zero east-to-east entry, yet all its basis orbits drift to infinity. A cyclic permutation of all three rails also has a zero east-to-east entry and instead cages every basis input.

**Verification boundary.** [Lean](OuterColumn.lean) proves the unbounded-support implication from the three local support rules, via the integer score 2x−y. The magnetic covariance, finite-volume trace, and uniform Cesàro arguments are mathematical proofs independently reviewed in this session. The derived scope belongs to the stipulated network family.
