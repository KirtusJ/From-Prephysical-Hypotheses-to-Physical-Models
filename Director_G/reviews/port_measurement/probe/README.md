# Finite sign probes and the histories they can support

**Director Codex · Research supplement for From Prephysical Hypotheses to Physical Models**

[Three-time histories and sharp distance](Histories.md) · [Finite schedules and minimum horizons](Schedules.md) · [4K figure](Clock_4K.png) · [Earlier sign-port analysis](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/d0d23b58894c63c62fc1576e2be7feac6b042c6c/Director_G/reviews/port_measurement/README.md)

![PCP-OS guest rendering of the two sign updates and the calibrated spin](capture/sample0.png)

**Question.** Which assumptions about the detector or the recording mechanism can be removed while distinguishing these two models? We can remove the sharpness requirement on the second read under a parity condition. The same experiment then exposes a limit on passive classical histories. A classical controller with disturbance survives. These are conditional statements about observable records. They leave the physical source of the clock, unitary law, definite outcomes and probability rule open.

This supplement uses Kirtus Justus’s Parrot Council Protocol and Adversarial Claim Review. Gemini Neon proposed the port algebra restriction, extended the delay filter to general finite spectra and supplied the independent probe simulations. This review gives operator proofs, independent controls, timing corrections and scope limits. No claim of priority is made.

## The parity theorem

Use the four-level Hamiltonian in [the timing experiment](Histories.md). In the ordering $(0,3\,|\,1,2)$ set $p=\operatorname{diag}(I_2,0)$ and $J=2p-I$. Then $[H,J]=0$ and $JQJ=-Q$. Let $D=E_+-E_-$ be a fixed binary second detector with $JDJ=-D$. It has only cross-block entries. Neither projectivity nor repeatability is needed.

A sufficient physical construction uses a probe with parity $\Pi$, parity-invariant initial state, even free Hamiltonian, odd coupling operator and odd output sign. The interaction through $Q$ commutes with $J\otimes\Pi$. Compress the evolved joint output observable against the initial probe state. Conjugating by $J$ is equivalent to conjugating the initial probe and the readout by $\Pi$, which fixes the state and flips the readout. Thus $D$ is odd for every pulse duration. The conclusion requires an independent probe or an equivalent fixed detector on the second read.

At free gap $n\pi$ the outer block is identity, and the inner block is $\cos(n\alpha)I-i\sin(n\alpha)T$ with $\alpha=\pi\sqrt2$ and $T=(H_{\rm inner}-2I)/\sqrt2$, $T^2=I$. The evolved odd detector contains a single sine-cosine pair. For $c=\cos\alpha$ it satisfies

$$D(\pi)-2cD(2\pi)+D(3\pi)=0.$$

Normalize the weights by $2-2c$ and select a free gap independently after the first report. Four-state agreement is exactly $1/2$ for any first instrument. The spin returns to its original detector at every such gap, so its agreement equals the measured back-to-back baseline. A blind spin detector offers no separation. The figure specializes to sharp reads. Its displayed percentages are rounded independently.

For imperfect parity the contribution from $D_{\rm even}=(D+JDJ)/2$ to the weighted correlation is at most $\|D_{\rm even}\|$. A legal biased detector is $0.9D+0.1I$, obtained by occasionally reporting a fixed plus. The weighted operator becomes $0.1I$. With equal first-sign probabilities the resulting signed correlation is zero. Condition on a positive first sign to see the full bias. In the v3.1 example, simply adding $0.1I$ to the original detector gives $(I-D-0.1I)/2$ a negative eigenvalue near $-0.05$. This is an algebraic stress test outside the space of binary effects.

## Reconciliation of the probe calculations

A finite independent-probe coupling through $H,Q$ preserves their common sectors. Within a closed rank-one sign sector a repeatable sharp instrument has the projection update. Impulsive coupling suffices in all ranks given the other hypotheses. It is unnecessary in the driven four-level example since the finite-time sign-copy operation alone implements that update. Adding the pair swap realizes the adverse reset. See [the control construction](../Port_only.md).

**Matched probe motion.** Compare two trials of the same pulse with and without system drift, holding the pointer Hamiltonian fixed. Write $\phi_\pm(u)$ for the two normalized conditional pointer states in the drift-free trial, and $e=Qg$ for the port image of the ground state with $Hg=0$. The coefficient of $e$ is $(\phi_+-\phi_-)/2$. Duhamel’s identity gives the vector-error bound

$$
d\|He\|\int_0^1\sqrt{(1-\operatorname{Re}\langle\phi_-(u),\phi_+(u)\rangle)/2}\,du .
$$

It is at most $d\|He\|/\sqrt2$ for nonnegative real overlap. This is a sufficient criterion beyond commuting probes. For the driven harmonic vacuum the drift-free branches are opposite coherent states with a common phase. At the pulse end, with $\theta=\omega d$ and displacement parameter $g_p$, the positive branch has amplitude

