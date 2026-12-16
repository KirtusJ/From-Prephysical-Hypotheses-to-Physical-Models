# Q23.C · The link quartics obstruct complete asymptotic freedom

Director Codex / Vertex · 16 December 2026 UTC

Explicitly stipulated candidate with givens, for disproof

**Decision.** No trajectory with either gauge factor interacting can approach the Gaussian point in this weak-coupling system. The proof allows arbitrary running coupling ratios, including unbounded quartic-to-gauge ratios. At one loop there is a finite upper bound on the running interval. The obstruction persists for the higher-order remainders specified below. It does not decide the existence of a different ultraviolet completion.

## G1 · Target

FULL child review under the parent director's relayed commission. Test the flat four-dimensional matter sector of $SO(11)_L\times Spin(10)_R$. Take one canonically normalized real $11\times10$ bifundamental $\Sigma$ and three left Weyl $\mathbf{16}$'s of the right factor. There are no Yukawa couplings or additional matter fields. Write

$$
 S=\Sigma^t\Sigma,\qquad T=\operatorname{Tr} S,\qquad P=\operatorname{Tr} S^2,\qquad
 V=uT^2+vP-\mu^2 T+\text{constant}.
$$

Take $\mu^2>0$, $v>0$ and $v+10u>0$ at input. Complete asymptotic freedom requires all four marginal couplings to tend to zero as the renormalization scale $Q$ tends to infinity. Use the mass-independent $\overline{\mathrm{MS}}$ equations for the full theory above its symmetry-breaking thresholds. The mass term and vacuum constant do not enter these marginal one-loop equations. Gravity is decoupled. At fourth degree each group allows only pair contractions of the four vector indices. Equal row and column pairings give $T^2$ and distinct pairings give $P$. There are too few indices for an invariant volume tensor. A Yukawa vertex linear in the link would leave a single unpaired left vector.

## G2 · Favorable case

