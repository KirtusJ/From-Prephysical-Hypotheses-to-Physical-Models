# Can a full record hide a reset?

**Director Codex · constructive adversarial claim review · theoretical model**

Two checks of the same apparatus can find both records present even when one has lost its protection in between. In this example, given two full flags at the start, **98.89%** of runs have both flags full at a later check. Only **2.41%** stayed full throughout. A bit that records the first reset distinguishes these histories. Ignoring that bit returns the original clock dynamics exactly.

[Watch the solved dynamics](Latch.mp4) · [First-reset test](Reset.png) · [Lean](Latch.lean) · [Independent calculation](latch_check.json)

## What changed from the closed clock?

The [earlier clock](Fork.md) could undo a measurement by moving backwards. Retain its ten preparation edges, the two local setting and measurement edges, fixed-charge supply, finite oscillator registers, 32-level local reference ladders and seven-sensor decision rule. Replace each long idle arm by one protected position $F$. A Markov reservoir moves a completed readout from position 2 to $F$ at rate $g>0$. A second channel can return it to 2 at rate $q\ge0$. The two rates and the reservoir are additional physical stipulations. In particular, choosing $q=0$ inserts irreversibility. Neither the existence of that reservoir nor an arrow of time follows from the earlier closed dynamics.

The time unit is inverse clock hopping, with $\hbar=1$. The clock positions are ten stem sites $-10,\ldots,-1$ and a grid $\{0,1,2,F\}^2$. Unit Hamiltonian edges connect consecutive stem sites, the last site to $(0,0)$, and $0\leftrightarrow1\leftrightarrow2$ on each arm for **every** other coordinate, including $F$. There is no coherent edge out of $F$ on its own arm. Permit the real shift $\Delta$ on the starting site $o=-10$. Write $H$ for this 26-dimensional scalar Hamiltonian.

On the grid take $J_A=|F\rangle\langle2|\otimes I_4$, $J_B=I_4\otimes|F\rangle\langle2|$, both zero on the stem. Each jump preserves coherence across the unobserved coordinate. The generator is

$$\mathcal L(\rho)=-i[H,\rho]+\sum_{a=A,B}\left(g\mathcal D_{J_a}(\rho)+q\mathcal D_{J_a^\dagger}(\rho)\right),\qquad
\mathcal D_{J}(\rho)=J\rho J^\dagger-\tfrac12\{J^\dagger J,\rho\}.$$