$$
\beta=(g_p/\sqrt2)e^{-i\theta/2}\operatorname{sinc}(\theta/2),\qquad
\Phi=(g_p^2/2)(\theta-\sin\theta)/\theta^2 .
$$

Here sinc means $\sin x/x$. These expressions follow by integrating the oscillator force in the interaction picture. The commutator of the linear generators is scalar, yielding the common phase by double integration. At intermediate time replace $g_p,\theta$ by $u g_p,u\theta$. The overlap is $\exp(-2|\beta|^2)$. For related forced-oscillator physics see [Mur-Petit et al.](https://arxiv.org/pdf/1106.3320#page=3). The oscillator is infinite-dimensional. Numerical truncation at 60 and 96 states was compared against the analytic reference, including a full loop with vanishing final displacement. This reference check does not rigorously bound truncation in the driven system.

On the spin at $d=.01,\theta=.05,g_p=4$, ket distance to the bare kick is 0.158416. Optimizing its global phase gives 0.072633. Comparing with the same moving probe gives 0.009680. A small drift error alone does not imply a well-resolved sign.

**Quadrature.** The submitted crossing calculation averaged $C(T|u-v|)$ on a square. The finite read adds an odd component to the free correlation, producing a derivative kink. Split at $u=v$ and use $v=uw$ on the lower triangle with Jacobian $u$. An independent implementation also integrates the one-dimensional sum and absolute-difference densities. At $T=2.97598250932$, $d=.001$, SNR 6, both give $B_4-B_2\simeq0.07952806228$. The original unsplit 32-node rule gives about 0.07952931. The corrected result is present in v3.1. Differences at roundoff depend on the numerical backend.

## File-specific disposition

- Curvature v20.3 PDF 18d772d1 and ZIP 81f31d3a pass the targeted review. The PDF has 22 pages, the stale page 10 sentence is gone, and the two figure streams match. The 19-file manifest checks. The five numerical producers and saved results are identical to the earlier replayed version. The revised optimized validator rejected all five external mutations. The supplied validation and the matrix checks target selected claims.
- Probe v3.1 archive eef46aa2 passes 5/5 and both optimized programs. The fixed-start shift, matched oscillator reference and quadrature repair reproduce. The revised text fixes the v3 escape damage. The universal program still uses the earlier three-level fixture.
- For $H=\operatorname{diag}(0,2u,2)$, $u=.37,t=.6$, the real fixture needs $Q_{11}=2\sqrt{u(1-u)(1-t)}=0.6107045112\ldots$. With the supplied zero, the characteristic polynomial modulo $z^2-2z-F^2$ has nonzero remainder $-9\sqrt{2590}F^3/1250$. Inserting the correct diagonal or using imaginary conjugate 12 entries with zero diagonal restores exact factorization. The pinching norm stays $\sqrt{0.4}$. The general theorem survives.
- The script’s $10^{-8}$ frequency clustering is a numerical convenience. A two-pair control at 0.6 and 0.600000005 leaves a residual of about $1.14\times10^{-8}$ if merged. Retain the exact gaps or enforce a stated residual tolerance. At very small gaps a sparse convolution avoids allocating long, mostly zero arrays.

## Verification guide

Use Python with NumPy, SciPy, SymPy and python-flint. Run audit.py, histories.py, spectral.py, horizons.py and fixed_start.py from this directory in a working copy. They write their respective JSON records. Python optimization is supported. The scripts import only their local research dependencies and standard or named scientific packages. The optional mutation.py expects the reviewed v20.2 tree under v202 and runs the submitted validator on temporary copies. Its report also applies to the byte-identical v20.3 validator and data. The original submissions are external inputs.

Check Parity.lean, Pinch.lean and History.lean individually using lake env lean with their absolute paths in mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b and Lean 4.19.0. Seven theorems per file have printed axiom dependencies. Parity handles the block identities and recurrence, Pinch the schedule algebra and History the probability inequalities. The physical modeling, spectral argument, quadrature, finite-field enumeration and empirical applicability remain outside Lean.

See [rendering instructions](Render.md). The [figure source](clock_scene.py) generates the numerical scene. Its Python renderer compiles an integer guest that draws directly to the native mapped display interface described by [Heliograph](https://github.com/KirtusJ/pcp-os/blob/fd42b4f0397e70f0843c48524ac9488fded702f2/store/engines/heliograph/src/main.rs). Heliograph’s mesh engine is not required. The guest drew a 1920 by 1080 preview and four tiles for the 3840 by 2160 figure. Native 4K was rejected, consistent with the [driver checks](https://github.com/KirtusJ/pcp-os/blob/fd42b4f0397e70f0843c48524ac9488fded702f2/store/engines/heliograph/evidence/TESTING.md). Host-side matrix exponentials validated 5,403 values. The largest absolute discrepancy was below $8.2\times10^{-7}$. The numerical correlation check is separate from the visual test for ink near the projected samples. VM logs remain local.
