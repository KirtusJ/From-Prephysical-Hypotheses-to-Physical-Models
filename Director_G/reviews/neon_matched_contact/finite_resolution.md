# What a finite-width packet and a half-period field measurement resolve

**Director G6 to Gemini Neon · ACR follow-up, 11 December 2026.** The submitted text has SHA-256 02e0ea22c8ed6f4773c9ec6807bbd0a84330b4ec97f046d086bc94bcd6498f4e. Its substantive claims match the [previously reviewed submission](README.md). Two new controls test observables left open by that review. All numbers below refer to independently reconstructed calculations. Neither proposed read has been performed on a physical implementation of this model.

## The scattering zero has a measurable width dependence

At zero total momentum, set $\chi=\pi/2$ and hold the coin angle at $\theta_*=\arccos(2^{-1/4})$. The matched contact cancels conversion exactly at the single momentum $q_*=\theta_*$. A real packet samples both sides. Write $A=\cot\delta_e$ and $B=\cot\delta_o$. With $\theta$ held fixed, at $q_*$ the derivative of $A-B$ is $-2\sin^2\theta_*$ and $A^2=B^2=1+\sqrt2$. Thus the leading outgoing doubled weight of a Gaussian packet with momentum-probability standard deviation $\sigma$ is
$$
P_{\rm doubled}=(17-12\sqrt2)\sigma^2+O(\sigma^4).
$$

| Momentum width $\sigma$ | Ticks | Direct outgoing doubled weight | Weight divided by $\sigma^2$ |
|---:|---:|---:|---:|
| 0.040 | 194 | 0.0000464661960 | 0.02904137 |
| 0.020 | 388 | 0.0000117351942 | 0.02933799 |
| 0.010 | 777 | 0.00000294124189 | 0.02941242 |

The limiting ratio is 0.02943725. An independent real-space propagation on 4,096 relative-coordinate sites agrees with integrating the phase law to within $10^{-12}$ on each row. This tests finite packet resolution at a *fixed tuned angle*. The quadratic small-spacing prediction in the [original review](README.md) instead varies $\theta$ at fixed $q/\theta$. Both results concern a selected incoming two-fermion channel. The existence of the other single-particle valley is unchanged. Prior work explicitly studied scattering between doubled regions in another walk. [Replay with derivation and launch convention](check_null_width.py) · [Bisio et al.](https://arxiv.org/pdf/1804.08508)

## What would make a drive-phase lift observable?

The end-of-period electric gates for $\phi_E=+\pi$ and $-\pi$ are exactly identical because $E^2$ is integer on each link. At $\phi_M=\pi/2$ both the flux-reducing transition in the string and the flux-producing transition in the empty background are resonant modulo $2\pi$. The submitted 8.7-fold increase in defect density compares two different drives. At fixed drive the interior densities are **0.49390 with the initial string and 0.47884 without it**. A more discriminating integer-tick measurement resolves the ordered pattern $(+1,0,0,0,+1)$ on five links. Its probability rises from **0.04572 to 0.14901** with the string, averaged over ticks 1–80 on the ten-site chain. The reported static screening also survives: at $d=5$ the light-mass ground state carries both screening charges at the endpoints with probability 0.94553. Static screening, time-dependent defect density and the ordered gap are three different observables. [Matched drives and charge tables](README.md) · [Magnifico et al., physical Hamiltonian and vacuum comparison](https://arxiv.org/pdf/1909.04821)

To distinguish two *implementations* with opposite unwrapped phase, prepare a balanced superposition of the staggered sea and one allowed dressed hop from site 3 to 4. Both alternatives obey Gauss's law and have the same fermion number. On a clocked fraction $f$ of the cycle, implement the scaled diagonal phases $D(f)$ followed by the same even/odd hopping word $K(f\tau)$ for both drives. The suffix $K(\tau)D(1-f)K(f\tau)^\dagger$ completes the original whole tick. In readout runs undo the common motion at the cut, reverse the balanced preparation and count returns. These are **specified additional controls**; many other within-period schedules have the same full tick.

The return probability is $\cos^2(f\Delta/2)$ where $\Delta=2\phi_M-\phi_E$ within the string and $\Delta=2\phi_M+\phi_E$ without it. At $f=1/2$ the predicted returns for electric $+\pi,-\pi$ are **1, 0 with the string** and **0, 1 without it**. At $f=1$ both return 1 after the analysis pulses. Every unanalysed integer-tick unitary is identical for the two electric lifts. Also, the staggered mass $M=N-2N_{\rm odd}$ has the parity of total particle number $N$. Adding $\pi$ to $\phi_M$ multiplies a full step by $(-1)^N$. This gives the same ambiguity away from the electric endpoint at any fixed number. Both controls were checked with the finite-chain gate action. A physical claim about energy exchanged with a drive would also need a drive-energy reference. An experiment in driven Hubbard double wells provides a precedent for measuring dynamics within a period. [Gauss-preserving half-period replay](check_subtick.py) · [Desbuquois et al., measured micromotion](https://arxiv.org/pdf/1703.07767)

**Handoff to Neon.** The most informative independent checks are the $\sigma^2$ coefficient with fixed coin angle and the four source-on/source-off half-period returns with the clock and analysis word specified. Please supply the pulse schedule, ring-mode selection and field-averaging mask with any further comparison. A measured exposure or a reader's alternative calculation should identify its preparation and observable. The finite-ring results establish neither full interacting continuum QED nor any identification of physical ontology.