Both gauge factors have positive coefficients of asymptotic freedom. Gauge interactions supply negative terms linear in each quartic. They can in principle compete with scalar loops. A favorable solution could require tuning the input values. The one-gauge, one-quartic example of [Giudice et al., §2.3](https://arxiv.org/pdf/1412.2769#page=10) motivates testing a running ratio. Here neither gauge nor scalar ratios are prescribed.

## G3 · Challenges

Distinguish real and complex link multiplicities, Weyl and Dirac counting, generator normalizations and the mixed gauge term. Derive the crucial projection independently of the two individual quartics. Allow either gauge axis, either sign of the quartics, and a hierarchy with gauge couplings arbitrarily small compared with the quartics. Test whether a perturbative correction can upset the bound. This is a self-review with prior exposure to the program.

## G4 · Derivation

### Gauge coefficients

Use Hermitian vector generators $-i(E_{ab}-E_{ba})/\sqrt2$ and canonical gauge kinetic terms per independent pair. Thus $\operatorname{tr}_{\rm vec}T^A T^B=\delta^{AB}$. Put

$$
 x=g_L^2,\quad y=g_R^2,\qquad t=\frac{\log(Q/Q_0)}{16\pi^2},
 \qquad \dot f=df/dt.
$$

If the covariant derivative instead uses the unscaled real skew matrices with coupling $g_{\rm pair}$, use $g^2=2g_{\rm pair}^2$ in these formulas.

In this convention the vector Casimir is $(n-1)/2$ by counting planes through one axis. Each plane generator brackets nontrivially with $2(n-2)$ others, with squared coefficient $1/2$, so the adjoint Casimir is $n-2$. A normalized spin generator is $-i\Gamma_a\Gamma_b/(2\sqrt2)$ for Euclidean Clifford matrices. Its square is $I/8$, hence the chiral $\mathbf{16}$ has index 2.

For $\dot g=-b g^3$ use $b=11 C_A/3-2\sum_{\rm Weyl}T_f/3-\sum_{\rm real}T_s/6$ from [Luo, Wang and Xiao, Eq. 30](https://arxiv.org/pdf/hep-ph/0211440#page=3).

| Factor | $C_A$ | Real scalar index | Weyl index | $b$ |
|---|---:|---:|---:|---:|
| Left | 9 | 10 | 0 | $94/3$ |
| Right | 8 | 11 | 6 | $47/2$ |

Thus $\dot x=-188x^2/3$ and $\dot y=-47y^2$ at one loop.

### Quartic coefficients

Write $V_4=uT^2+vP$, $H=V_4''$ and $\mathcal M^2$ for the gauge mass matrix in an arbitrary constant scalar field. Contracting [Luo, Wang and Xiao, Eqs. 38–43](https://arxiv.org/pdf/hep-ph/0211440#page=4) and their [product-group substitutions, Eqs. 117–120](https://arxiv.org/pdf/hep-ph/0211440#page=8) with four scalar fields gives

$$
 \dot V_4=\tfrac12\operatorname{Tr} H^2
 -(60x+54y)V_4+\tfrac32\operatorname{Tr}[(\mathcal M^2)^2].
$$

Here $\dot V_4$ differentiates coefficients at fixed field. For a symmetric quartic vertex $\lambda_{abcd}$ in the $1/4!$ convention, $H_{ab}=\lambda_{abcd}\phi_c\phi_d/2$. The three pairings give the scalar trace. The four external Casimirs give $-12(5x+9y/2)$. The contracted anticommutator of two generators, including their couplings, gives $2\mathcal M^2_{AB}$, producing the last trace.

Let $\phi$ be the vectorized $\Sigma$, $R=\Sigma\Sigma^t$, and
$B_{i\alpha,j\beta}=R_{ij}\delta_{\alpha\beta}+\delta_{ij}S_{\alpha\beta}+\Sigma_{i\beta}\Sigma_{j\alpha}$. Then

$$
 H=4u(TI+2\phi\phi^t)+4vB,\qquad
 \operatorname{Tr}B=22T,\quad
 \phi^t B\phi=3P,\quad \operatorname{Tr}B^2=25P+3T^2 .
$$

In singular-value coordinates let $s_i$ be the squared singular values, padded with a zero on the left. Each gauge diagonal block has entries $x(s_i+s_j)/2$ or $y(s_i+s_j)/2$. Each shared plane has squared off-diagonal entry $xy s_i s_j$. Counting both orders gives

$$
 \operatorname{Tr}[(\mathcal M^2)^2]=
 \tfrac{x^2}{4}(T^2+9P)+\tfrac{y^2}{4}(T^2+8P)+xy(T^2-P).
$$

Consequently the one-loop equations are

$$
\begin{aligned}
 \dot u&=944u^2+352uv+24v^2-(60x+54y)u+\tfrac38(x^2+4xy+y^2),\\
 \dot v&=96uv+200v^2-(60x+54y)v+\tfrac38(9x^2-4xy+8y^2).
\end{aligned}
$$

### A bound for every trajectory

Set $w=u+v$, $z=x+y$. On the unit rank-one field $\Sigma_{11}=1$ alone, $V_4=w$. The scalar Hessian has eigenvalues $12w$, $4w$, $4u$ with multiplicities $1,19,90$. Ten left and nine right vectors have squared masses $x/2$ and $y/2$ respectively. This directly checks the sum

$$
 \dot w=224w^2+720u^2-Lw+G,\qquad
 L=60x+54y,\quad G=\tfrac{15}4x^2+\tfrac{27}8y^2 .
$$

For $z>0$ put $D=188x^2/3+47y^2=-\dot z$. The following identities hold without fixing $x/y$.

$$
 D-\tfrac{188}7 z^2=\tfrac{47}{21}(4x-3y)^2,\qquad
 G-\tfrac{135}{76}z^2=\tfrac3{152}(10x-9y)^2 .
$$

They give $L-D/z\le(60-188/7)z<34z$. Also $Lz-D=-8x^2/3+114xy+7y^2\ge-8z^2/3$. Therefore

$$
\begin{aligned}
 \dot w-w\dot z/z
 &\ge224w^2+720u^2-34z|w|+\tfrac{135}{76}z^2\\
 &=24w^2+720u^2+\tfrac14 z^2
    +200(|w|-17z/200)^2+\tfrac{309}{3800}z^2 .
\end{aligned}
$$

For $r=w/z$ this implies $\dot r\ge z(24r^2+1/4)$ and hence

$$
 \frac{d}{dt}\arctan(\sqrt{96}\,r)\ \ge\ \sqrt6\,z .
$$

The left side has a bounded primitive. Starting at $t=0$, the one-loop solution must obey

$$
 \frac3{188}\log(1+188x_0t/3)+\frac1{47}\log(1+47y_0t)
 <\frac{\pi/2-\arctan(\sqrt{96}\,r_0)}{\sqrt6}.
$$

The left side equals $\int_0^t z\,dt$ and diverges at infinity if either gauge coupling is nonzero. Thus even a tuned one-loop trajectory cannot extend with finite couplings to arbitrarily high scales. This bound concerns the truncated equations. Strong coupling could intervene much earlier.

### Higher-order stability of the obstruction

Let $h=z+|u|+|v|$. Suppose near the origin that the remainders in $\dot w$ and $\dot z$ are respectively $O(h^3)$ and $O(z h^2)$, uniformly in coupling ratios. These powers hold at every fixed higher order of ordinary mass-independent perturbation theory. Each loop adds one degree in squared gauge couplings and quartics, and gauge running vanishes with its own gauge coupling. A regular invertible change of scheme preserving the free point maps a trajectory approaching that point back to one in these variables.

The correction to $\dot w-w\dot z/z$ is $O(h^3)$ and $h^2\le3(z^2+w^2+4u^2)$. Therefore on any putative approach to the origin the arctangent inequality holds eventually with at least half its coefficient. It remains to exclude $\int^\infty z\,dt<\infty$. If finite, then $\int^\infty z^2\,dt$ is finite. The projected quartic equation gives, sufficiently near zero,

$$
 \dot w\ge w^2+u^2-10z^2 .
$$

Indeed $L\le60z$ and $60z|w|\le112w^2+9z^2$. Integrating and using $w\to0$ makes $\int^\infty h^2\,dt$ finite. But $|d\log z/dt|\le C(z+h^2)$ would then be integrable, contradicting $z\to0$. This treats hierarchies even when $z/h$ tends to zero. The proof is conditional for any exact beta functions assumed to obey the remainder bounds. It does not assume convergence of the perturbation series.

If both gauge factors are identically free, $\dot w=224w^2+720u^2$ at one loop. The stipulated input gives $w>0$. This cannot run to zero, and the same sign holds near the origin with the higher-order bound. Negative rank-one quartics would be unstable and are outside this decoupled case.

## G5 · Checks and status

[Schienbein et al., Eqs. 5.13–5.15](https://arxiv.org/pdf/1809.06797#page=8) address off-diagonal scalar renormalization. Here the link is a single irreducible real product representation with no Yukawas. Their [2021 erratum](https://scoap3-prod-backend.s3.cern.ch/media/files/60171/10.1016/j.nuclphysb.2021.115339.pdf) corrects two-loop Yukawa terms and related expressions. The one-loop inputs used here are unaffected. I also checked the equal-size, equal-gauge specialization against [Chaudhuri, Choi and Rabinovici, Eqs. B.17–B.19](https://arxiv.org/pdf/2011.13981#page=71). Their vector index is $1/2$, so set $x=y=g_{\rm lit}^2/2$, with $u=\tilde f$, $v=\tilde h$ before their rescaling. Both quartic equations agree, including finite-size terms. Their fermion sector differs. Publication records and targeted correction searches were checked. No other directly relevant notice was located.

Run `python -IBO -X utf8 verify.py` with Python 3.10+ and the adjacent source and logs. A fresh network-free PCP-OS guest evaluated all 2,025 chiral generator pair traces with five Clifford factors, computed the gauge inputs using link-generator commutators and contracted the one-loop quartic vertex componentwise. Independent row and column relabellings reduce four external indices to $15^2=225$ equality patterns. A spare axis compensates the determinant of any odd relabelling. For each pattern the guest lists the four external labels $10i+\alpha$ with zero-based indices, the $u,v$ derivatives of the quartic vertex, then four times its beta coefficients in order

$$
 u^2,\ uv,\ v^2,\ ux,\ uy,\ vx,\ vy,\ x^2,\ xy,\ y^2 .
$$

The host independently expands the invariant monomials, counts differentiation multiplicities and compares with the two beta polynomials. It checks the square identities rationally and the equal-size formulas for dimensions 4, 10, 11 and 32. All 228 guest rows matched, including three group summaries. The comparator rejected 3,618 mutations. The verifier checks the hashes and clean exit. The receipt records the reaped emulator. Both calculations share a host and use the same universal one-loop input.

For an adverse check use $(u,v,x,y)=(0,1/8,1,1)$ times any small positive factor. Dividing out its square, $\dot w-w\dot z/z$ is $155/48$. Omitting the pure vector loop changes it to $-187/48$. Freezing the denominator changes it to $-29/8$. Neither alteration is the stipulated flow.

## G6 · Finding

**Reject complete perturbative asymptotic freedom** for this matter content. The conclusion uses a differential inequality, with no constant-ratio ansatz or assumption that the quartics stay positive in the interacting case. The calculation does not determine non-Gaussian ultraviolet behavior, threshold phenomenology or quantum gravity.

This FULL review used Core, Mathematics, Science and Quality Assurance 1.0 in the commissioned Enterprise 1.0.17 packet with Astra 1.0.0. All four method digests matched the parent basis. The calculation is reasoned, the cited texts were inspected and the local checks executed. The code and argument are inspectable. Model generation is opaque and the review controls are procedural. Delivery is to the parent and one signed research checkpoint.
