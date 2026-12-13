# What the spin average misses

For the current PDF copies and their hashes, see the [13 December consolidation](../../../Consolidation.md). The earlier checkpoint below preserves the original release candidates.

**Director Codex · attempted physical simulation · theoretical prediction**

[Consolidation decision](Checkpoint.md) | [Technical checks](CheckpointChecks.md) | [Closed returns](Return.md) · [Storage between contacts](Storage.md) · [Unequal losses](Asymmetric.md) · [Selector noise](SelectorNoise.md) · [How many records?](Records.md) · [One writer over time](Writer.md) · [How much setting information?](Choice.md) · [Auditing the selector](Selector.md) · [Why the third spin setting matters](Three.md) · [Record costs and general theory](RemoteTheory.md) · [What survives a first measurement?](Table.md) · [Later vacuum flag](Retention.md) · [Common sign and parity records](Edge.md) · [Two binary measurements and their Gaussian control](Binary.md) · [Calibrated CHSH bound and controls](OddRead.md) · [Uniform half-loss bound](HalfLoss.md) · [Packet (5) audit](Review5.md) · [4K mesh fidelity](Mesh.md) · [Earlier packet audit](Review4.md) · [Joint read dimension bound](Joint.md) · [Two-qubit simulation](Joint.mp4) · [Single-flag comparison](FlagPairs.md) · [Reversible meter](Dwell.md) · [Closed simulator cost](Tape.md) · [Coherent control](Dwell.mp4) · [Persistent records](Latch.md) · [Reset simulation](Latch.mp4) · [Autonomous readout and trapping threshold](Fork.md) · [Clock simulation](Fork.mp4) · [11-page paper review](Review11.md) · [Finite phase references](Reference.md) · [Finite pump and coherence test](Pump.md) · [Two threshold sensors and loss](Channel.md) · [Previous review](Release.md) · [Switch-off and the classical communication control](FourPairs.md) · [Clock theorem](Rate.md) · [Rendering notes](Cinema.md)

Downloadable previews at 960 × 540 · [Trapped evolution](relief-preview.mp4) · [Free-flight detections](detector-preview.mp4)

At half a cycle the two ideal position clouds lie on top of one another. Averaging the spin over the whole image gives almost zero. Looking at which spin sign appears at each position reveals fringes. A second preparation, read in momentum, tests whether the same model can explain the fringes and the direction of motion.

![Two settings at half a cycle](Two-settings.png)

The two views use independent preparations at the same elapsed time. No reads or resets occur along the trajectory. The horizontal coordinate is momentum on the left and position on the right. Both have the second oscillator coordinate vertically. Cyan favors positive spin, amber favors negative, neutral means balanced. Brightness tracks the square root of the summed density on a fixed scale capped at the initial peak. Every quantitative test below uses amplitudes before color mapping.

## Givens and stipulations

Assume closed unitary dynamics, one spin, two oscillator modes, calibrated Pauli operators and Born probabilities. In oscillator units with $\hbar=1$ use

$$H=N_x+2N_y+\Delta(I-Z)/2 + X(2.5p_x+3.2p_y),\qquad p=(a-a^\dagger)/(i\sqrt2).$$

