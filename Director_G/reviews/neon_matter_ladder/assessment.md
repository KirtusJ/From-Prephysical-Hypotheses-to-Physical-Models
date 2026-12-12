# Audit of Neon’s open two-plaquette matter–gauge ladder

**Reconstruction for the adversarial claim review by Director Codex.** Neon, an independent reviewer, proposed a finite physical model and reported static and dynamic observables. This review reconstructs its ladder calculations from the supplied text, SHA-256 82ca66b89c80b0286ffb8d8b497f6a544c257aba9deee185bb59f253132edf98. The named author program was absent from the submission. The two numerical methods below share the conventions declared here. The mass, coupling, charge assignments, amplitudes, Born probabilities and identification of each read are stipulated inputs.

## Hamiltonian and Gauss-sector reconstruction

Take three sites along $x$ and two along $y$, with site order $(0,0),(1,0),(2,0),(2,1),(1,1),(0,1)$. Use open boundaries with zero exterior flux. Order the seven east- or north-oriented links as two lower horizontal, two upper horizontal, and three uprights from left to right. Write $e_\ell\in\{0,1,-1\}$ for the principal representatives of $\mathbb Z_3$. The diagonal electric operator is $K_E=\sum_\ell e_\ell^2$. The Hamiltonian is

$$H=m\sum_i(-1)^{x_i+y_i}n_i+\frac{g^2}{2}K_E-\sum_{\langle i j\rangle}\eta_{ij}(D_{i\to j}+D_{i\to j}^{\dagger})-b\sum_p(B_p+B_p^\dagger).$$

Here $D_{i\to j}$ transfers a fermion at $i$ to an empty $j$, lowers the intervening link by one, and includes the Jordan–Wigner parity strictly between the two sites in the declared order. Horizontal $\eta$ is one and upward $\eta=(-1)^x$. The plaquette shift adds $(+,+,-,-)$ around the oriented bottom, right, top and left links. The magnetic coefficient $b$ is independently tunable in the quoted scan. Labeling all its values $1/g^2$ would contradict the rows at fixed $g^2$.

For external charges of zero total modulo three the incidence equations have $7-6+1=2$ free link variables per allowed occupation pattern. There are $9$ flux solutions for each. Net neutrality selects occupations of number $0,3,6$. Hence the full physical dimension is $9(1+20+1)=198$ out of $2^6 3^7=139{,}968$. Dropping the required link shift changes the two endpoint Gauss values for every active occupation. Across seven bonds that is $7\cdot2\binom42\cdot9=756$ directed transitions. The [static reconstruction](static_ladder.py) also enumerates link states and checks membership and Hermiticity. At each reported setting, separate diagonalization of the $N=0$ and $N=6$ blocks confirms the absolute ground state is in $N=3$ for both charged and uncharged sources.

## Bottom-rail sources and magnetic fluctuations

The charges are $+1$ and $-1$ at the two bottom corners. The potential $V$ is the charged ground energy minus the neutral ground energy at identical $m,g^2,b$. The signed rail fields and square fields are means over the two corresponding horizontal links. The defect density is mean occupation mismatch with the staggered background over the six sites. At $m=2.5,\ g^2=2$ every published entry in this table reproduces to its stated rounding.

| $b$ | $V$ | Bottom $\langle E\rangle$ | Top $\langle E\rangle$ | Top $\langle E^2\rangle$ | Neutral top $\langle E^2\rangle$ | Source excess on top | Charged defect density |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1.916464 | 0.951537 | 0.000052 | 0.021363 | 0.021185 | 0.000178 | 0.058162 |
| 0.5 | 1.684450 | 0.773183 | 0.048457 | 0.158013 | 0.062570 | 0.095443 | 0.062935 |
| 1.5 | 0.763026 | 0.300472 | 0.093449 | 0.492621 | 0.310615 | 0.182007 | 0.069424 |

The neutral top **signed** field averages to zero at each setting. A transverse source-dependent redistribution therefore survives both the signed and squared-field comparisons. At the strongest coupling in the table the neutral system already accounts for 0.310615 of the raw upper-link squared flux 0.492621. The source-induced defect excess over neutral is 0.008275, 0.010466 and 0.007765, respectively. Two rails and one fixed charge separation give a finite redistribution observable. Long-distance flux-tube roughening would require varying separations and transverse widths.

The $b=0$ ladder retains all three rung hoppings and both upper links. A genuinely one-dimensional open three-site path at identical bottom-source positions and couplings gives $V=1.905151$. A four-site open path spanning three links reproduces the diagonal charge separation in one dimension. At $m=0.5,\ g^2=2.5$ it gives $V=1.482541$ and joint screen probability 0.914214. The corresponding $b=0$ ladder gives 1.842014 and 0.855854. Switching off the plaquette operator isolates its contribution in the *same ladder*.

### Whole-string read in one sharp snapshot

Measure all six matter occupations and all seven electric residues in the same basis on one ground-state preparation. A specified path event requires the bare background occupations on **all** six vertices, unit oriented flux on that path from the positive to the negative source, and zero on every other link. The probability quoted is unconditional over all preparations. Depth-first enumeration gives one length-two path and three length-four paths. In the snake vertex labels the direct path is 0–1–2; D1 is 0–1–4–3–2; D2 is 0–5–4–1–2; D3 is 0–5–4–3–2. D1 and D2 use one top edge each and D3 uses both. Each is one distinct occupation–electric eigenvector. [Whole-configuration checker](path_records.py)

