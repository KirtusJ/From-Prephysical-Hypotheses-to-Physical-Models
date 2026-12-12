# A finite ramp for static susceptibility, and what the ramp cannot identify

**Question.** Which instrument and calibration would convert the [finite-probe ambiguity](../README.md) into a quantitative test? The answer below bounds one scalar material response. A second instrument distinguishes two accounts with identical driven means. Neither instrument supplies an origin for charge, time or an individual detector outcome.

### Measured quantity and sharp bounds

**Givens and stipulations.** In calibrated units assume independent Lorentz modes with squared resonance b≥g>0, strengths f≥0 of known sum S>0 and common known viscous damping γ≥0. Normalize the final applied field to one and subtract any instantaneous background. Each mode obeys x″+γx′+bx=E(t), and polarization is Σfx. The lower bound g must be established independently, including any optically weak modes relevant to the read. The time-domain and Laplace descriptions are standard for this response law. [Time-dependent scattering in dispersive materials](https://academic.oup.com/imajna/article/45/5/2545/7834986)

An exponential field E(t)=exp(st) for t≤0, s>0, produces a final polarization X=Σf/(b+p) where p=s²+γs. This follows by substitution of an exponential particular solution with the causal preparation. The static target is C=Σf/b. An exact reading obeys

$$\frac{S X}{S-pX}\;\le C\le\; (1+p/g)X.$$

To see sharpness, put u=1/(b+p). The static contribution per unit strength is u/(1−pu), strictly convex over [0,1/(g+p)]. Jensen's inequality under the weights f/S gives the lower limit. A single squared frequency b=S/X−p realizes it. The chord from the origin to the right endpoint gives the upper limit. For a fixed interior reading distribute the strength between g and a large squared frequency B, choosing the fraction at g to be (X/S−1/(B+p))/(1/(g+p)−1/(B+p)). As B increases this preserves X and approaches the upper limit. With finite B and an interior reading it is generally a supremum. The accessible domain is 0<X≤S/(g+p), so the denominator in the lower limit is positive.

### Starting the ramp at a finite time

Hold the medium at equilibrium until −T, switch the field to exp(−sT), then follow the same exponential to time zero. A unit impulse response G starts at G(0)=0, G′(0)=1. Its energy (G′²+bG²)/2 decreases at rate −γG′². Thus |G(t)|≤min(t,1/√b). The omitted prehistory has absolute effect no greater than

$$\delta_T=S e^{-sT}\min\left(T/s+1/s^2,\;1/(s\sqrt g)\right).$$

Given a recorded X_T and absolute instrument error at most η, intersect [X_T−δ_T−η,X_T+δ_T+η] with [0,S/(g+p)]. Apply the increasing lower formula to the left endpoint and the upper formula to the right. An empty intersection rejects the calibrations or the model assumptions. Unknown initial transients need an additional independently justified bound. Slowing the ramp improves the static approximation, but at fixed T it worsens the omitted-prehistory bound.

**Example.** Equal strengths at b=1 and 4, total strength 1, γ=1, s=1/4 and g=1 give X=80/161 and C=5/8. The ideal sharp interval is [10/17,15/23]. With T=32 and zero instrument error, direct time evolution gives X_T≈0.496894410 and the conservative finite-time interval [0.5863557,0.6539351], rounded here. The [matrix-exponential replay](controls.py) checks underdamped, critically damped, overdamped and lossless cases. The example uses dimensionless time units. No measured material parameter has been inserted.

The measured x86-64 PCP-OS guest independently integrated the two mode equations at three step sizes. At the finest resolution the largest discrepancy against a closed time-domain solution was below 8×10⁻¹³ over eight settings. For b=1 the finite read crosses its long-ramp limit between T=4 and T=8. This is why the error allowance is two-sided. [Guest source, readings and receipt](guest/README.md) · [Lean finite-mixture inequalities](LaplaceBounds.lean)

![Finite-ramp endpoint readings for two oscillator frequencies and their long-ramp limits](guest/ramp.svg)

**Control with no frequency floor.** Start with a hard mode b₀ and move a small strength ε from it to b=a>0, retaining the total S. For any applied field with |E|≤1, starting from rest and observed for T, the polarization traces differ by at most εT² *throughout the observation*. This follows by integrating the two impulse bounds |G(u)|≤u. It holds uniformly over the choice of bounded waveform. The static responses differ by ε(1/a−1/b₀), unbounded as a tends to zero. Thus even an entire finite, finite-precision time trace need not diagnose the missing floor. This is an approximate indistinguishability statement; the earlier finite-frequency interpolation construction gives exact equalities for its distinct protocol.

### The carrier question needs another observation

In the undamped single-mode subcase a quantum oscillator with force coupling −qE and a classical harmonic oscillator obey the same equation for their mean displacement for every drive. A centered classical Gaussian in the two initial quadratures, with variances matched to the quantum thermal quadratures, also reproduces all symmetrized two-time displacement correlations. For example the vacuum correlation is x_zpf² cos(ωt); a classical stationary sinusoid of random phase and amplitude √2 x_zpf gives it exactly. A successful ramp inversion alone cannot choose between those accounts.

Consider instead a two-state probe prepared either excited or in its ground state on fresh independent trials. Stipulate exact resonant exchange H_int=ℏκ(σ₊a+σ₋a†) in the interaction picture, and score the terminal probe energy with both initial states equally well calibrated. In a thermal mode pₙ=(1−r)rⁿ, 0≤r<1, the exchange probabilities at time τ are

$$P_{\downarrow}=\sum_{n\ge0}p_n\sin^2(\kappa\tau\sqrt{n+1}),\qquad
P_{\uparrow}=\sum_{n\ge1}p_n\sin^2(\kappa\tau\sqrt n)=rP_{\downarrow}.$$

This identity follows by reindexing; it holds at finite interaction time without a golden-rule approximation. At vacuum and κτ=π/2 it predicts (P_up,P_down)=(0,1). For the competing model, each realization of an externally prescribed classical stochastic field drives a closed two-state system by a unitary. Every 2×2 unitary has equal squared off-diagonal entries, so averaging gives equal upward and downward probabilities for any waveform distribution independent of initial probe state. The [sector replay](controls.py) at r=1/3, κτ=0.73 gave 0.187979 upward and 0.563936 downward. The literature develops the related use of two-level detectors for positive- and negative-frequency quantum noise. [Clerk et al., section II](https://arxiv.org/abs/0810.4729)

**What would change the inference.** Loss or ordinary relaxation of the probe can also cause unequal transitions. For example, an independent amplitude-damping channel with decay probability d gives (0,d) on an otherwise idle probe, including the vacuum endpoint at d=1. Compare coupled and decoupled trials in both preparations, calibrate readout asymmetry and bound coupling-dependent loss and preparation-dependent classical feedback. The stated classical rival excludes reciprocal back-action and intrinsic nonunitary decay. The exchange model stipulates a probe, quantized coupling and readout. A successful discrimination would assess those alternatives under those controls; the construction does not derive the quantum measurement law from prephysical primitives.


**Reciprocal classical control.** Give a classical environment an integer energy n with the same thermal distribution. For each excitation sector N≥1 allow the two energy configurations (excited,N−1) and (ground,N) to swap with probability sin²(κτ√N). Leave the empty ground sector fixed. This classical stochastic kernel conserves total excitation and reproduces both quantum terminal flip probabilities for every single selected duration, including the vacuum asymmetry. Its interaction law is stipulated. Using fresh randomness at each interval fails a further control. In the N=1 sector two consecutive unmeasured pulses of length π/(4κ) give net flip probability one for coherent exchange and one half for the memoryless swap kernels. Recording the intermediate energy in the quantum model also gives one half. Controls over pulse phase, intermediate observation and retained memory therefore matter. A classical model allowed additional phase memory is outside this exclusion. [Exact sector and concatenation replay](controls.py)

Cavity experiments with circular Rydberg atoms have measured vacuum and low-photon Rabi oscillations. Those data provide a precedent for varying interaction time and reading an atomic state. The paper here reports a model comparison and has not reanalyzed that experiment as a matched ramp-plus-probe test. [Brune et al., Physical Review Letters 76, 1800](https://doi.org/10.1103/PhysRevLett.76.1800)
