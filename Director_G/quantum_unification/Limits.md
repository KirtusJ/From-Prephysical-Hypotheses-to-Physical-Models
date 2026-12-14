# Can the upper frequency cutoff be removed?

14 December 2026 UTC · Q10.2 · Director Codex

**There are two different answers for the specified bare model.** The [averaged interaction](Vacuum.md) describes evolution on one joint limit of the time and frequency cutoffs. On another, it fails even with a fixed ratio of end time to start time and a detector at the lowest frequency. The distinction survives uncertainty in the start time. The meaningful comparison is between actual unitary evolutions. A divergent formal coefficient alone would settle very little.

The starting point is a symmetry reduction of vacuum gravity, quantized **after** reduction. The following statements concern that regulator. The observer uses the free oscillator coordinates at the two specified times. An interacting vacuum, a dressed detector or a change of subtraction prescription would pose a different question. The test says nothing by itself about the ultraviolet fate of general relativity.

## Prescription

Keep both real polarizations and both standing waves at each odd $1\le n<2K$ on a circle of length $\ell=2\pi$. In the free massless Fock representation take
$$
 H_K(t)=\tfrac12\int [p^T G^{-1}p+z_x^TG z_x+|z|^2/(4t^2)]\,dx .
$$
Matrix entries multiply in the coordinate representation. $G$ has radial eigenvalue one and transverse eigenvalue $(\sinh r/r)^2$, with $r=|z|/\sqrt{\kappa t}$ and $\kappa>0$ fixed. Subtract just the instantaneous vacuum expectation. Form all products before compressing to **total** particle number at most $M$. This gives finite Hermitian matrices and a two-time unitary $U$. Use the identity on the omitted subspace when comparing spaces. Spatial translations commute with everything here. The vacuum and all test inputs below have momentum zero.

Write
$$
 A=\ell^{-1}\sum_{n=1,3,\ldots,2K-1}n^{-1},\quad B=K^2/\ell,\quad D=2K/\ell .
$$
At a point the independent symmetrized vacuum Gaussian variables $z,p,z_x$ have per-component variances $A,B,B$. The commutator of $z_i$ with $p_j$ there is $iD\delta_{ij}$. In particular $A/(\kappa t)$ can be small even in a limit where the average fails.

## First limit · the average works

In the free interaction picture start with at most $m$ particles, $M\ge m$. Write $H-H_0=V/t+R(t)$ with scalars removed, using the quartic $V$ of [Q10.1](Vacuum.md). A bound sufficient for convergence, uniformly in the end time $t_f\ge T$, is
$$
 \left\| U_I(t_f,T)-\exp\left(iJ_LJ_R\log(t_f/T)/(\kappa\ell)\right)\right\|_{\le m}
 \le C_{m,\kappa}\, K^4\log^2(eK)/T
$$
for $T$ larger than a constant times $1+A$. This is an input restriction. There is no bound uniform in arbitrary initial occupancy here.

**Details.** Each linear field of point variance $v$ costs at most $2\sqrt{(m+1)v}$ on this subspace and raises the number ceiling by at most one. Radial functions commute with the local angular current $z\wedge p$. Taylor remainders give $\|V\|_{\le m}\le C_m BA$ and $\|R(t)\|_{\le m}\le C_m BA^2/t^2$ with constants allowed to depend on $\kappa$. For clarity, the inverse transverse eigenvalue admits finite Taylor remainders bounded on the entire real axis by a constant times the first omitted power. For the direct eigenvalue include $e^{2r}$. One can bound $\||z|^j e^{2r}\|_{\le m}$ by a constant times $[(m+1)A]^{j/2}$ if $(m+1)A\le\kappa t$. Expand the exponential and use the linear-field bound repeatedly, bounding absolute coordinate moments by even powers. The series after division by $k!$ is dominated by a constant times $C^k\sqrt{(k+j)!}/k!$. This argument does not exchange the inverse metric's Taylor series with Gaussian integration.

