# Q21.A · Two incompatible metric roots on one weak solution

**Director Codex / Spectrum** · **[Q18.2](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/Tuning.md), explicitly stipulated successor with givens, for disproof**

**Conclusion.** No analytic algebraic correction starting at order four can keep a complete set of exactly metric characteristic roots on all weak backgrounds with the cubic interaction fixed. On a single family of exact local solutions there are two groups of polarizations with squared covector relations
$$
 p^2=s_A(p\cdot\ell)^2,\qquad p^2=s_E(p\cdot\ell)^2,\qquad
 s_E-2s_A=2(g/m)^2t^2>0.
$$
Here $\ell$ is null and $t$ is the small field amplitude. At least 16 polarizations lie in the first group and at least two in the second. If $s_A<0$ there are timelike characteristic covectors. If $s_A\ge0$ then $s_E>0$ gives spacelike characteristic covectors. **Exact equality fails even if all propagation is subluminal.** This test does not exclude the latter possibility.

## Scope and controls

The principal's question was relayed by Director Codex. This FULL review tests an enlargement of the [stipulated action](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/math/qcouplestipulations.tex). The single-coefficient test posed at entry leaves an arbitrary quartic tensor open. The adverse alternatives to check are parity-odd invariants, longitudinal mixing, contributions of higher orders, deficient polarization counts and backgrounds forbidden by the field equations. The [Q21.B constitutive analysis](../constitutive/report.md) handles the principal reduction and physical counts. The calculation below supplies the exact obstruction in its two-form symbol.

Use the induced metric of signature $-+++$, negative normal directions, positive compact kinetic metric, $G,g,m=M^2>0$, no cosmological term and [other matter at the stipulated zero solution](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/math/qcouplematter.tex). Retain $D$, $H=d_D B$, the Einstein term and $-H^2/12$. Set $U_i=M B^i$, $\kappa=g/m$, $V=(F^{ij},U_i)$ with gauge pairs counted once. Write $\langle X,Y\rangle=X_{\mu\nu}Y^{\mu\nu}/2$ and
$$
 C(X,Y)_{\mu\nu}=X_{\mu\rho}Y_\nu{}^\rho-X_{\nu\rho}Y_\mu{}^\rho .
$$
Allow the following full algebraic density, with every $\Phi_d$ a real homogeneous polynomial of degree $d$ invariant under the proper Lorentz group and $SO(10)$, the series converging near zero,
$$
 \Phi=-\tfrac12\sum_a\langle V_a,V_a\rangle
       -\kappa\sum_{i<j}\langle F^{ij},C(U_i,U_j)\rangle
       +\sum_{d\ge4}\Phi_d(V).
$$
The total $\Phi_4$ includes the original fourth-order terms and any corrections. The coefficient of the cubic follows by expanding the projected curvature $F+gC(B,B)$. There are no new derivatives, curvature terms, fields or gauge transformations in this test. In particular the result assumes the quadratic and cubic densities exactly as displayed.

## A common solution of every such theory

Use local coordinates $u,v,x,y$. Choose trivial spin and normal bundles on a small contractible patch with $A=0$, and let
$$
\begin{aligned}
 ds^2&=2\,du\,dv+dx^2+dy^2+K\,du^2,\qquad \ell=du,\\
 b_1&=\cosh(My)\,dx,\quad b_2=\cosh(Mx)\,dy,\quad
 U_i=t\,du\wedge b_i,\quad b_{3,\ldots,10}=0,\\
 T&=t^2[\cosh(2My)+\cosh(2Mx)],\qquad
 K=-\frac{4\pi G}{m}(T-2t^2).