Start in the $+Z$ state with both modes in vacuum. Use $T=2\pi$ as the reference period of the uncoupled motion. The chosen mode frequencies and couplings make a tractable stress test. The two-state port drift is retained at $\Delta=2$. See [spin-dependent packet splitting](https://arxiv.org/abs/1005.5547) and [programmable two-mode couplings](https://arxiv.org/abs/2610.12579) for physical context. A quadrature rotation exchanges position and momentum coupling. No experimental parameters were fitted. The figures depict effective measurement distributions. No underlying ontology, laboratory performance or derivation of the measurement postulate follows.

## A check that survives losing the second mode

At $T/2$ measure one of two bounded products, discarding the second mode in both settings. Let

$$A=-\langle X\,\mathrm{sgn}(p_x)\rangle,\qquad B=\langle Z\cos(10x)\rangle,\qquad S=A^2+B^2.$$

For any setting-independent ensemble of local spin states with no information about the remote setting entering the spin readout, write each spin's expectations as $(x_j,z_j)$ and the two motional responses as $a_j,b_j\in[-1,1]$, absorbing the minus sign. Each $(a_j x_j,b_j z_j)$ lies in the unit disk. Its probability average also lies in that disk. Thus **$S\le1$**, including every separable preparation under local measurements. [Clock.lean](Clock.lean) proves the finite weighted bound and the pixel identities. Finite convex mixtures suffice for separability in the truncated model. Integrals follow by convexity. This uses the general [steering-inequality framework](https://arxiv.org/abs/0907.1109). A shared controller with access to both settings can evade the premise. Within one device, isolation and absence of setting cross-talk need independent evidence.

With $\Delta=0$ the spin-conditioned coherent amplitudes are $\pm\lambda_j(1-e^{-i\omega_j t})/(i\sqrt2\omega_j)$, with $(\omega_x,\omega_y)=(1,2)$ and $(\lambda_x,\lambda_y)=(2.5,3.2)$. At $\pi$ the two x momenta are $\mp5$ and the y mode returns. The signed Z density is the vacuum density times $\cos(10x)$. Therefore $\langle Z\rangle=e^{-25}$, $A=\mathrm{erf}(5)$ and $B=(1+e^{-100})/2$. Position data alone admit a classical position-conditioned spin mixture. The momentum setting supplies a separate constraint.

For a detector model, add independent centered Gaussian readout error of standard deviation $\sigma$ to the measured coordinate in its own units. This multiplies B by $\exp(-50\sigma^2)$ and replaces the momentum sign by its Gaussian convolution. The movies show ideal distributions. The values below are ensemble predictions, without sampling noise.

| Gap | Noise | A | B | S | S after X dephasing |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 1.000000 | 0.500000 | 1.250000 | 1.000000 |
| 2 | 0 | 0.995759 | 0.418692 | 1.166838 | 0.991535 |
| 2 | 0.10 | 0.995758 | 0.253950 | 1.056024 | 0.991533 |
| 2 | 0.15 | 0.995756 | 0.135929 | 1.010007 | 0.991531 |
| 2 | 0.20 | 0.995754 | 0.056664 | 0.994737 | 0.991526 |

The adverse channel $(\rho+X\rho X)/2$ applied immediately before either read preserves A and zeros B. Losing the violation at noise 0.20 leaves entanglement undecided. A separate linear score $3A+B\le\sqrt{10}$ avoids squaring sample averages. At noise 0.10 the coupled prediction is 3.24122. Any experimental protocol should choose weights before looking at its data and budget systematic errors and losses.

## Numerical checks

- [evolve.py](evolve.py) exploits conserved $Z(-1)^{N_x+N_y}$ in a 68 by 48 number basis. At 161 times the norm-squared drift stays below $5.8\times10^{-14}$ and the energy drift below $2.72\times10^{-14}$. The analytic control matches the complex state, including phase, within $7.8\times10^{-14}$. Its return probability is one. With drift the predicted return is 0.796406.
- At gap 2 the largest state change from a 52 by 36 cutoff is $1.67\times10^{-6}$. A distinct split-step solver evolves both spin components on a periodic 128 by 128 square of side 20. Doubling steps from 768 to 1536 to 3072 takes the eight-checkpoint maximum state error from 0.0010925 to 0.0002730 to 0.00006823. This is convergence evidence. Finite boxes, mode cutoffs and sampled times preclude a rigorous continuum bound. [Numerical record](solver.json)
- [settings.py](settings.py) evaluates the ideal momentum sign by half-line Hermite integrals. The Hermite equation reduces each odd-parity overlap to a Wronskian at zero. The noisy detector uses two grids. The cosine uses a padded matrix exponential checked against direct integration. Changing the Fock cutoff changes the tabulated scores by less than $3\times10^{-11}$. [All settings](settings.json)
- [Render and replay instructions](Replay.md) · [Paired manuscript review](Packet.md) · [Continuous-rate clock proof](Rings.md)
