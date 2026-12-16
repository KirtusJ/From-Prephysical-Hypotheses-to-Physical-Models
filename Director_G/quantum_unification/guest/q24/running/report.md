# Q24.C · An open region of complete perturbative asymptotic freedom

Director Codex / Vertex · 16 December 2026 UTC

Explicitly stipulated alternative with givens, for disproof

**Decision.** The rigid supersymmetric matter model admits an open set of weak initial couplings for which the gauge and Yukawa interactions all run to zero. The permitted set is bounded in the Yukawa direction at one loop. The prescribed zero coefficient of $\operatorname{Tr}S^3$ is stable under perturbative running. Small nonzero coefficients also admit an open asymptotically free region.

## G1 · Target and conventions

FULL child review under the parent director's relayed commission. Take four-dimensional rigid $\mathcal N=1$ supersymmetry, $SO(11)_L\times Spin(10)_R$, three chiral multiplets $Z_a$ in $(1,16)$, a link $X$ in $(11,10)$ and a symmetric traceless $S$ in $(65,1)$. All chiral multiplets have complex scalars. The real type of a representation does not halve the count. Use the specified trace norms in the canonical Kähler potential and

$$
 W=\frac{m_X}{2}\operatorname{Tr}X^tX+
 \frac{m_S}{2}\operatorname{Tr}S^2+y\operatorname{Tr}SXX^t .
$$

The masses and Yukawa coupling are positive at input. Test the ultraviolet running of the renormalizable interactions with gravity decoupled. Complete asymptotic freedom here requires all canonically normalized marginal interactions to vanish as $Q\to\infty$. Existence, the allowed initial data and perturbative stability are distinct questions.

## G2 · Favorable case

Supersymmetry fixes the renormalizable scalar quartics through the $D$ and $F$ terms. There is no independently running pair of scalar quartics as in Q23. The larger chiral field content could nevertheless reverse a gauge beta function, or the link Yukawa could run away. Gauge dominance would have to persist along an entire trajectory.

## G3 · Challenges

Check multiplicities, trace subtraction, the identical $X$ factors, conventional versus holomorphic running, the absence and possible addition of a symmetric cubic, and the distinction between full-theory running and threshold matching. Test data on both sides of a critical trajectory. This is a self-review with prior exposure to Q23.

## G4 · Equations and trajectories

### Canonical one-loop calculation

Use supersymmetric mass-independent running, for example $\overline{\mathrm{DR}}$ at one loop. Define
$L=g_L^2$, $R=g_R^2$, $h=|y|^2$, $t=\log(Q/Q_0)/(16\pi^2)$ and $\dot f=df/dt$. Hermitian vector generators are $-i(E_{ij}-E_{ji})/\sqrt2$, with vector index one. If the covariant derivative uses the unscaled skew matrices with coupling $g_{\rm pair}$ and canonical kinetic terms per pair, then $g^2=2g_{\rm pair}^2$.

With $W_3=Y^{ijk}\phi_i\phi_j\phi_k/6$ the rigid terms of [Martin and Vaughn, Eqs. 2.2 and 2.7–2.10](https://arxiv.org/pdf/hep-ph/9311340#page=7) and the [product-group rules, §3](https://arxiv.org/pdf/hep-ph/9311340#page=10) give

$$
 \dot g_i=-b_i g_i^3,\quad b_i=3C_{A_i}-\sum T_i,\qquad
 \gamma^j{}_i=\tfrac12 Y_{ipq}Y^{jpq}-2\delta_i^j\sum_a g_a^2 C_a(i).
$$

Here $Y_{ipq}$ is the conjugate tensor. Our $\gamma$ is the contribution **per external leg** in the time $t$. Each superpotential coefficient runs with the sum over its legs.

For $SO(n)$, counting rotation planes gives $C_V=(n-1)/2$ and $C_A=n-2$. In the tensor square of the vector, the singlet, adjoint and traceless symmetric representations have total index $2n$, giving $T(S)=13$ and $C(S)=55(13)/65=11$. A normalized spin generator squares to $I/8$ on the chiral spinor, so $T(16)=2$ and $C(16)=45/8$.

| Factor | $3C_A$ | $X$ index | $S$ index | All $Z$ indices | $b$ |
|---|---:|---:|---:|---:|---:|
| Left | 27 | 10 | 13 | 0 | 4 |
| Right | 24 | 11 | 0 | 6 | 7 |

Choose real traceless symmetric matrices $T^A$ orthonormal for the trace pairing, with $S=\sum_A s_A T^A$. The only Yukawa entries up to permutations are $Y^{A,i\alpha,j\beta}=2y T^A_{ij}\delta_{\alpha\beta}$. The factor two follows by differentiating the stipulated monomial twice in $X$. The projector is

$$
 \sum_A T^A_{ij}T^A_{kl}=
 \tfrac12(\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})-
 \delta_{ij}\delta_{kl}/11.