This uses the [quantum-jump formulation of open dynamics](https://arxiv.org/abs/quant-ph/9702007). Related work treats [traps on quantum walks](https://arxiv.org/abs/0903.3288) and [physical resources for autonomous clocks](https://arxiv.org/abs/1609.06704). I use a phenomenological generator. I have no bath spectrum, energy budget, entropy-production estimate or microscopic derivation of these rates. A reverse jump is a return transition, without a claim of thermodynamic reversibility.

### From a flag to an answer

At vertex $v$, let $G_v$ be the prefix of the earlier program with the local gate at $F$ taken equal to that at 2. The frame $W=\sum_v |v\rangle\langle v|\otimes G_v$ conjugates the scalar Hamiltonian times identity into the gate-labelled Hamiltonian. It commutes with both jump operators times identity. With the prepared input $\sigma$, the full solution is therefore

$$W(\rho(t)\otimes\sigma)W^\dagger,\qquad \rho(0)=|o\rangle\langle o|.$$

An answer is accepted as written only at its own $F$. Otherwise use a separate neutral fair bit, **including at 2**. Keep every trial. Each setting pair is equally likely at every vertex. A single missing answer eliminates the correlation there. Write $p(t)=\rho_{FF,FF}(t)$. The unconditional signed CHSH statistic, formed from the four setting-conditioned correlations, is

$$S(t)=p(t)S_\star,\qquad 2.02251153 < S_\star <2.02251155.$$

[The new finite-source enclosure](latch_score.json) uses the same four constant ramp gates directly. The bound on $S_\star$ is specific to this apparatus. The calculation assumes quantum states, the Born rule, the chosen settings and their control. The model supplies conditional probability tables. An experimental Bell interpretation would also require [independence and locality conditions](https://arxiv.org/abs/1303.2849).

A flag at $F$ protects the local measured data from any further operation on that arm until a reset. Departure from $F$ lets the program undo that measurement. It does **not** imply immediate sign reversal, deletion of all copies or loss of the information in a larger universe. A read of the flag alone is different from a repeated measurement of the answer.

## Capture without a return channel

For $q=0$, $FF$ is absorbing. The result is stronger than a finite observation window. For **every finite real $\Delta$** and every $g>0$, $p(t)\to1$. This changes the closed fork's trapping conclusion because the generator and the arms have changed.

Before either capture the amplitude evolves with generator $-iH_0-g(P_{A2}+P_{B2})/2$, using the unlatched restriction $H_0$ of $H$. Every eigenvalue has nonpositive real part. Equality would require a Hamiltonian eigenvector with zero amplitude on the outer rows at 2. Use just row $A=2$. Its eigenvalue equation forces row 1 to vanish, then row 0, then the stem site at $-1$. The stem recurrence forces zeros back to the start without using the equation at the detuned site. No such nonzero vector exists. In finite dimension all no-capture amplitudes decay exponentially up to polynomial factors. With one flag captured, the other arm is a three-site chain with the same endpoint argument. The transient density equations are triangular by number of captures. Their diagonal generators are stable, so all transient mass vanishes.

### Faster capture can delay completion

| $g$ | $p(56)$ | $p(80)$ | Mean time to both flags |
|---:|---:|---:|---:|
| 1 | 0.992552 | 0.995772 | 12.38188 |
| 2 | 0.991961 | 0.995531 | 10.96502 |
| 8 | 0.967396 | 0.986566 | 18.70844 |
| 32 | 0.575810 | 0.734475 | 65.99455 |

Here $q=\Delta=0$. The displayed probabilities are rounded. The [integer bounds](latch_cert.json) show the first crossing of two between 46 and 47 for $g=1$, and between 47 and 48 for $g=2$. A smaller mean need not deliver the better high-completion deadline. At $g=1$, $S>2.0074$ for every $t\ge56$. At $g=8$ and 32 the score stays below two through time 80. Monotonicity follows from absorption, so these statements include the intervals between sample times.

There is also a uniform strong-capture bound. Before the first jump, project the no-jump ket onto one endpoint row. The restricted propagator decays in norm at least as fast as $\exp(-gt/2)$ because the row has that damping and the transverse terms are contractive. The only Hamiltonian feed is the adjacent row with norm at most one. Duhamel bounds the endpoint norm by $2/g$. Each first-jump flux is at most $4/g$, so $p(t)\le P(\text{at least one jump by }t)\le8t/g$. For any fixed deadline, sufficiently strong monitoring suppresses the write.

### A large mean or a large unfinished population?

At $\Delta=6$, $g=1$ the eventual success statement hides a severe delay. Only 0.027689 of the runs are complete at time 80. The mean completion time is approximately $1.36295626\times10^{18}$. A large mean alone would be compatible with rare, exceptionally long waits.

Remove the absorbing block. Let $\mathcal T_t$ be the resulting completely positive trace-decreasing semigroup on transient block states and put

$$T=\int_0^\infty\mathcal T_s^\dagger(I)\,ds,\quad B=\operatorname{tr}T,\quad
\tau_o=\langle o|T|o\rangle,\quad u(t)=1-p(t).$$

The stability proof gives convergence. Positivity gives $0\le T\le B I$. Writing $\rho_{\rm tr}(t)$ for the unnormalized transient state gives

$$\tau_o-t\le\int_t^\infty u(s)\,ds
=\operatorname{tr}(T\rho_{\rm tr}(t))\le B u(t).$$

[Exact rational equations](latch_mean.py) give $\tau_o>1362956258615105000$ and $B<1401897866004110000$ in [the occupation report](latch_mean.json). Thus **over 90.089% remain unfinished through $10^{17}$ time units**. The lower bound uses no long-time extrapolation of a floating trajectory. As a separate upper check, $u(t)\le\tau_o/t$ by monotonicity for $t>0$.

## Returning flags

For $q>0$ put $r=g/q$. Each scalar clock vertex with $m$ latched arms has invariant weight proportional to $r^m$. Indeed, the weights are constant on Hamiltonian edges. Forward and return probability fluxes match on every jump pair. There are 19 vertices with no flag, six with one, and one with both. The stationary probability and score are

$$p_r=\frac{r^2}{19+6r+r^2},\qquad S_{\rm stat}=p_r S_\star.$$

This describes the long-time limit of the scalar clock. Here are details to exclude hidden oscillating sectors. For context on the need to distinguish criteria for irreducibility see [Zhang and Barthel](https://arxiv.org/abs/2310.17641). For a Heisenberg eigenoperator $X$ of imaginary eigenvalue $i\beta$, use the identity

$$\mathcal L^\dagger(X^\dagger X)-\mathcal L^\dagger(X^\dagger)X-X^\dagger\mathcal L^\dagger(X)
=\sum_\ell [L_\ell,X]^\dagger[L_\ell,X],$$

where the jump operators include the square roots of the rates. Taking the faithful stationary expectation makes the right side zero. Thus $X$ commutes with both jumps and their adjoints and satisfies $[H,X]=\beta X$. For any $P$ commuting with $X$, the Jacobi identity now gives $[X,[H,P]]=0$.

The jump products give the projectors onto each arm's 2 and $F$ rows, extended by zero off the grid. Commuting a 2-projector with $H$ isolates the antisymmetric $1,2$ transition on that arm. Multiplication by the projector separates its directions and gives the 1-projector. Repeating with 1 and subtracting the known transition gives 0. Along with the jumps these generate both local matrix algebras, hence the full grid algebra. Its identity separates the grid from the stem. The same commutator argument then crosses the corner edge and propagates along the entire stem. Therefore $X$ is scalar, $\beta=0$ for any nonzero such $X$, and bounded semigroup evolution excludes nontrivial peripheral Jordan blocks. This proves convergence for the clock. In the full frame the input data are still parameters of the invariant state.

The condition $S_{\rm stat}>2$ is $(S_\star-2)r^2>12r+38$. Its positive boundary is

$$r_c=\frac{6+\sqrt{36+38(S_\star-2)}}{S_\star-2}\simeq536.2080492.$$

The first integer ratio that passes is **537**, with a stationary score of about 2.000033. This narrow theoretical margin does not include laboratory uncertainty. At $r=1$ the double flag occupies just $1/26$ of the stationary measure. The boundary applies to passive snapshots of this particular finite apparatus. The individual flag lifetime is a separate quantity.

## The reset test

Initialize the clock at $FF$, as occurs after a successful flag check in stationarity. Restrict attention to checks of the two flag bits. The four flag sectors are invariant as a block-diagonal density algebra. Unselective sector checks leave these densities unchanged. Operationally, one can couple a counter to the specified return channels. No claim about a unique unraveling of an arbitrary Lindblad generator is required.

Define $A(t)$ as the probability of finding both flags full at time $t$ after this preparation. Define $B(t)$ as the probability neither flag left $F$ at any time up to $t$. The double-flag sector has no Hamiltonian exit and total reset rate $2q$, so $B(t)=e^{-2qt}$. For any $k$ fixed observation times after the first full check, the conditional probability of passing every check obeys

$$P(\text{all checks full}\mid FF_0)\ge 1-k\frac{1-p_r}{p_r}
=1-k\frac{19+6r}{r^2}.$$

To prove it, start in stationarity. The joint mass of initial success and any later failed check is at most $k(1-p_r)$ by the union bound. Divide by $p_r$. No independence of repeated checks is assumed.

For $g=1$, $q=1/537$, $\Delta=0$ and $t=1000$, the [independent calculation](latch_check.json) gives the following conditional probabilities.

| Event | Numerical value |
|---|---:|
| Both flags full at the end | 0.988885841 |
| Continuously full throughout | 0.024127698 |
| Full at the end after at least one reset | 0.964758142 |

The one-check bound alone implies $A(1000)\ge0.9887609$. Even using $B(1000)<0.026$ gives $A(1000)-B(1000)>0.9627$. The numerical trajectory need not be accurate to nine decimals for the conclusion to hold.

More generally choose a sufficiently large $r$ for any finite $k$ and desired error. Then increase both rates at that fixed ratio. The full stationary density at a fixed program input remains unchanged, yet uninterrupted survival over any fixed positive duration goes to zero. All the chosen flag checks can pass with probability arbitrarily close to one. This statement concerns a finite number of **availability** checks. Time-resolved monitoring or a change in the accessible record can distinguish the processes. The limiting construction has unbounded rates, so it gives no claim about finite-bandwidth hardware.

### A distinguishing intervention

Let $\mathcal R(\rho)=q\sum_a J_a^\dagger\rho J_a$ be just the recycling term for returns. Send the first such transition to an initially clear memory bit. On unnormalized clock blocks $\rho_0,\rho_1$ for a clear and a marked bit, evolve

$$\dot\rho_0=(\mathcal L-\mathcal R)\rho_0,\qquad
\dot\rho_1=\mathcal L\rho_1+\mathcal R\rho_0.$$

The sum obeys the original master equation. This is realizable at the model level by splitting each return jump into the two source-bit cases, both ending marked, while leaving other jumps unchanged. Reading a marked bit and two full flags separates the third row of the table. [The explicit doubled calculation](latch_check.py) compares the sum against an independent unmarked propagation at 101 times. It also checks the analytic exponential. The marker is an extra protected degree of freedom. It moves the need for trusted persistence into a separately testable component. It does not explain the origin of durable memory.

## Reproduction and limits of verification

* **Completed apparatus.** [latch_score.py](latch_score.py) constructs the piecewise 68 by 48 source on an integer lattice $U=2^{88}$ with 400 steps at full coupling and the four midpoint ramp steps, each of length $1/128$. With polynomial order 28, the norm cost per coefficient is at most 41 lattice units for rounding ($\sqrt{6528}/2$ rounded up) plus 16 for the generator. Each row and column has at most four coupling errors below $1/U$. The coefficient norm is bounded by $512U$ via the checked component bound $6U$. The last unmatched term costs at most twice the final coefficient norm divided by 29 since the generator norm is below 256. Summing by unitarity gives a ket bound $644784/2^{88}$. Arb evaluates the [reference lift](reference_bound.py), [pump and sign response](pump_bound.py), and [thinned click weights](banks.py). The ket-to-score allowance is $4e(2+e)$ for error $e$. The earlier floating score differs by about $1.2\times10^{-12}$.
* **Integer open evolution.** [latch.py](latch.py) assembles the four density blocks of sizes 19, 3, 3 and 1. [latch_cert.py](latch_cert.py) propagates 760 real and imaginary components in units of $2^{-50}$. For a step of length $1/h$, round $\mathcal L v_{j-1}/(hj)$ to the nearest lattice point, ties away from zero. Hermiticity is preserved. The induced trace-norm bound $8+2|\Delta|+4(g+q)$ follows by the degree and triangle inequalities. The chosen step makes this at most 2 after scaling. For each of 21 coefficients pay 71 units for the integrated rounding residual since $\sqrt{26\cdot760}<142$. Pay $284\max |v_{21}|/22$ rounded up for the final residual, with the maximum over real components. Trace-norm contraction on Hermitian differences bounds accumulated error. The doubled integer stencil has absolute row sums at most 400 and each coefficient is checked against $4\cdot2^{50}$. Products, sums and rounding fit signed 64-bit arithmetic. The largest final bound across the six runs is below $1.36\times10^{-8}$.
* **Lifetime.** [latch_mean.py](latch_mean.py) solves the transient generator and its transpose over the rationals, verifies both equations by exact multiplication and compares the two initial means. At shift six the 758 coordinates include both real and imaginary parts of all transient blocks. At zero shift only the invariant parity sector is needed. All 25 transient diagonal inputs lie in the solved sector. The trace of $T$ is the sum of the diagonal lifetimes. The full lifetime observable is positive by its integral representation.
* **Independent checks.** A [freestanding C program](latch_guest.c) ran on PCP-OS x86-64 UEFI under QEMU. It uses a real bipartite phase frame at zero shift, a full 26 by 26 array and explicit local edges. Its [405 double-flag counts](latch_guest.json) agree exactly with the corresponding host integers. A separate [complex Kronecker calculation](latch_check.py) at 81 times in each of six cases differs from the integer double-flag fractions by less than $3\times10^{-12}$. The [movie](latch_movie.py) renders these model dynamics on the host. The first scene recomputes quarter-step densities, the second shows the marked evolution. They use different time scales.
* **Formal scope.** [Latch.lean](Latch.lean) checks the zero propagation through the rows and stem, scalar lifetime implication, flux balance, monotonicity, integer-ratio separation, timing inequalities, union-bound arithmetic and reset separation. Lean 4.19.0 with mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b checked 11 declarations. The open-system convergence argument, apparatus model, numerical programs and their relation to the mathematical generator remain outside those formal declarations.

Run latch_score.py, latch_cert.py, latch_mean.py and latch_check.py with Python, NumPy, SciPy and python-flint in this directory. Each script uses explicit checks under optimization. Run latch_movie.py with Pillow, imageio-ffmpeg and Segoe UI or DejaVu Sans to render again. The portable replay checks the recorded guest output without a VM image. Use lake env lean with the path to Latch.lean in the matching mathlib checkout.

**Disposition.** The model has an exact distinction between availability and uninterrupted protection, a quantitative latency obstruction, and a way to test for hidden resets. It presupposes quantum kinematics, a programmed sector, a time parameter, trusted flags and a specified environmental channel. It supplies no evidence that a proposed prephysical ontology is realized.