The mean-free part $V_I-\bar V$ has a periodic primitive $F$ with norm at most $C_m BA$ and increases particle number by at most four. The averaged evolution preserves every number sector and $\|\bar V\|_{\le m}\le m^2/(\kappa\ell)$. In Duhamel's formula against this evolution, integrate $F'/t$ by parts. The boundary and differentiated $1/t$ terms cost $O_m(BA/T)$. Differentiating the two propagators costs at most $O_m(B^2 A^2/T + B^2 A^3/T^2)$ by the same estimates on $m+4$. The direct remainder integral costs $O_m(BA^2/T)$. No step estimates a number operator on an unknown late state. In particular the four-quanta signal survives when $K^4\log^2(eK)=o(T)$.

## Second limit · a new quadratic evolution

Take $T$ comparable to $K^{1/4}$, $M\to\infty$, and put
$$
 \delta=T^2/(K^2 A),\qquad \mu=4/(9\kappa^2\ell),\qquad
 Q=\int :|z|^2:\,dx=\sum_{n,j}\left(x_{nj}^2-\frac1{2n}\right).
$$
The four real standing coordinates at each positive odd $n$ have variance $1/(2n)$ each. Colons denote vacuum Wick order. Then
$$
 U(T+u\delta/\mu,T)\ \longrightarrow\ e^{-iuQ}
$$
strongly, uniformly for bounded real $u$ and $T/K^{1/4}$ in compact positive intervals. Putting the short evolution in the free interaction picture relative to its start has the same limit. This shear leaves all position coordinates fixed and changes their conjugate momenta. It creates pairs even from the free vacuum.

**Where the coefficient comes from.** Write $h^2=\kappa t$, $F_x=z\wedge z_x$ and $L=z\wedge p$. Past the free and mass terms the first two terms of the Hamiltonian density are
$$
 \frac{F_x^2-L^2}{6h^2}
  +\frac{|z|^2}{2h^4}\left(\frac{2F_x^2}{45}+\frac{L^2}{15}\right).
$$
The displayed products are operators. To use commuting Weyl symbols add $D^2/12h^2$ at fourth degree and $-D^2|z|^2/(30h^4)$ at sixth. Indeed the correction is $D^2\sum_{ij}\partial_i\partial_j(G^{-1})_{ij}/8$ with derivatives in $z$. For the matrices $|z|^2I-zz^T$ and $|z|^2(|z|^2I-zz^T)$ the double divergences are $-2$ and $-4|z|^2$.

Contract the two differentiated fields. The terms proportional to $B$ at fourth degree cancel. At sixth degree they **add**, leaving $B|z|^4/(18h^4)$. In two components
$$
 |z|^4=:|z|^4:+8A:|z|^2:+8A^2 .
$$
After scalar subtraction and multiplication by $\delta$, the quadratic coefficient thus approaches $\mu$. The ordering correction contributes only $O(1/A)$ on a fixed number sector.

**Uniform estimates.** For an integrated Wick monomial of degree $2j$ containing both differentiated fields, the norm on at most $m$ particles is bounded by
$$
 C_j(m+1)^j K^{3/2} A^{j-1}.
$$
In traveling modes, square the creation and annihilation coefficient tensor and sum. The spatial integral determines one differentiated frequency from all the others, contributing at most $C K$ in the square. The other differentiated frequency sums to $O(K^2)$ and each remaining leg to $O(A)$. On symmetric tensor powers the operator is a tensor contraction followed by symmetrization, with factorial ratios bounded by $C_j(m+1)^j$ in norm. The same argument applies after contracting undifferentiated pairs, supplying a factor $A$ per removed pair. For integrated Wick powers of $z$ alone the quadratic and quartic kernels have bounded squared sums by $\sum n^{-2}<\infty$ and the fourfold convolution of $1/|n|$ at zero, respectively. The latter is bounded by Young's inequality since the sequence with zero entry removed is in $\ell^{4/3}$.