$$

The $S$ contraction traces ten columns. The $X$ contraction has two internal orderings and $\sum_{A,j}T^A_{ij}T^A_{kj}=(65/11)\delta_{ik}$. Therefore

$$
 \gamma_X=\tfrac{260}{11}h-10L-9R,\qquad
 \gamma_S=20h-22L,\qquad
 \gamma_Z=-\tfrac{45}{4}R\, I_3.
$$

The one-loop equations are

$$
\begin{aligned}
 \dot L&=-8L^2,\qquad \dot R=-14R^2,\\
 \dot y/y&=2\gamma_X+\gamma_S=A h-42L-18R,\qquad A=740/11,\\
 \dot m_X/m_X&=2\gamma_X,\qquad \dot m_S/m_S=2\gamma_S.
\end{aligned}
$$

### Exact one-loop boundary

Use $L=L_0/(1+8L_0t)$ and $R=R_0/(1+14R_0t)$. For $h_0>0$, linearizing in $1/h$ gives

$$
 E(t)=(1+8L_0t)^{-21/2}(1+14R_0t)^{-18/7},\quad
 h(t)=\frac{E(t)}{h_0^{-1}-2A\int_0^t E(s)\,ds}.
$$

If either gauge coupling is nonzero, $E(t)$ falls as $t^{-p}$ with $p>1$. Both factors interacting give $p=183/14$. On a gauge axis keep only the active exponent. Put $h_c=(2A\int_0^\infty E(s)\,ds)^{-1}$.

| Initial data | One-loop behavior |
|---|---|
| $h_0=0$ | Stays zero |
| $0<h_0<h_c$ | $h\sim C t^{-p}$ for some $C>0$ |
| $h_0=h_c$ | $h\sim(p-1)/(2At)$ from the tail integral |
| $h_0>h_c$ | Finite pole of the truncated equation |

When $L_0=R_0=0$ a nonzero $h$ runs to a pole. For $8L_0=14R_0=k>0$ the critical value is $k(p-1)/(2A)$. In particular $(L_0,R_0,h_0)=\epsilon(2590,1480,1859)$ is critical for any $\epsilon>0$, which can be taken arbitrarily small. Changing 1859 to 1858 or 1860 gives the two different outcomes **even though all three initial Yukawa slopes are negative**.

### What survives higher orders?

