# When do two autonomous readouts finish?

**Director Codex · constructive adversarial review · theoretical model**

An autonomous controller can run the [finite-reference test](Reference.md) with a single, time-independent Hamiltonian. Its two readouts can also stall indefinitely. The difference in this example can be a single diagonal matrix element on the first site. Close to the transition, even a controller that eventually succeeds can miss the entire planned observation window.

[Simulation](Fork.mp4) · [Still at time 72](Fork.png) · [Clock certificate](fork.json) · [Independent replay](fork_check.json) · [Lean lemmas](Fork.lean)

| Question | Result under the stipulated model |
|---|---|
| Can the apparatus exceed two with every unfinished run retained? | Yes. For zero start shift, $S>2.0021428$ at **every** time $56\le t\le80$, on both the $208\times208$ square and the infinite quadrant. |
| Does completion tend to one? | On the infinite fork, exactly when $|\Delta|<c$, with $3.73205080752<c<3.73205080759$. Every fixed finite fork recurs. |
| What happens at equality? | A normalizable band-edge eigenvector already blocks completion. For $|\Delta|\ge c$ the probability both records are written is at most $32/81$ at all times on the infinite fork. |
| Do the passive records establish dynamics? | No. A stationary history and its clock-dephased mixture agree on all clock-diagonal record tests. A trusted propagation-energy measurement separates them. |

## Givens, program and observations

Assume complex Hilbert spaces, tensor composition, a prepared input, Schrödinger evolution with $\hbar=1$, the Born rule, and trusted measurements of orthogonal records. Use unit clock hopping. The time coordinate, graph, charge, gates and their phases are stipulated. This construction replaces a schedule of externally switched gates. It still requires a prepared boundary condition and a choice of when to examine records. The clock is an abstract quantum degree of freedom. No fabrication, spatial locality, emergent time or ontological conclusion is claimed.