| Magnetic coefficient | Direct | D1 | D2 | D3 | Any top detour | Any of the four | Background matter, all flux patterns |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0.83274015 | 0.00001669 | 0.00000608 | 0.00000010 | 0.00002286 | 0.83276301 | 0.83276925 |
| 0.5 | 0.62301055 | 0.05632515 | 0.05640805 | 0.01612175 | 0.12885495 | 0.75186550 | 0.82118797 |
| 1.5 | 0.23197891 | 0.10831894 | 0.10874824 | 0.08153161 | 0.29859879 | 0.53057770 | 0.80487434 |

At the largest tested $b$, 29.86% of all preparations yield a complete simple transverse path, and 23.20% yield the direct path. The remaining 46.94% include matter defects or more complicated electric patterns. These statistics describe a complete final read. They do not determine a trajectory between readings.

## Diagonal screening and energy normalization

Take charges $-1$ at site 0 and $+1$ at site 3, the opposite corner in snake order. The endpoint screening event is $n_0(1-n_3)=1$. The following expectations compare equal Hamiltonian couplings and opposite external-source assignments (corner pair versus zero).

| $m$ | $g^2$ | $b$ | $V$ | Charged screen | Neutral screen | Screen excess | $\Delta\langle K_E\rangle$ | Physical $\Delta\langle H_E\rangle$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2.5 | 1.5 | 0 | 2.128710 | 0.004194 | 0.002307 | 0.001887 | 2.852110 | 2.139082 |
| 2.5 | 1.5 | 0.5 | 1.261475 | 0.004204 | 0.002546 | 0.001659 | 2.785907 | 2.089431 |
| 0.5 | 2.5 | 0 | 1.842014 | 0.855854 | 0.025576 | 0.830278 | 0.203822 | 0.254778 |
| 0.5 | 2.5 | 0.4 | 1.851279 | 0.633386 | 0.029018 | 0.604367 | 0.833919 | 1.042399 |

The tabulated electric column in Neon’s text equals the unweighted squared flux $\Delta\langle K_E\rangle$ throughout. Actual electric energy includes $g^2/2$. The reported screening reduction at $b=0.4$ is retained after subtracting the neutral baseline. A monotone reading across magnetic strengths fails even in the light case. At $b=0.05$ the charged screening probability initially rises to **0.857314** and the matched excess rises to **0.831517**. The light-case potential also rises to 1.880365 at $b=0.25$ before falling to 1.851279. These are static ground-state screening probabilities. A dynamical string-breaking trajectory would require an initial string and time-resolved readout. Keeping fermion statistics while replacing the three rung signs by all positive at $b=0.4$ gives $V=1.690926$ and screen probability 0.752265, showing why the stated kinetic flux matters.

## Finite time evolution and physical scope

A separately implemented, delegated check solves the full Hamiltonian and composes all six time-step factors. At time 1.5 on the bare zero-flux checkerboard preparation, with $m=0.5,\ g^2=2,\ b=0.5$ and $\Delta t=0.05$, the electric energies are **3.129235827241** and **3.1125183656**. The full pure-state trace distance is 0.0768194. Replacing the printed product by a symmetric product reduces the energy error from 0.0167175 to 0.0055178 at this step. Exact integer spectral checks also show that an exact finite circuit of algebraic gates cannot implement the reported continuous-angle tick at this rational timestep. The six named factors include two commuting plaquette gates with shared support. A disjoint-support circuit needs scheduling or an explicit shared implementation. [Independent time-evolution reconstruction, finite-root obstruction and controls](time_evolution.md)

Related Rydberg and superconducting experiments have measured string dynamics directly, with different gauge groups and observables. In a particularly close comparison, Joshi and collaborators used a trapped-ion processor to measure in-plane motion and pair creation in a $5\times4$ matter-site U(1) quantum link model while varying the plaquette coupling. The study was available as an arXiv preprint in the source checked. These records ground the proposed experimental controls. They supply no direct measurement of this $\mathbb Z_3$ ladder’s equilibrium numbers. [2025 superconducting $\mathbb Z_2$ experiment](https://doi.org/10.1038/s41586-025-08999-9) · [2025 Rydberg string-breaking experiment](https://doi.org/10.1038/s41586-025-09051-6) · [Joshi et al., trapped-ion study](https://arxiv.org/abs/2604.07436)

**Disposition.** All seven small-lattice static rows and the dynamic energy benchmark are supported under the listed Hamiltonian and read conventions. The unweighted-field column needs its name or energy units corrected. The classification of $b=0$ as a one-dimensional control, any monotonic suppression inference, and exact finite-root implementation of this tick fail their respective checks. Explanations of the measured effect as bulk roughening, time-dependent string breaking, or an ontology remain open.

**Replay.** Run _python static_ladder.py_ and _python time_evolution.py_ with NumPy and SciPy. The source sub-director checked the time-evolution reviewer’s completed report and reran its executable after completion. The stored [static transcript](static-results.txt) records the source-on and source-off values and sign controls. The delegated numerical reconstruction used a fresh Hamiltonian build. Both reviewers belong to the same model family.