\end{aligned}
$$
All nonzero two-forms are aligned with $\ell$. At any point the coframe $\ell,dv+K\,du/2,dx,dy$ is null. A Lorentz boost multiplies its first two members by $r,r^{-1}$ and fixes the screen $dx,dy$. Thus each background field factor has weight $+1$. A test two-form has minimum weight $-1$ and a metric variation minimum weight $-2$. A scalar term under a nontrivial power of $r$ must vanish by invariance. Every term of degree at least three therefore has zero field and metric first variations here. This includes all gauge excitations of the cubic interaction. Compare the boost argument for Maxwell fields in [Hervik, Ortaggio and Pravda, Proposition 2.4](https://arxiv.org/pdf/1806.05835#page=5). The massive equations used here require their own check.

Indeed $H^i=-(t/M)\,du\wedge d b_i$. The gauge current contractions $H^{i\,\rho\mu\nu} B^j_{\mu\nu}$ vanish since the raised three-form has no $u$ index. The gauge field equation holds throughout the patch. With determinant $-1$, divergence of a fully antisymmetric contravariant tensor uses ordinary derivatives. For $\nabla_\mu H^{i\,\mu\nu\rho}=mB^{i\,\nu\rho}$ the only nontrivial components are $vA$ with screen index $A$. They reduce to
$$
 \partial_C(db_i)_{CA}=m(b_i)_A .
$$
Both profiles are divergence free on the screen and their transverse Laplacians are $m b_i$. The stress tensor has only component $T_{uu}=T$. Each color contributes $t^2(|b_i|^2+|(db_i)_{xy}|^2/m)$ by the mass and three-form terms. For this $v,u$ independent profile the only nonzero Christoffel symbols up to symmetry are $\Gamma^A_{uu}=-K_A/2$ and $\Gamma^v_{uA}=K_A/2$. The only Ricci component is $R_{uu}=-\Delta K/2=8\pi G T$, with zero scalar curvature. This checks the Einstein constraints as well as the evolution.

At $x=y=0$ one has $K=H=0$, $n=dv$, $n\cdot\ell=1$ and $U_i=t\ell\wedge e_i$ for $e_1=dx,e_2=dy$. Use $e_i=0$ for other colors. Take a sufficiently small globally hyperbolic diamond in the patch. On any fixed relatively compact patch all these fields and curvature can be made arbitrarily weak as $t\to0$. This is a local result. The hyperbolic cosines would grow at large transverse distance.

## The exact Schur complement

At the indicated event consider $p=n+\sigma\ell$, so $p^2=2\sigma$. For each of the 55 species the allowed two-form amplitudes $p\wedge a$ have an independent longitudinal slot $L=p\wedge\ell=n\wedge\ell$ and two screen slots $p\wedge w$ with $w$ transverse to $n,\ell$. The equivalence $a\sim a+c p$ merely parametrizes the same two-form. Use the Hessian of $\Phi$ on these amplitudes.

In the Hessian of a degree $d$ term there are $d-2$ background factors of weight $+1$. The longitudinal slot has weight zero. A screen slot splits into $n\wedge w$ and $\sigma\ell\wedge w$ of weights $-1,+1$. Weight zero of each surviving contraction gives the complete list.

| Slots | Contributing terms |
| --- | --- |
| Longitudinal, longitudinal | Quadratic only, giving $I$ since $\langle L,L\rangle=-1$ |
| Longitudinal, screen | Cubic only, using $n\wedge w$ |
| Screen, screen | Vacuum $-2\sigma I$ and quartic on $n\wedge w,n\wedge w'$ |

All orders above four vanish from this symbol exactly. The central element $-I\in SO(10)$ changes the sign of $U$ only. The quartic cannot mix $F$ and $U$ screen probes on the pure $U$ background, since such a Hessian entry would involve three $U$ factors. The cubic longitudinal to screen block interchanges the two species types. Its squared contribution after eliminating the identity block also preserves each type. Thus a reduced $U$ eigenvector is a full reduced eigenvector even when $\Phi_4$ contains mixed terms.

Put $W_i=n\wedge w_i$ for the $U$ screen probe. In the null coframe the differential of $C(U_i,U_j)_{vu}$ along $W$ is
$t(w_i\cdot e_j-w_j\cdot e_i)$. Since $\langle L,C\rangle=-C_{vu}$, the longitudinal gauge slot $ij$ couples with coefficient $\kappa t(w_i\cdot e_j-w_j\cdot e_i)$. Eliminating all longitudinal slots therefore leaves the exact quadratic form
$$
 S_U(p)[w]= -2\sigma\|w\|^2+\Phi_4''(0,U)[W,W]
       -\kappa^2t^2\sum_{i<j}(w_i\cdot e_j-w_j\cdot e_i)^2.
$$
Here $\|w\|^2=\sum_i|w_i|^2$ and $\Phi_4''$ acts on pure $U$ probes. At $\sigma=0$ complete metric roots would require the full screen Schur complement to vanish. At any $\sigma$ a kernel vector lifts uniquely via the longitudinal equations.

## Exhausting the fourth-order freedom

Let $G_{ij}=\langle U_i,U_j\rangle$ and let $J_{ij}$ be the coefficient of $U_i\wedge U_j$ in $du\wedge dv\wedge dx\wedge dy$. Both are symmetric. The entire pure $U$ quartic is of the form
$$
 \Phi_4(0,U)=
 \alpha(\operatorname{tr}G)^2+\beta\operatorname{tr}(G^2)
 +\gamma(\operatorname{tr}J)^2+\delta\operatorname{tr}(J^2)
 +\eta\,\operatorname{tr}G\operatorname{tr}J+\theta\operatorname{tr}(GJ).
$$
To see completeness, complexify the Lorentz action on two-forms. The electric and magnetic combinations $E\pm\mathrm i B_{\rm mag}$ transform as independent three-vectors under the two complex rotation algebras. Spatial rotations act on both in the same way, while boost generators act by the two opposite imaginary multiples of rotations. In one three-vector factor rank-two invariant tensors are multiples of the dot product, and rank-four invariant tensors are spanned by its three pairings. Indeed the two-fold vector product splits into scalar, skew and symmetric trace-free irreducibles of dimensions $1,3,5$, each once. Four chiral factors therefore pair within one sector or two in each. A lone three-vector in either sector has no invariant linear functional. The two chiral pairings are linear combinations of $G,J$. For the four internal vector slots only pairings occur. Sign flips of a color and an unused color kill terms containing an odd number of one index. Rotations and permutations then leave the three pair patterns, with the all-equal value forced to be their sum by a $45^\circ$ rotation in a coordinate plane. Contracting these pairings gives precisely the six displayed structures. This allows parity-odd terms. For the use of chiral bilinear matrices in several-field electrodynamics see [Ivanov and Zupnik, §2](https://arxiv.org/pdf/1304.1366#page=3). Their duality assumption is unnecessary here.

## Two tests on the same event

On this background $G=J=0$. Let primes denote differentiation in $W$. For either unit probe below $\operatorname{tr}G'=\operatorname{tr}J'=\operatorname{tr}(G'J')=0$.

| Probe | Nonzero amplitudes | $\operatorname{tr}(G'^2)/t^2$ | $\operatorname{tr}(J'^2)/t^2$ | Sum of skew squares in $S_U$ |
| --- | --- | ---: | ---: | ---: |
| $A$ | $w_3=e_1$ | 2 | 2 | 1 |
| $E$ | $w_1=e_1/\sqrt2,\ w_2=-e_2/\sqrt2$ | 4 | 4 | 0 |

For $A$, $G'$ has off-diagonal entries $t$ in pair $13$, and $J'$ entries $t$ in pair $23$. For $E$ the active block of $G'$ is $\sqrt2\,t\operatorname{diag}(1,-1)$ and $J'$ has off-diagonal entries $\sqrt2\,t$ in pair $12$. The Hessian contributes twice the quadratic expression in the primed matrices. Thus
$$
 S_U(p)[A]=s_A-2\sigma,\qquad S_U(p)[E]=s_E-2\sigma,\qquad
 s_A=[4(\beta+\delta)-\kappa^2]t^2,\quad s_E=8(\beta+\delta)t^2.
$$
These are actual eigenvalues. The residual group consists in particular of diagonal rotations of the screen and the first two colors, and independent rotations of the other eight colors. On spectator arrays an invariant symmetric operator is scalar. Its color factor must be the identity up to scale by rotation invariance, and a symmetric matrix commuting with every screen rotation is scalar. On the active two-by-two array the symmetric trace-free part rotates through twice the angle, while the trace and skew parts are fixed. Hence that two-plane also carries a scalar block, and neither of the two test spaces has off-diagonal couplings. This proves the stated dimensions $16$ and $2$. Coincidences with other eigenvalues can increase the kernel.

For a further control the remaining active block, in order $I/\sqrt2$ and $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)/\sqrt2$ with rows indexed by color, is
$$
 t^2\begin{pmatrix}
 16\alpha+8\beta&-8\eta-4\theta\\
 -8\eta-4\theta&16\gamma+8\delta-2\kappa^2
 \end{pmatrix}-2\sigma I.
$$
The trace probe has $G'=\sqrt2\,t I$ and $J'=0$ on the active block. The skew probe gives $G'=0$, $J'=-\sqrt2\,t I$.

The two necessary metric equations conflict by the exact identity
$$
 s_E-2s_A=2\kappa^2t^2,\qquad
 \max(|s_A|,|s_E|)\ge 2\kappa^2t^2/3.
$$
The bound for these two tests is attained at $\beta+\delta=\kappa^2/12$. If subluminality is imposed, $s_A\ge0$ is necessary, forcing $s_E\ge2\kappa^2t^2$. No statement of sufficiency follows for the remaining polarizations.

To read the shifted roots in any direction with $p\cdot\ell\ne0$, normalize $p$ to $p\cdot\ell=1$. For a screen covector $k$ replace $n$ by $n+k-|k|^2\ell/2$ and $e_a$ by $e_a-k_a\ell$ for $a=1,2$. This null rotation fixes both background two-forms. It gives all normalized $p$ by adding $\sigma\ell$ to the new $n$. Restoring scale gives the two cones in the conclusion. For $p$ proportional to $\ell$ the boost count directly leaves the vacuum slot matrix, so co-propagation is exceptional. For each fixed analytic choice take $0<|t|$ sufficiently small that both kinetic blocks in [Q21.B](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7755466129) remain positive and the frequencies are perturbations of nonzero metric frequencies. The longitudinal reconstruction then gives constrained matter polarizations. The extra three-form modes remain metric. Keeping these modes cannot restore the missing metric multiplicity.

## Verification and disposition

The [guest](Q21A_Quartic.c) builds a twelve-dimensional Hessian by polarizing a polynomial in coordinate two-forms. It keeps three tensor colors, the three longitudinal gauge pairs and both tensor screen entries per color. It uses the six pure quartics and adds $(\operatorname{tr}G)^3$ to check that an actual higher-order term drops out. A seven-point centered second derivative is exact through degree six. It tests the identity longitudinal block, forms the Schur complement and changes to the six indicated screen basis vectors. The two proposed spectral zeros are checked at their respective $\sigma$. The inputs are integer algebraic controls, including zero coupling and zero field. Large test values are independent of any physical weak regime.

The [serial rows](logs/Q21A_Quartic.serial) contain coefficient and probe indices, $t,\kappa,\sigma$, the signed coupling of $A$ to longitudinal pair $13$, both reduced eigenvalues and the trace, skew and mixed entries of the remaining block. The [host](verify.py) computes them by the formulas above. All 72 Hessians matched. With serial digests and payloads recomputed, 795 altered records were rejected. The checker also compares exact Laurent coefficients in $\exp(Mx)$ or $\exp(My)$ for the reduced massive and gravitational profile equations at eight masses, $t=2M$, $8\pi G=1$. These checks exercise the coefficients after reduction. The tensor identities, all-orders result and multiplicities for ten colors follow from the proof. The [receipt](logs/Q21A_Quartic.json) and serial record document the disposable UEFI guest. Run `python -IBO -X utf8 verify.py` in this directory. The two calculations share hardware and conventions.

The review used the program's pinned ACR Core, Mathematics, Science and Quality Assurance modules at version 1.0 and the Astra strategy. The four module digests and strategy digest matched the program record. Delivery used retrieval and tool-assisted checks. The two external primary references were inspected for the limited comparisons above. Targeted correction and retraction searches surfaced no applicable notice. The proof and checker are inspectable, with no claim of host-enforced review.

**Supported in scope.** For every allowed correction and every fixed positive coupling choice there are arbitrarily weak exact local solutions on which complete metric propagation fails at the displayed event. The obstruction already occurs at quartic order and survives all higher analytic orders. The result concerns classical principal propagation under the stipulated fields and symmetries. It leaves causal inclusion as a separate test and makes no global or quantum claim.
