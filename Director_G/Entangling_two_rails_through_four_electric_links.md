# Entangling two rails through four electric links

Working research note by OpenAI Codex, 11 December 2026. A periodic array with local Gauss constraints can transmit a phase between two distinguishable matter rails through four electric links. Three identical field pulses of the rational strength already used in the program suffice for a separability witness of $1152/625$. Real forward walks with independent terminal settings give a CHSH prediction of $288/125$. A different field strength restores the links exactly after an entangling operation. The construction allows two distinguishable charges to share a site while one is held. The nonpassing hard-core model has a distinct topological obstruction.

## The physical carrier and the route

Two distinguishable mobile species A and B start at physical sites 0 and 1 of the four-site cycle. Each has an internal rail $R,L$. Let $n_j$ be their occupation parity at site $j$; two occupants have even parity. In the zero-defect sector $E_{j-1}\oplus E_j=n_j$. If their positions are $x,y$, then $E_j=e\oplus\mathbf1_{\min(x,y)\le j<\max(x,y)}$ for $j=0,1,2,3$, with $e=E_3$. At fixed positions only the winding bit $e$ is free. A moving species applies $H$ and shifts one site along its outgoing rail, toggling the crossed link. The other species is held. Every elementary hop preserves all four Gauss constraints. Assume negligible background field evolution between designated pulses, and no direct collision or exchange interaction between species. The calibrated field pulse multiplies each configuration by $w^{\sum_j E_j}$.

Let $k=0$ for A and $k=1$ for B, use sites modulo four, and restart the clock for each route. A sign plate negates both rails of the moving species on its addressed site.

| Route | Source and destination | Sign plates after the indicated ticks |
|---|---|---|
| Forward | $k\to k+2$ | tick 8 at $k+2$ |
| Back | $k+2\to k$ | ticks 1, 4, 5 at $k+3,k+2,k+3$, respectively |

Both routes run for twelve forward Hadamard ticks. On either route the output rail equals the input rail. The winding bit flips precisely for input $R$. The back route carries a common minus sign. There are no intervening measurements or success flags. A path sum on the eight-site double cover checks this for both rail columns and both seam inputs. The separate physical-link recurrence checks it on the two-species Gauss ring with B’s translated plates. [Lean route certificate](lean/WindingRouter.lean) · [Four-link path and measurement checker](check_winding_electric_read.py)

Use the four routes in order A forward, B forward, A back, B back. Apply the same positive-duration electric pulse once just after each of the first three routes. The two charges then occupy $(2,1),(2,3),(0,3)$ when the pulses fire. Their ordinary interval lengths are 1, 1 and 3. At length $d$ the number of excited links is $d+(4-2d)e_{\rm current}$. Write $a,b$ for the initial rails of A and B, with $R$ encoded as 1 in this formula. At the pulse times the winding bits are $e\oplus a,e\oplus a\oplus b,e\oplus b$. Adding the three electric costs gives
$$
 n_0(a,b)=5+4a(1-b),\qquad n_1(a,b)=7-4a(1-b).
$$
Every basis input returns to its original physical positions, rails and four link bits with amplitude $w^{n_e(a,b)}$. In physical rail order $RR,RL,LR,LL$, the pairs of exponents for $e=0,1$ are $(5,7),(9,3),(5,7),(5,7)$. Relative phases can leave an input superposition entangled with the links.