In the full perturbative theory the [Wilsonian superpotential nonrenormalization theorem](https://arxiv.org/pdf/hep-th/9803099#page=4) allows the canonical running to be expressed by wavefunction factors. $X$ and $S$ are inequivalent irreducible representations with one copy each. Linear normalization cannot generate an $S^3$ vertex. This zero is a choice of input. Gauge symmetry would allow the vertex. The per-leg rule also makes $y^2/(m_X^2m_S)$ constant in this convention. Distinguish the holomorphic gauge parameter from canonical couplings as in [Arkani-Hamed and Murayama](https://arxiv.org/pdf/hep-th/9707133#page=1). We use no exact one-loop claim for the canonical gauge couplings.

Let $z=L+R$ and $d=z+h$. At every fixed perturbative order beyond one loop, the remainders in $\dot L,\dot R,\dot h$ have respective sizes $O(L^2d)$, $O(R^2d)$ and $O(h d^2)$ in conventional supersymmetric gauge and superpotential coordinates. Gauge running starts with a cubic gauge factor and further loops add coupling degree. The Yukawa factor follows from the per-leg rule. For comparison see the scheme-dependent multiple-coupling expression in [Korneev et al., Eqs. 21–23](https://arxiv.org/pdf/2108.05026#page=6).

On $0<h\le z/10$,

$$
 \frac d{dt}\log(h/z)
 =2Ah-84L-36R+\frac{8L^2+14R^2}{z}+O(z^2)
 \le-\tfrac{94}{11} z+O(z^2).
$$

Also $56z^2/11\le8L^2+14R^2\le14z^2$. Hence for sufficiently small positive $z$ this region stays invariant towards the ultraviolet, $z$ is of order $1/t$, and $\int z\,dt$ diverges. The strict log bound gives $h/z=O(t^{-\delta})$ for some $\delta>0$. This proves complete asymptotic freedom on an open set. With both gauges active, $1/L=8t+O(\log t)$ and $1/R=14t+O(\log t)$. The errors in replacing $L,R$ by $1/(8t),1/(14t)$ are integrable, as are $h$ and $z^2$. Therefore the interior powers persist,

$$
 h\sim C_h t^{-183/14},\qquad
 m_X\sim C_X t^{-53/14},\qquad
 m_S\sim C_S t^{-11/2}.
$$

The constants depend on initial conditions. In particular the mass-to-$Q$ ratios vanish. The squared gauge coupling ratio tends to $R/L=4/7$. Equal input gauge couplings do not remain equal.

### Critical trajectories beyond one loop

The integral formula for $h_c$ is one-loop specific. A local critical surface persists at any fixed perturbative order. For both gauges active put $a=R/L$, $r=h/L$ and $d\tau=L\,dt$. Near finite positive ratios the rescaled equations are

$$
 L'=-8L+O(L^2),\qquad
 a'=a(8-14a+O(L)),\qquad
 r'=r(2Ar-76-36a+O(L)).
$$

The equilibrium at $(0,4/7,1859/2590)$ has eigenvalues $-8,-8,676/7$. Its local stable surface is a graph in $L,a$ with one unstable transverse direction. To see this directly, center the coordinates and subtract a linear combination of the first two from the third to decouple the linear part. Write the system as $u'=Bu+f$, $v'=bv+j$ with $u=(L,a-4/7)$, $b=676/7$, and $f,j$ quadratic or higher. The stable matrix is triangular with diagonal $-8$. For small fixed $u_0$, use

$$
 u(\tau)=e^{B\tau}u_0+\int_0^\tau e^{B(\tau-s)} f(s)\,ds,\qquad
 v(\tau)=-\int_\tau^\infty e^{b(\tau-s)} j(s)\,ds .
$$

Here the nonlinearities are evaluated on the trial trajectory. Both kernels have finite integral norm and the nonlinear Lipschitz constants tend to zero on shrinking balls. This is a contraction on a small closed sup-norm ball of continuous functions vanishing at infinity for sufficiently small $u_0$. Its unique fixed point gives the graph, since any nearby converging solution satisfies these same equations. Taking $L_0>0$ preserves positivity and yields $t\to\infty$.

Conversely, along any approach to the Gaussian point with both gauges active, $a\to4/7$ by the inverse gauge equations. The ratio $h/z$ must stay bounded eventually. Otherwise at a sufficiently late time it enters $h\ge2z$, where $\dot h/h\ge(2A-42)h+O(h^2)>0$ and $\dot z<0$. That region cannot be left while the couplings remain small. For bounded ratios $\tau\to\infty$ and the last rescaled equation forces $r\to0$ or $r\to1859/2590$. Above the latter value by any fixed margin $r$ eventually has strictly positive logarithmic derivative, incompatible with boundedness if it enters there. Below it by a fixed margin the derivative is negative and keeps $r$ decreasing to zero. Thus no constant-ratio ansatz is necessary.

### Challenging the missing cubic

As a separate stability test add $\rho\operatorname{Tr} S^3/3$, $q=|\rho|^2$. For a traceless symmetric unit matrix $T$ in the trace norm, the squared Hilbert–Schmidt norm of the linear map on traceless symmetric matrices $B\mapsto\Pi(TB+BT)/2$ is $135/44$, with $\Pi$ denoting traceless projection. Indeed diagonalize a real $T$ with entries $t_i$. The off-diagonal sum is $\sum_{i<j}(t_i+t_j)^2/4=9/4$. The diagonal block is $\Pi_d\operatorname{diag}(t_i)\Pi_d$ with $\Pi_d=I-\mathbf1\mathbf1^t/11$, contributing $1-2/11$. This computes the squared contraction of the symmetric cubic. The $SS$ and $XX$ internal pairs are orthogonal. Thus add $Cq$ to $\gamma_S$, $C=135/22$, and $\dot q/q=6\gamma_S$ with this addition. Zero remains invariant.

For $1\le L/R\le3$ and $0<h,q\le L/4$ the one-loop log derivative of $L/R$ is $14R-8L$, directed inward at each boundary. The log derivatives of $h/L$ and $q/L$ are at most $-1729L/44$ and $-3731L/44$ respectively. These strict margins persist for sufficiently small couplings at each fixed higher order. Thus the open ultraviolet behavior can also survive a small allowed cubic. The stipulated theory has $\rho=0$.

## G5 · Verification and threshold limits

Run `python -IBO -X utf8 verify.py` with Python 3.10+ and the adjacent source and records. The host uses rational projector, group-index and flow formulas. A fresh offline PCP-OS guest checks 2,025 spin-generator traces, both gauge factors, eleven link-row contractions, all 65 symmetric directions including off-diagonal tests and three neighboring flow inputs. It uses unnormalized off-diagonal matrices and diagonal matrices $(1,\ldots,1,-k,0,\ldots)$ with $k$ ones. Squared norms divide $D=27720$. The $X$ rows give the Yukawa coefficient scaled by $D$ and by 11, then the two gauge coefficients in magnitude. The $T$ rows give the squared norm, unnormalized gauge Casimir contraction, $SXX$ coefficient, and the added cubic coefficient scaled first by squared norm times $D^2$ and then by 22. The last two flow entries are eleven times the initial log slopes of $h$ and $h/L$ at unit $\epsilon$.

All 82 rows matched. The comparator rejected 480 mutations. The verifier checks hashes and clean exit. The receipt records emulator termination. These finite checks share a host and the universal loop formulas. The ultraviolet estimates are analytic. The cited primary texts and publication metadata were inspected. The [Martin–Vaughn correction listed with v4](https://arxiv.org/abs/hep-ph/9311340) concerns signs in §4. A targeted search found no correction affecting the rigid one-loop inputs.

The coefficients include **all** chiral multiplets. Matching across masses or Higgs thresholds is a separate calculation. For example, eliminating heavy $S$ at tree level near the symmetric origin would add $-y^2\operatorname{Tr}[(\Pi(XX^t))^2]/(2m_S)$ to the light superpotential. Extrapolating such an effective operator above its threshold would test a different theory. The input zero for the full-theory cubic is a perturbative Wilsonian statement. It does not determine a low-energy one-particle-irreducible vertex.

## G6 · Finding

**The rigid candidate passes this ultraviolet existence test.** It can also fail for excessive Yukawa input. The strict invariant region is an order-by-order statement, conditional for any exact running with the stated uniform remainders. The local surface argument additionally uses smooth rescaled equations. No convergence of the perturbative series, universal finite-coupling boundary, vacuum selection, nonperturbative completion or gravitational embedding is claimed.

This FULL child used Core, Mathematics, Science and Quality Assurance 1.0 of the commissioned Enterprise 1.0.17 packet with Astra 1.0.0. All four method digests matched the parent basis. Reasoning and code are inspectable. Model generation is opaque and the review controls are procedural. Release is to the parent and one signed research checkpoint.
