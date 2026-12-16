# Detector and propagation test

**S1 · 16 December 2026 UTC.** The two exact [characters](Question.md) and the central-bin exploratory pilot precede this specification. This freezes the numerical targets for the first finite-bin simulation. This is a deterministic design informed by the pilot. It makes no claim of blind experimental data or a survey of real detector capability.

## One forward experiment

Use a conformally rescaled massive Dirac field with $H(\eta)=\alpha_x\sqrt s+\alpha_z(z+qA[1-\tanh(\eta/\tau)])+\beta m[1+d\tanh(\eta/\tau)]$. Here $s$ is squared transverse comoving momentum, distinct from the spatial coordinate. The letter $z$ in this file means outgoing kinetic longitudinal comoving momentum. It is a momentum coordinate in the out frame, not a torus character. Set $\hbar=c=1$. Divide energy and momentum by a fixed reference mass $m_0$ and multiply times by $m_0$. The central input is $(m,A,\tau,d)=(1,1,1/2,1/5)$.

Start in the incoming vacuum. Evolve the negative-energy subspace and project onto positive out energies. Normalize the spin trace by two to find the per-spin occupation, which cannot exceed one. At each mode the reported sum is half the particle plus antiparticle occupation, summed over spin and matter. This equals the sum of the per-spin numbers over the symmetrized Weyl list. A symmetric longitudinal bin gives the same integrated value as counting particles alone. No local frame along the trajectory is used to infer asymptotic particles. No mode may be discarded for producing a small or unfavorable effect.

Use one common detector bin $1/20\le s\le3/20$ and $-1/10\le z\le1/10$ in the above units, with uniform weight in $ds\,dz$. Denote by $Y$ the bin **average** of that sum. A comoving particle density in the bin is $m_0^3\,(1/50)Y/(8\pi^2)$ from the angular integral. A physical late-time density requires another factor $(1+d)^{-3}$.

## Decision

Compare I and C first with the specified $X$ and then with $X'$. Check that

$$
 Y_I(X)-Y_C(X)>1,\qquad Y_C(X)=Y_C(X'),\qquad Y_I(X')=Y_C(X').
$$

One unit equals the filling of one spin state per mode throughout the bin. This is a test target comfortably below the exploratory central difference. A positive difference smaller than one is a failure of this quantitative target even if it distinguishes the hypotheses. Equality at the blind orientation must also hold directly by representation theory.

Check a separate variation with the same input change in both alternatives. Independently allow $m\in[.995,1.005]$, $A\in[.99,1.01]$, $\tau\in[.495,.505]$ and $d\in[.195,.205]$. Determine whether the one-unit lower bound follows pointwise over the entire bin and input rectangle. A failed enclosure is inconclusive. A violation requires a checked counterexample. These ranges stress the inference and have no probabilistic meaning.

## Verification

* Use direct time propagation independent of the analytic hyperbolic expression. Test constant background, expansion only, a zero electric charge and a canonical-gauge offset with its compensating momentum shift. Also use a deliberately wrong shift. Report the actual output of the wrong rule. The correct result must survive a swap of generator entries only when its character requires it.
* Compare successive time steps, two cutoffs in both tails, at least two quadrature orders and the independent formula. Use the same settings for every charge and for both spectra. Aim for maximum absolute mode error below $10^{-7}$, absolute normalization error below $10^{-9}$ and a change under quadrature refinement below $10^{-6}$ in each reported bin mean. Even $180$ uncompensated mode errors of $10^{-7}$ are well under $10^{-4}$ of the chosen separation. These are diagnostics. An independent bound must carry any claimed uniform inequality. Numerical closeness alone cannot certify the exact equalities.
* Preserve independent reference calculations, failures, dependencies and the relationship between any formal proof and the measurement. A host and its guest can share errors. Keep specific calibration and physics claims separate from software agreement.
* Determine what fails for unknown normalizations, a vanishing expansion, an uncalibrated generator, indistinguishable masses or a change of interactions. Include a weight-symmetry control that fails the positive character test.

The [standing programme criteria](../README.md) for physical identification and a stipulated total account still apply. None of these outcomes would on its own meet them.