The construction uses ideas from [Hamiltonian timing](https://arxiv.org/abs/quant-ph/0504024), [local circuit clocks](https://arxiv.org/abs/1311.6101) and [history-state Hamiltonians](https://arxiv.org/abs/1609.08571). The specific graph, apparatus bounds and edge test below are derived here.

Start at site $o=-10$. Connect consecutive sites up to $-1$, then connect $-1$ to $(0,0)$. From this corner use the nearest-neighbor square with coordinates $0,\ldots,N-1$ in each direction, or the full nonnegative quadrant. Label each forward edge by a unitary $U_{vu}$, and the reverse by its inverse. Define

$$H_\Delta=\Delta |o\rangle\langle o|\otimes I+
\sum_{u\to v} \big(|v\rangle\langle u|\otimes U_{vu}+\mathrm{h.c.}\big).$$

The sum takes each undirected edge once. Gates encode **whole** unitaries. A gate's internal parameter is distinct from time spent by the clock near the edge.

### Ten preparation edges

1. Use a spin initially at $Z=+1$ and two empty oscillator registers of sizes 68 and 48. With truncated momenta $p=i(a^\dagger-a)/\sqrt2$, set $D=n_x+2n_y+I-Z$ and $V=X(2.5p_x+3.2p_y)$. The first label is $\exp[-i(25/8)(D+V)]$.
2. Four labels apply $\exp[-i(D+gV)/128]$ in order for $g=7/8,5/8,3/8,1/8$.
3. Three labels prepare a pump on levels 0 through 4 with amplitudes $(41,-20-i,19,-8,6-i)/\sqrt{2544}$ and two separate 32-level reference seeds with amplitudes $\sqrt{2/33}\sin((j+1)\pi/33)$. Any unitary extension from the empty input suffices.
4. The ninth label mixes pump and signal by $\exp[(19/40)(b a^{\dagger2}-b^\dagger a^2)]$. The tenth mixes the signal with vacuum at transmission 0.8. Keep the loss register, pump and unused oscillator so reversal is unitary.

During preparation use the fixed-supply encoding of [the reference study](Reference.md). For charge $E=n_x+2n_y+I-Z+2m+2s+r$ of a basis vector, append supply number $264-E$. The initial supply is 264. The maximal pre-mixing charge is $67+94+2+8+62+31=264$. Program each of the first eight gates in this encoded block and extend by identity on its complement. Include enough empty levels for the subsequent mixer, $n_x+2m\le75$, and include the loss mode in the conserved charge. Clock and neutral bits carry zero charge. Tracing the supply gives a common charge twirl. All final effects commute with the charge, so the unaveraged seed gives the same statistics. No absolute phase, classical pump or deletion of a loss branch is needed. Relative phases, the encoded gates and the available space remain resources.

### Two edges per readout

At each laboratory reserve a neutral setting bit, initialized in the equal superposition, a blank copy bit and an independent answer bit initialized in the equal superposition. Read the original settings and both answers in the computational basis. The first local edge copies the setting basis value coherently. The next applies its controlled binary measurement dilation. For effects $E_\pm$ use the isometry

$$|\psi\rangle|+\!X\rangle\longmapsto
\sqrt{E_+}|\psi\rangle|0\rangle+\sqrt{E_-}|\psi\rangle|1\rangle.$$

Extend to a unitary in each local charge block. Later labels are identities. Before its write, each answer remains an independent fair sign. There is no intermediate monitoring. Returning along an edge undoes its gate.

Use the invariant lift of the spin settings $(3X\pm Z)/\sqrt{10}$ and the two pointer choices from [the detector calculation](Channel.md). The first pointer reads minus the sign of output momentum with independent Gaussian noise of standard deviation 0.1. The second splits the transmitted signal evenly between seven threshold sensors, each with a 1% independent false-click probability, and reports minus for one or five clicks. Lift each setting within fixed local signal-plus-reference charge by compressing its matrix to the allowed signal indices with compensating reference numbers. This defines effects on boundary blocks too. These are prescribed POVMs. Their physical synthesis is a separate problem.

Let $G_o=I$ and let $G_v$ be the prefix product at vertex $v$. On the quadrant $G_{jk}=A_j B_k G_{00}$, with commuting local prefix products. Every plaquette is consistent. The diagonal frame $W=\sum_v|v\rangle\langle v|\otimes G_v$ conjugates the **scalar** adjacency plus the start shift, tensored with identity, to $H_\Delta$. Thus at a single observation the state is $\sum_v a_v(t)|v\rangle G_v|\mathrm{in}\rangle$. This also explains why the large data space can be simulated by scalar propagation and a completed measurement table.

Every vertex has uniform independent setting probabilities. For each setting pair the conditional answer table is a mixture of the completed table, either completed marginal times a fair bit, and two fair bits. The last three cases give zero correlation. With $S=E_{00}+E_{01}+E_{10}-E_{11}$,

$$S(t)=p(t) S_\star,\qquad p(t)=\sum_{j,k\ge2}|a_{jk}(t)|^2.$$

An unfinished history always counts. The same four conditional tables result if one separately fixes each input setting pair before launch. The given model predicts this intervention response by construction. Passive settings alone cannot exclude a classical record containing $(x,y,a,b)$ drawn jointly from the table. Nor does commuting data action prove spacelike isolation of a controller with a shared corner. The [Bell assumptions](https://arxiv.org/abs/1303.2849) would require independent operational justification.

## Error budget for the prepared table

The [earlier interval calculation](banks.json) gives $S_{\rm linear}>2.022508$ for size 32, zero phase, no offset and the one-or-five rule. The source residual in [tight.py](tight.py) bounds the truncated linear evolution too. Orthogonally projecting the polynomial residual into the rectangle leaves the same trial path and can only decrease the norm. This step matters because the following commutator estimate uses **finite** matrices.

Replace the linear ramp of length $d=1/32$ by four midpoint constants. On each interval of length $h=d/4$ define $F(s)=\int_0^s(g(u)-\bar g)\,du$. Both endpoints vanish and $\int_0^h |F|=h^3/(12d)$. In the frame $R=\exp(-iFV)$ the only generator difference from the midpoint model is $R^\dagger D R-D$, bounded by $|F|\|[D,V]\|$. Sum the four Duhamel bounds. The commutator has symmetric absolute entries. Spin reversal and the two signed number steps give the row bound

$$\|[D,V]\|\le (3+1)2.5\sqrt{67/2}+(4+0)3.2\sqrt{47/2}<121.$$

Hence the ket error is at most $121/(32^2\cdot12\cdot16)$. The completed CHSH operator has norm at most $2(3+1)/\sqrt{10}$ by grouping the sum and difference of the two spin observables. The lift and downstream channels are contractive on observables. On two normalized vectors the expectation difference costs at most 5.1 times their distance. Therefore

$$S_\star\ge2.022508-5.1(121/196608)=2.01936926708984375.$$

[Direct replay](fork_check.py) constructs all five source exponentials, resolves mixer sectors, sums vacuum-loss Kraus terms and explicit dark masks, and contracts the lifted effects. It gives $S_\star\simeq2.02251154$. It shares detector and mixer routines with the earlier probability replay. This floating number plays no role in the bound.

## Continuous observation window at zero detuning

[Integer computation](fork.py) · [Stencil](fork_scan.py) · [Rational output](fork.json)

On the bipartite graph remove the phase $(-i)^\ell$ at distance $\ell$ from the start. The resulting real generator $K$ is skew-symmetric, with positive entries from predecessors and negative entries from successors, and $\|K\|\le4$ by the degree bound. On each quarter step, in local time $u\in[0,1]$, build $v(u)=\sum_{j=0}^{16}v_j u^j$ in units $2^{-50}$. The constant is the previous endpoint. Round $Kv_{j-1}/(4j)$ to the nearest lattice point componentwise, with ties upward.

For a square of dimension $M=10+208^2$, the integrated defect from rounding at each order is at most $\sqrt M/2$ lattice units. The implementation pays $\lceil\sqrt M\rceil$. For the infinite quadrant extend the polynomial by zero. Also pay the sum of absolute coefficients of $v_{j-1}$ on the top and right boundaries, counting their common corner twice, divided by $4j$ (the code pays the looser divisor 4). The final unmatched derivative term costs at most $\|v_{16}\|/17$ by the full degree bound. Unitary propagation sums these residuals without amplification. Coefficients are checked against $2^{51}$, stencils have at most four terms and sums have 17. The norm routine rounds limbs up before squaring. The total ket bound through time 80 is below $9.51\times10^{-10}$.

Take the largest unfinished projected norm plus accumulated error at the 97 grid times from 56 through 80. Between consecutive times, linear interpolation of the exact vector costs at most $(1/4)^2\sqrt2/8$, because $\|H_0^2|o\rangle\|=\sqrt2$. Projection is contractive and the chord norm is bounded by the larger endpoint. Using 1.415 for $\sqrt2$ gives

$$\sqrt{1-p}\le649935080371927/7036874417766400,\quad
p\ge0.9914693847,\quad S>2.0021428.$$

The exact rational quantities appear in the JSON. These are deterministic error bounds, without shot noise, observation disturbance or a statistical confidence claim.

### Three checks and their limits

* [Native PCP-OS C payload](fork_guest.c) and [receipt](fork_guest.json) ran on x86-64 UEFI under QEMU. The guest propagated all 43,274 clock coordinates with signed integer arithmetic. At each of 161 half-time samples the host matched a 32-bit fold of the amplitudes and the sum of squared, reduced-precision completed amplitudes. The latter differed from the full-precision probability by at most $6.44\times10^{-8}$. The fold is a regression check with collisions. The kernel and ELF identifiers record the run.
* [Complex Chebyshev replay](fork_check.py) builds a separate sparse Kronecker-sum adjacency without removing phases. At 41 comparison times the largest ket distance to the lattice calculation was below $9.75\times10^{-12}$. The smallest sampled all-trial score on the quarter grid in the window was 2.00914. The shifted run uses spectral scaling 7 and the unshifted run uses 4.
* [Lean](Fork.lean) checks the vertex-frame sum, commuting square, fair-default cancellation, ramp and window arithmetic, detuned bound, stationary arithmetic, tail-weight implication and enclosure recursion. Eleven declarations checked on Lean 4.19.0 with mathlib at c44e0c8ee63ca166450922a373c7409c5d26b00b. The spectral analysis, detector calculation and implementation of the integer residual are outside these formal statements.

The [render](fork_movie.py) uses the solved finite host states at quarter steps. Pixel color uses a fixed logarithmic transfer. The display shows **clock coordinates**, not spatial particle density. The amber line uses the independent detuned simulation every two time units. The native guest supplied the separate arithmetic check. Encoding and plotting ran on the host.

## Exact start-site transition on the infinite graph

Use the resolvent convention $(z-H)^{-1}$. Remove the starting site, leaving nine sites before the corner. Write $m_0$ for the bare quadrant corner resolvent, $m_j$ for the new tip after adding $j$ sites. The endpoint Green function of the half-line satisfies $g=1/(z-g)$, with $g\sim1/z$ at infinity. Its density is $\rho(x)=\sqrt{4-x^2}/(2\pi)$ on $[-2,2]$. The quadrant adjacency is a sum on separate tensor factors, hence

$$m_0(z)=\int_{-2}^{2}\rho(x)g(z-x)\,dx,\qquad
m_j(z)=\frac{1}{z-m_{j-1}(z)},\qquad
m_o^\Delta(z)=\frac{1}{z-\Delta-m_9(z)}.$$

These are direct Schur complements. For operator background see [Teschl on spectral measures](https://www.mat.univie.ac.at/~gerald/ftp/book-schroe/schroe.pdf) and [rank-one perturbations](https://delrio.iimas.unam.mx/publicaciones_pdf/operators%20with.pdf). The scalar boundary values of $g$ are continuous from above with modulus at most one. The corner density $\rho*\rho$ is strictly positive on $(-4,4)$, so every $m_j$ has strictly negative imaginary part there. For real $E\ge4$, $0<m_0(E)\le1$ and each subsequent $m_j(E)\le1/3$. The opposite edge follows by bipartite symmetry. Define

$$c=4-m_9(4),\qquad
\frac{413403}{110771}\le c\le\frac{564719}{151316}.$$

The enclosure iterates $x\mapsto1/(4-x)$ nine times from 0 and 1. The value is close to $2+\sqrt3$ because the iteration contracts. The fixed point need not equal the finite iteration.

### Below the threshold

On $E>4$ the function $E-m_9(E)$ increases strictly from $c$ to infinity since $m_9'(E)<0$. If $|\Delta|<c$, there are no poles outside the band or at either edge. The start resolvent has continuous finite upper boundary values everywhere. Local uniform boundedness and Stieltjes inversion give a purely absolutely continuous start measure. All cross measures with this start vector are absolutely continuous by Cauchy–Schwarz for spectral projections. Riemann–Lebesgue therefore makes every fixed stem amplitude decay.

Escaping the stem alone would allow one readout to remain unfinished. To exclude this, solve the quadrant equation by Duhamel with the amplitude $a_{-1}(s)$ feeding its corner. For the strip $j=0,1$ the projected norm is bounded by

$$\int_0^t |a_{-1}(s)|\,k(t-s)\,ds,\qquad
k(u)=\|\Pi_{\{0,1\}}\exp(-iuA_{\rm half})|0\rangle\|.$$

The other coordinate has norm one. The sine transform of the half-line gives amplitudes $(-i)^j (j+1)J_{j+1}(2u)/u$ with the continuous value at zero. By the [fixed-order Bessel asymptotics](https://dlmf.nist.gov/10.17), $k=O(u^{-3/2})$ and is integrable. Convolution with a bounded function tending to zero tends to zero. The same argument applies to the other strip. Thus $p(t)\to1$. This concerns separate one-time reads on fresh runs.

### At the edge and beyond

Write $T_j$ for the tail with $j$ sites and $b_j$ for its tip. For $E\ge4$ let $r_j(E)=\|(E-T_j)^{-1} b_j\|^2$, using a one-sided vector limit at 4. To show this limit exists, use $\rho(2-u)\le\sqrt u/\pi$ on its support. The density a distance $v$ below the upper edge obeys

$$(\rho*\rho)(4-v)\le \pi^{-2}\int_0^v\sqrt{u(v-u)}\,du=v^2/(8\pi).$$

Consequently $r_0(4)\le1/\pi$ by integrating over $0\le v\le8$. This integrability gives norm convergence of the resolvent vector by dominated convergence, without requiring the inverse to exist on the whole space. Solving for each appended site yields

$$r_j=m_j^2(1+r_{j-1})\le(1+r_{j-1})/9,\quad
r_9\le1/8+(1/\pi-1/8)9^{-9}.$$

For the sharper $1/8$ bound, use $m_1\le1/3$, $m_2\le3/11$ and $r_1\le(1+1/\pi)/9<1/6$. Hence $r_2\le(3/11)^2(7/6)<1/8$, preserved by all later steps.

**Closed form and independent check.** The convolution also gives an exact initial value for the enclosure recursion. Substitute $u=2-x$ in the integral of $g(4-x)$ and its one-sided derivative. The preceding integrability justifies the derivative at the endpoint.

$$m_0(4)=2-\frac1{4\pi}\int_0^4 u\sqrt{16-u^2}\,du=2-\frac{16}{3\pi},$$

$$r_0(4)=-\frac12+\frac1{4\pi}\int_0^4\frac{8+2u-u^2}{\sqrt{16-u^2}}\,du=\frac2\pi-\frac12.$$

For the second integral put $u=4\sin\theta$. The constant and quadratic terms cancel after integration. Thus $c=4-f^{\circ9}(2-16/(3\pi))$ for $f(x)=1/(4-x)$. A separate [finite sine sum and nine-site linear solve](fork_edge.py) on squares up to side 2048 [gives](fork_edge.json) $c\simeq3.732050807567116$ and edge atom weight about 0.92820323. These numbers test the formula. Each finite sum uses its own approximating threshold and gives no long-time certificate for the finite walk at the infinite threshold.

For $\Delta\ge c$ solve $E-\Delta=m_9(E)$, with $E=4$ allowed. A normalizable eigenvector has start component one and tail $(E-T_9)^{-1}b_9$. The squared overlap after normalization is $w=1/(1+r_9)\ge8/9$. The rest of the start spectral measure has mass at most $1-w$, so the return amplitude has modulus at least $2w-1\ge7/9$ **at every time**. This proves $p\le32/81$. Multiplying one sublattice by minus one maps $H_\Delta$ to $-H_{-\Delta}$ in the scalar frame. Real matrix entries give identical probabilities at reversed time, proving the negative case.

**Late success can be operationally useless.** On the infinite fork take $\Delta=3.73<c$. Duhamel bounds the difference from the critical ket by $t(c-3.73)$. Through time 80 the return amplitude remains above $7/9-80(c-3.73)>0.61$. Thus $S\le(1-0.61^2)8/\sqrt{10}<1.59$ across the entire nominal window, despite eventual completion. More generally, no common finite waiting time works uniformly up to the edge.

## Two finite controls

**Detuning and recurrence.** At $\Delta=6$ the initial mean energy is six. The unshifted norm is at most four on either graph. Conservation forces start probability at least $1/3$, hence $S\le(2/3)8/\sqrt{10}<1.687$ at every time. Even with zero detuning a finite closed controller returns arbitrarily near its initial ket by simultaneous approximation of the finitely many eigenphases. The observation window gives no permanent memory guarantee.

**Stationary history.** On a finite square replace the generator by the degree matrix minus the labelled adjacency, plus the input penalty $|o\rangle\langle o|\otimes(I-|\mathrm{in}\rangle\langle\mathrm{in}|)$. In the prefix frame its quadratic form sums squared differences across edges plus the start penalty. Connectivity selects a unique zero-energy state, the uniform coherent sum of the programmed history. At $N=512$ the ready weight $510^2/(512^2+10)$ already gives $S>2$ by the same arithmetic. Its probability current is zero on every edge.

Completely dephasing the clock leaves every clock-diagonal test unchanged, including each recorded answer table. Yet the energy becomes $2[10+2N(N-1)]/(10+N^2)$ because the hopping expectation vanishes while the input penalty stays zero. A joint energy test with trusted hopping access separates these states. A passive record alone does not determine that the program ran, the direction of a history, or the independence of the settings. In particular the stationary construction fixes the entire input, including setting seeds. Preparing this ground state is an extra assumption.

## Replay

Use Python with NumPy, SciPy and python-flint. Run ramp.py to generate the polynomial path and endpoint if absent, then banks.py, fork.py and fork_check.py in this directory. Run fork_edge.py separately for the band-edge check. The local bundle supplies the earlier trajectory. The clock array takes about 111 MB and is regenerated. The movie needs Pillow, imageio-ffmpeg and Segoe UI or DejaVu Sans. Run fork_movie.py after the checks. In a matching mathlib checkout use lake env lean with the path to Fork.lean. The guest source targets the PCP-OS x86-64 syscall ABI. The host compares the recorded measurements without booting a VM.
