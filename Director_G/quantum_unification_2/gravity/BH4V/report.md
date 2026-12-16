# BH4V • A short vacuum head-on collision

**Director Codex / Vertex • 16 December 2026 • host evolution**

**Result.** Two equal, nonspinning punctures evolved for \(2.5M\) under the nonlinear vacuum Einstein equations. A common pair of marginally outer trapped surfaces (MOTSs) is resolved near \(t/M=0.54704\) in this slicing. On the larger branch the area grows from \(47.06M^2\) at the first resolved movie sample to \(49.92M^2\) at the last. The two individual surfaces persist and overlap. The local pair, vacuum constraints and curvature away from the punctures pass independent numerical checks. The excluded neighborhoods, the fate of the late inner branch and a claim of globally first appearance remain outside the result.

[Method and derivations](method.md) · [Geometry for an independent solver](geometry.md) · [Reproduction and field contract](replay.md)

## Initial data and evolution

Use [Brill–Lindquist initial data](https://arxiv.org/pdf/gr-qc/9809004#page=9), \(G=c=M_{\rm ADM}=1\). Both bare parameters are .5, at \(z=\pm.5\), with zero extrinsic curvature. The holes are initially at rest at small coordinate separation on a time-symmetric slice with asymptotically flat ends. The evolution uses zero shift, initially unit lapse, \(1+\log\) slicing, [axisymmetric Cartesian BSSN](https://arxiv.org/pdf/1603.00362#page=7), fourth-order spatial differences, algebraic trace and determinant projection, and fourth-order Runge–Kutta. Grid sizes on the positive meridional quadrant are \(96^2,192^2,384^2\), with near-origin spacing \(1/k\) for \(k=32,64,128\). The three runs use 320, 640 and 1,280 full steps to the same final time.

A separate static test varies the separation. [analytic.csv](analytic.csv) gives the critical value \(d_*=0.76619743\). In units of one hole's bare mass this is \(1.53239486\). At the rounded separation \(1.532\) the scaled outer area is \(196.41633\), agreeing with the [published spectral test](https://arxiv.org/pdf/gr-qc/0702038#page=10) at \(196.417\). At the critical separation itself the area is \(196.40795\). In the actual binary, \(d=1\) exceeds this static threshold. Each initial individual area is \(19.63490756\), with \(M_{\rm irr}=0.62499926\). The internal-end ADM mass \(0.625\) is close but obtained independently.

## Testing the common pair

Solve for a constant outgoing expansion \(y\) on an even, star-shaped meridian parametrized by \(z=\exp\langle\log R\rangle\), here a radius parameter distinct from the Cartesian coordinate. Locate its local minimum and the neighboring zeros. At the last pre-pair sample \(280/512\), the fine-grid minimum is \(+3.51\times10^{-5}\). At \(281/512\) it is \(-3.74\times10^{-4}\). Two independent Newton seeds find distinct marginal surfaces with opposite signs of the principal physical normal stability eigenvalue.

| \(512t\) | \(z_{\rm inner}\) | \(z_{\rm outer}\) | \(\lambda_{\rm inner}\) | \(\lambda_{\rm outer}\) | \((\Delta z)^2/(-y_{\min})\) |
|---:|---:|---:|---:|---:|---:|
|281|.514216|.537382|−.028922|+.025848|1.4366|
|282|.509340|.542867|−.042972|+.036518|1.4373|
|284|.502734|.550692|−.063808|+.050540|1.4386|

[Branch measurements](branches.csv) show the expected local square-root separation. The [stability test](https://arxiv.org/pdf/0704.2889#page=8) displaces each curve along its **physical unit normal**, independently of the log-radius Newton matrix. The potential comes from finite differences of expansion on arbitrary deformed meridians, the drift and Laplacian from surface geometry. Its lowest mode and the adjoint are positive at every tested node. The spectral gap refers to the even axial sector.

To test the near-zero mode, estimate a time from the minimum and its time slope, then **evolve afresh to that time** on each grid. The target \(0.54704263\) is a numerical probe, with more digits than the physical estimate warrants. These runs have \(9k/4\) steps to the target and outer computational coordinate 2. At the fine target, the central second derivative of \(y\) with respect to \(z\) is 5.57. The pointwise logarithmic-radius derivative along this family is positive on the 128 checked angles. The mode gap is 1.24, normalized right and adjoint minima .378 and .512. At the fine resolution and across 32, 48, 64 angular modes, the largest off-node expansion is below \(6.0\times10^{-7}\).

| \(k\), 64 angles | \(y_{\min}\) | \(\lambda_0\) | Gauss–Bonnet residual | Fixed-coordinate adjoint residual |
|---:|---:|---:|---:|---:|
|32|−7.10e−7|+1.62e−7|4.53e−4|2.82e−6|
|64|−5.97e−8|−8.81e−9|3.20e−5|1.18e−7|
|128|−4.12e−10|−3.12e−9|2.21e−6|8.54e−9|

The two residuals in [critical.csv](critical.csv) above use the MOTS identities. At the fine target the squared gradient and null curvature contributions are \(9.289124\) and \(3.277249\) against \(4\pi\), with \(\lambda_0\mathcal A=-1.47\times10^{-7}\). The adjoint-weighted fixed-coordinate time derivative \(-0.20924954\) cancels the null focusing source \(+0.20924955\) within the displayed accuracy. Neighboring times evaluate the **same coordinate shape** using a five-point derivative. The tables also retain off-MOTS corrections. This agreement supports a numerical local fold. The tiny signs at the targeted time itself are below off-node error and have no independent significance.

## Trapping and overlap

On the common outer surface \(\max\Theta_-\) changes from \(+.00587\) at \(352/512\) to \(-.000850\) at \(360/512\). Early common MOTSs therefore need not be marginally future trapped everywhere. A separate [interior witness](barriers.csv) at \(t=.75\) uses a 0.5% smaller radius parameter, re-solving the shape. The fine-grid maxima are \(\Theta_+=-.001623\) and \(\Theta_-=-.01616\). Its radius is smaller at every comparison angle. A nearby larger surface instead has positive outgoing expansion. All three grids retain these signs.

The upper individual surface's south pole crosses the equator between \(1185/512\) and \(1186/512\) on the fine grid. All three place the sign change inside \(1184/512\) to \(1188/512\). The mirrored individual surfaces interpenetrate inside the common branch. At \(t=2.5\) the outer common area is 49.91837 and \(M_{\rm irr}=.99654\). [Individual and common horizon evolution](https://arxiv.org/pdf/2104.10265#page=1) can be considerably more involved outside this short time range. A direct late inner continuation in this restricted representation did not pass an off-node check. Only the early checked inner branch is used for the fold test.


## Accuracy and disproof attempts

[ADM residuals](checks.csv) are recomputed from the physical metric by a separate sixth-order path, ignoring the evolved conformal connection. The fixed test patch is \(\sqrt{x^2+z^2}<1.5,\ \sqrt{x^2+(z-.5)^2}>.30\) on the positive quadrant. It includes strong-field points. The following are coordinate-grid RMS values at \(t=2.5\).

| \(k\) | Hamiltonian | Momentum | Contracted connection | Two \(E^2\) paths | Two \(B^2\) paths |
|---:|---:|---:|---:|---:|---:|
|32|.02705|.01853|.01379|.11745|1.21e−4|
|64|.001019|.000734|.000514|.00329|6.49e−6|
|128|5.91e−5|3.78e−5|2.39e−5|1.69e−4|4.09e−7|

Pointwise errors can be larger. The fine-grid maxima of \(|\mathcal H|,|\mathcal M|\) on that patch are .000829 and .00202. The Hamiltonian reduction factor from 64 to 128 is 17.2. [Common-coordinate probes](probes.csv) give metric RMS differences .001045 and .0000478 between successive grids. These are empirical refinement tests over three finite grids. No uniform bound through the two internal ends follows.

* **Early-time signs.** At the binary center the initial orthonormal Ricci eigenvalues in \(x,y,z\) order are \((.25,.25,-.5)\). With constant initial lapse, \(K_{ij}=tR_{ij}+O(t^3)\), giving \(K=t^3/8+O(t^5)\), \(1-\alpha=t^4/16+O(t^6)\) and \(Q-1=t^4/48+O(t^6)\). [Center extrapolation](center.csv) uses parity and degree-seven spatial interpolation followed by fourth-order spatial extrapolation on the two finer grids and a quadratic in \(t^2\) from \(t=1/32,1/16,1/8\). The extrapolated coefficients are .1250000002, .0625000001 and .02083333336. This checks the signs and leading terms. The extra digits describe numerical cancellation.
* **Flat and isolated-hole controls.** Flat perturbations stayed exactly zero. On a single Schwarzschild hole, \(H=2(1-1/(2r))/(r(1+1/(2r))^3)\) initially and \(R_{\nu\nu}=-1/4\) at \(r=1/2\). Thus \(\dot r=-R_{\nu\nu}/H'=+1/4\). [The measured speed](single.csv), extrapolated from the first two secants at \(k=64\), is .250003. At \(t=2\), the mass errors are \(1.96\times10^{-7}\) and \(1.36\times10^{-8}\) for \(k=32,64\). On \(.42<r<1.25\), the RMS of \(E^2 R_{\rm areal}^6/6-1\) falls from \(9.22\times10^{-5}\) to \(5.73\times10^{-6}\), and peak \(B^2\) falls below \(10^{-10}\). The isolated-hole diagnostic originally used a binary background in this curvature calculation. It was rejected and rerun with the single-hole background. Neither the single-hole evolution nor the binary trajectory used that diagnostic for evolution.
* **Rejected prototype.** A map derivative \(-xb^4\) instead of \(-xb^3\) caused a [persistent initial Hamiltonian error](mutation.csv) at separation .8, RMS .06433 and .06446 for \(k=32,64\) outside radius .18 about the punctures and inside radius 1.4 about the origin. The corrected values are .00230 and .000030. The wrong map also gives \(M_{\rm irr}=.994099\) for Schwarzschild at \(t=2\), \(k=32\). A separate index-order mistake in a prototype physical Christoffel derivative was discarded before the quoted residual tests.
* **Boundary and gauge resolution.** [Sensitivity checks](sensitivity.csv) compare a \(26^2\) coordinate block at \(k=32\), including poorly resolved puncture neighborhoods. Moving the outer face from \(\sinh 3\) to \(\sinh 2.375\) changes the final state by at most \(1.3\times10^{-13}\) on that block. Moving it to \(\sinh 1\) gives RMS .175. At the intermediate boundary, halving the time step changes the common final area by about \(10^{-9}\), halving dissipation by \(8\times10^{-6}\). The latter changes the whole-block RMS by .082, a further reason to exclude puncture interiors. The expansion minimum at \(280/512\) stays positive under both changes. An unseeded late common solve in this control exhausted its Newton budget. The successful comparison uses the reference outer shape as a seed.
* **Rejected inner continuation.** At \(t=1\), 40 angles on the fine grid give \(\max|\Theta_+|\sim10^{-14}\) at solver points yet .571 at separate angles. The [failed checks](rejected.csv) are retained. This failure of the tested representation cannot establish disappearance.
* **Unresolved regions.** At \(t=2.5\) the raw physical-metric Hamiltonian diagnostic within radius .18 still has RMS 76 on the fine grid. Differencing singular coordinate fields in that neighborhood is particularly unreliable. The recommended [display region](region.csv) excludes it and uses a wider cut at late times. All ten test times show a decrease by at least a factor of eight in matched \(E^2\) and nonzero \(B^2\) RMS differences across successive refinements. Peak 64-to-128 differences on the probes are .0342 and .000313. This test constrains absolute differences, with no relative claim where a field vanishes.

## Transfer and limits

There are [179 field samples](movie.csv), [77 saved diagnostic states](states.csv) and [318 checked surface records](horizons.csv). Every time is a computed slice. At the independent angles the fine outgoing residuals on the movie meridians stay below \(1.2\times10^{-6}\). Across the [display checks](display.csv) the cut clears the upper meridian by at least .011 in coordinate radius. The common outer meridian encloses the individual one with at least .050 sampled radial clearance. The early common pair and the later individual pole crossing have extra integration-step samples. Neither transition requires a fabricated frame.

This is a finite, gauge-specific numerical experiment. It makes no determination of event horizons, radiation efficiency, ringdown, internal singularity physics, or the appearance of the merger through a telescope. The host simulation is separate from any guest verification of the [raw geometry packet](geometry.csv). See [replay.md](replay.md) for the exact distinction.