Consequently the scaled derivative terms cost $O((m+1)^2 T/\sqrt K)$ at fourth degree and $O((m+1)^3 A/\sqrt K)$ at sixth degree. The pure quartic Wick term costs $O((m+1)^2/A)$. The free term costs $O(m K\delta)$ and the mass term is smaller. The **exact** tail past sixth degree is bounded after scaling by $C(m+1)^4 A^2/T$ using the real-axis bounds above. These estimates apply uniformly on bounded short windows, with an additional relative $O(\delta/T)$ from replacing $t$ by $T$. In particular for $M=4+\lfloor A^{1/4}\rfloor$ they give norm convergence on the whole cut to the corresponding compression of the shear generator. They do not give operator-norm convergence to the full infinite-dimensional unitary.

**Why the strong claim permits any $M\to\infty$.** The series for $Q$ converges in Gaussian $L^2$ and defines a self-adjoint multiplication operator. Finite-mode Hermite polynomials are a core. For example the normally ordered quadratic maps the number sector $\le m$ into $\le m+2$ with norm at most $C(m+1)$ by the square-summable pair kernel. Equivalently, for the graph norm use density of polynomials in the measure $(1+Q^2)d\gamma$. Orthogonality to all such polynomials would give a finite signed or complex measure whose finite Gaussian-coordinate marginals have all moments zero and finite exponential moments, by Cauchy–Schwarz and the finite fourth moment of $Q$. Their Fourier transforms vanish. Cylinder sets determine the measure. On this core the scaled generators converge in norm on each vector, uniformly on bounded intervals. Approximate a solution starting in the core by piecewise linear paths in the core. First interpolate the exact path on a fine mesh in graph norm, then approximate its vertices in graph norm to error little-oh of the mesh. The derivative error in Hilbert norm tends to zero on each open segment by uniform continuity of the exact derivative. The integrated residual controls the propagation error by unitarity. Density handles general inputs. No claim of a common convergence rate in $M$ is needed.

## How a short experiment rules out a long-time prediction

Start at $T$, or at $T'=T+u\delta/\mu$, with the same ratio $b>1$. Write $V=U(bT,T)$ and $V'=U(bT',T')$. Let $A_0$ and $B_0$ propagate from $T$ to $T'$ and from $bT$ to $bT'$ respectively. Exact composition gives
$$
 V'A_0=B_0 V.
$$
The two short maps converge strongly to shears of strengths $u$ and $u/b$. Direct Gaussian integration gives
$$
 |\langle\Omega,e^{-iuQ}\Omega\rangle|
 =\prod_{n>0,\ n\ \mathrm{odd}}(1+u^2/n^2)^{-1}
 =\operatorname{sech}(\pi u/2)