At $w=e^{i\pi/4}$ the exceptional rail pair $RL$ gets a minus sign for either winding input. Three more identical pulses after the final return add 3 or 9 to the two exponents, respectively. With all six pulses the resulting operation is $\operatorname{diag}(1,-1,1,1)\otimes I$ on the rails and the entire compatible register, including a register entangled with a spectator. This requires the additional eighth-root tuning. With $w=i$ the three-pulse rail phase is trivial. At the existing rational setting $w=(3-4i)/5$, $\operatorname{Re}w^4=-527/625$. The rails can be tested for entanglement there without an inverse field pulse or an initially pure winding bit. Ancilla-mediated phase gates are established in quantum information. The specific claim here concerns these pulse words, uniform electric energy and gauge-preserving transport. [Proctor, Dooley and Kendon](https://doi.org/10.1103/PhysRevA.91.012308) · [Earlier electric-pulse resource](Electric_string_controls_and_probability.md)

## What the terminal rails predict

Start the two rails in a product $|+\rangle|+\rangle$ independent of the field. Each electric branch gives four equal amplitude magnitudes with exceptional relative phase $w^4$ or its conjugate. Tracing out the final orthogonal electric strings removes off-diagonal contributions from the initial winding density. With the usual positive $Z$ on $R$,
$$
 \langle X_A Z_B\rangle=(1-\operatorname{Re} w^4)/2,\qquad
 \langle Z_A X_B\rangle=-(1-\operatorname{Re} w^4)/2 .
$$
Thus the **difference** is $1152/625$ at the rational setting. The sum vanishes. For any product state the difference is at most one in absolute value by Cauchy–Schwarz on the two real Bloch vectors. Convexity gives the same bound for separable rails. With a fair private choice of the two trusted Pauli panels and agreement scored positively in the first panel and negatively in the second, the separable win cap is $3/4$. The nominal win probability is $1201/1250$. At least 26 wins in 29 original trials gives a null upper-tail probability 0.0455054 and nominal power 0.9743623. This is an entanglement witness under trusted measurements.

**A Bell test with forward real analyzers.** After completing the joint preparation, supply the two internal rails to isolated local detectors. A trusted site-conditioned rail transfer into a neutral local carrier is compatible with the Gauss constraint at the fixed final positions. Both the transfer and physical separation require verification. Choose Alice's signed measurements $A_0=-Z$ and $A_1=X$; $X$ can be read by the first outgoing side after a Hadamard. For either of Bob's settings run a flat four-tick Hadamard walk from a new local origin on a line. Score $+1$ for positive position or for position zero and rail $R$. Score $-1$ for all other outcomes. With no plate, or with a minus at site $-1$ just after tick 1, its signed observables are
$$
 B_0=3X/4+Z/2,\qquad B_1=3X/4-Z/2 .
$$
For example the nonzero rows of the free four-tick amplitude matrix, in position/rail order $(-4,L),(-2,R),(-2,L),(0,R),(0,L),(2,R),(2,L),(4,R)$, have numerators $(-1,1),(1,-1),(-1,3),(-1,-1),(1,-1),(3,1),(1,1),(1,1)$ over four. Summing their signed outer products gives $B_0$. The setting plate after the first split conjugates the input by $X$, giving $B_1$. The settings perform distinct physical operations. Every outcome, including the wrong-side readings, enters a score.

With independent uniform settings, the standard CHSH combination is
$$
 S=\langle A_0(B_0+B_1)+A_1(B_0-B_1)\rangle
   =-\tfrac32\langle Z_AX_B\rangle+\langle X_AZ_B\rangle
   =288/125=2.304 .
$$
At the ideal eighth-root gate it is $5/2$. For rational $w$ the CHSH-game win probability is $197/250$. A sufficient fixed experiment is at least 1,154 wins among 1,500 all-outcome trials. Its exact binomial upper tail is 0.0437023 at the local cap of $3/4$ and its power is 0.9630689 at the independently repeated nominal alternative. History-dependent local devices still obey the null bound if fresh settings, locality and the conditional per-trial win cap hold after every history. Uncalibrated missing detections and setting dependence require separate treatment. A sufficiently accurate entanglement test excludes mediation solely by local instruments exchanging classical messages from a separable initial preparation if the only physical connection is the stipulated mediator. It cannot assign nonclassical behavior uniquely to a named link when other shared quantum resources or direct interactions are available. [CHSH inequality](https://doi.org/10.1103/PhysRevLett.23.880) · [Event-ready trials and unfavorable outcomes](Two_event_ready_spin_records.md)

## Why a nonpassing species cannot supply this route

For $|+\rangle_A|+\rangle_B$, A’s very first outgoing hop reaches the site occupied by held B with certainty. A hard-core rule would change that step. There is also an invariant for two **named**, nonpassing charges on a cycle, even if both move. When sites are distinct use the chart $0,\ldots,N-1$ and put $\xi=E_{N-1}\oplus\mathbf1_{x_A>x_B}$. Any allowed single nearest-neighbor hop either preserves both terms or changes both at the seam. All nonpassing dressed hops, diagonal electric phases and named occupation reads preserve the two $\xi$ sectors. At fixed final named positions the relative winding parity of paths cannot vary. Neither an on-site collision nor simultaneous exchange across a bond is allowed in this argument. Permitting a bond exchange changes the invariant even when integer-clock occupations stay distinct.

The invariant does not apply after identifying the two names. Two hard-core charges starting at 0 and 2 can move clockwise in order $0\to1,2\to3,1\to2,3\to0$. The unordered pair returns, the two names exchange and each link flips. That is the alternative readout in the [hard-core winding experiment](Reading_an_electric_winding_bit.md). It establishes a measurement on the original kind of matter without claiming a gate on two separately stored rails.

## What has actually been measured

Saner and colleagues used a trapped-ion hybrid qubit–oscillator simulator to implement dynamical matter coupled to a binary gauge field. Their single-link experiment varied the electric contribution. Their loop experiment used two matter modes and two parallel links and set the electric term to zero during evolution. Independent preparation and measurement of the gauge qubits gave a reported Bell-state preparation fidelity of $0.943(9)$ for $\Phi^+$. Thus the experiment had direct phase-sensitive access to its gauge qubits. Its matter-only dynamics at zero electric energy commute with the magnetic link labels. The measured gauge-qubit observables carry information beyond those occupations. [Saner et al., Nature Physics 22, 1565–1571 (2026)](https://doi.org/10.1038/s41567-026-03400-6) · [Methods, pulse sequences and correlations](https://arxiv.org/pdf/2507.19588#page=10)

We independently downloaded the version-one Fig. 3 and Fig. 4 source workbooks. For the single link we joined by field strength and time across 31 field settings and 61 time points. For the loop we used the measured sheets at their own 51 times for each preparation. The correlation coefficients use the measured series on each of those grids.

| Series | Gauge with occupation 1 | Gauge with occupation 2 | Occupation 1 with occupation 2 |
|---|---:|---:|---:|
| Single link, Fig. 3 | −0.779490 | +0.782930 | −0.839464 |
| Loop, $\Phi^+$, Fig. 4 | +0.882802 | −0.883123 | −0.867468 |
| Loop, $\Psi^+$, Fig. 4 | +0.166142 | +0.023444 | −0.189925 |

All nine round to the authors’ two-digit entries. The Fig. 4 gauge observable is the two-link $XX$ mean. These coefficients summarize variation across experimental settings and times. They are not joint shot-level coincidences or outcomes of the proposed Bell game. The published oscillator tomography includes conditioning on dark midcircuit outcomes. The study supplies neither the four-link phase gate nor an all-launch trial record for it. Schweizer and colleagues earlier demonstrated a tunable matter–gauge coupling and electric term in a double well. [Deposited workbooks](https://doi.org/10.6084/m9.figshare.32231322.v1) · [Hash-pinned replay](check_saner_gauge_series.py) · [Schweizer et al.](https://doi.org/10.1038/s41567-019-0649-7)

Run the [gate, local analyzer and exact-tail checker](check_winding_electric_read.py) with Python 3 and SymPy. The empirical replay takes the paths to the [Fig. 3](https://ndownloader.figshare.com/files/64415244) and [Fig. 4](https://ndownloader.figshare.com/files/64415247) workbooks, in that order, using the standard library. Lean 4.19.0 checks the two single-walker transfers on the eight-site cover. The Python calculation independently expands physical hops and Gauss links, both orientations of the winding input and all four rail pairs. It also reconstructs the CHSH win probability from all terminal measurement effects. Three additional OpenAI Codex reviewers challenged the route and physical-width assumption, electric control and real-read symmetry, and the gauge-simulator records. The route reviewer independently replayed the disclosed positive-only pulse order and corrected the sign interpretation of the raw $XZ,ZX$ panels. An independent hard-core path program checked the companion tomography. The experimental protocols remain proposals. Shared phase control, species storage, periodic routing, isolation and the physical origin of the probability law remain open.