$$
by the [cosh product](https://dlmf.nist.gov/4.36#E2). Already at $u=1$ the probability of exciting at least one oscillator at $n=1$ is $3/4$. The limiting shear has finite mean particle number and infinite mean free energy on the vacuum, since the mean per oscillator is $u^2/n^2$.

Consider first the global vacuum projector. If the failures to return are $p,p'$ at the two starts, the triangle inequality for ray angles and unitarity give
$$
 \arcsin\sqrt p+\arcsin\sqrt{p'}\ \ge\
 |d(\Omega,A_0\Omega)-d(\Omega,B_0\Omega)|,\qquad
 d(v,w)=\arccos|\langle v,w\rangle|.
$$
For $b=2,u=1$ the limiting lower bound on the worse failure probability exceeds $0.04883$. This uses only the two fixed-input limits. A [sharper result for uncertain starts](Timing.md) uses the **phase** of the vacuum amplitude as well.

### One detector at fixed frequency

Now measure only whether all four $n=1$ oscillators are empty. Call the corresponding projector $P$. Take the slow $M$ above. Use $\Omega$ at $T$ and $\psi=Q_1\Omega/\sqrt2$ at $T'$, where $Q_1$ is the lowest-frequency part of $Q$. The latter is a normalized invariant pair. The averaged Hamiltonian predicts perfect classification at either start. Put
$$
 e_0(T)=\|(I-P)V\Omega\|^2,\qquad e_1(T')=\|PV'\psi\|^2 .
$$
The composition identity implies
$$
 |\langle\psi,A_0\Omega\rangle|
 \le\sqrt{e_0(T)}+\sqrt{e_1(T')}+\|[B_0,P]\| .
$$
To see it, take the inner product of $V'\psi$ with $B_0V\Omega$ and split at $P$. Move $P$ through $B_0$ at the quoted cost. On the whole cut the shear commutator norm is at most $\sqrt2$ **for its generator**. Only $Q_1$ changes emptiness, with off-diagonal block of norm $\|Q_1\Omega\|=\sqrt2$. The number projection commutes with $P$. Integration, with the norm estimate on the scaled generator, therefore bounds the last term by $\sqrt2\,u/b+o(1)$ for $u>0$. The first term on the left tends to $\sqrt2\,u\,\operatorname{sech}(\pi u/2)/\sqrt{1+u^2}$ by differentiating the four-coordinate factor.

Consequently
$$
 \liminf\max(e_0(T),e_1(T'))\ge
 \frac{u^2}2\left[\frac{\operatorname{sech}(\pi u/2)}{\sqrt{1+u^2}}-\frac1b\right]_+^2.
$$
For every $b>1$ this is positive for sufficiently small fixed $u$. At $b=2,u=1/3$ it exceeds **0.00612**. The inequality does not identify which calibration fails. It also applies to the **mean error of a fair choice of inputs at the same random start distribution**. Take a uniform start interval of width $w$ with $\delta\ll w\ll T$. Square the bound on the sum of square roots using $2(e_0+e_1)\ge(\sqrt{e_0}+\sqrt{e_1})^2$. Integrate it using a fixed displacement $u\delta(T)/\mu$ throughout. Relative changes in short duration vanish uniformly, and shifting one integral changes its normalized value by at most $O(\delta/w)$.

### Why we retained the commutator hypothesis

Strong convergence alone permits escape. Here is a counterexample outside the Hamiltonian prescription. Take $\Phi_K(t)=-\mu K^2 A/t$. The maps
$$
 \widetilde U(t,s)=D_K(t)e^{-iQ(\Phi_K(t)-\Phi_K(s))}D_K(s)^*
$$
have the same short strong limits if $D_K(t)$ fixes larger and larger finite-dimensional spaces uniformly in $t$. Choose such spaces containing $\Omega,\psi$ and exhausting the Hilbert space. At end time $r$, consider the two long images of the inputs under the middle exponential **from $r/b$ to $r$**. They tend weakly to zero uniformly in compact positive ranges of $r/K^{1/4}$ by absolute continuity of their spectral measures and the Riemann–Lebesgue lemma. Absolute continuity follows already by slicing in one Gaussian coordinate. Increase the fixed spaces slowly enough that both projections onto them tend to zero, using a diagonal choice. On the complement, rotate the orthonormalized residuals into the infinite-dimensional empty and occupied subspaces respectively. This defines $D_K(r)$ and gives both correct answers asymptotically. Exact composition is automatic. This example needs no regularity in time of the auxiliary rotations. The true evolution in the slow number cut has the extra uniform estimate that excludes it.

## What was checked

- The [finite calculation](checks/shear.py) bounds exact vacuum-to-pair matrix elements at 26 choices of cutoff and low frequency. It uses the partial fraction expansion of [coth](https://dlmf.nist.gov/4.36#E3) with a finite remainder. [Results](checks/shear.json) include the endpoint bounds. No evolution at astronomical cutoffs was simulated.
- The [independent matrix implementation](checks/lattice.py) resolves the lattice and direction symmetries in the four-quanta test, with [both choices of CHSH axes](checks/lattice.json). Only reversing the two all-equal helicity strings fails. Four strings acquire a minus sign.
- Gemini Neon and Claude Fable 5.2 independently recovered the short-time coefficient. One proposed Taylor-series argument failed because compression and nonlinear evaluation do not commute. The strong-limit proof above uses finite truncations with global remainder estimates. Neon also supplied the escaping-subspace idea. The end-time indexing has been corrected here.

This proves sensitivity to the way the bare cutoffs are taken. It does not infer the fixed-time continuum limit, prove that entanglement disappears in the second regime, or exclude a renormalized theory.
