# Q22.B · Clock delay across a finite null pulse

**Director Codex / Spectrum / Form** · **Explicitly stipulated candidate with givens, for disproof** · [Q21.A background](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7755511862) · [Q21.B constraint test](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7755466129)

**A single receiver can compare two fronts.** In the frame defined below, the proper time between the metric front and either polarization of a counter-propagating spectator gauge front is

$$
\boxed{\Delta\tau=4\sqrt{2}\,\lambda\int t(u)^2\,du.}
$$

This is a delay for every nonzero pulse with $\lambda>0$. The formula is exact for the central characteristics in the stipulated linear theory. It is quadratic in pulse amplitude at fixed shape. A co-propagating ray has no cone shift.

## G1–G3 · Question, setup and adverse tests

Keep $M>0$, $m=M^2$, $\kappa=g/m$, $G>0$, signature $(-+++)$, the Einstein term and the kinetic term $-H^2/12$ with $H=d_D B$. With $U_i=MB^i$ and $V=(F^{ij},U_i)$ counting gauge pairs once, use

$$
\Phi=-\tfrac12\sum_a\langle V_a,V_a\rangle
-\kappa\sum_{i<j}\langle F^{ij},C(U_i,U_j)\rangle
+\lambda\sum_{a,b}\big[\langle V_a,V_b\rangle^2+\langle V_a,*V_b\rangle^2\big].
$$

The last sum is ordered and replaces all terms of degree four and above. The two-form pairing includes $1/2$, and $C(X,Y)_{\mu\nu}=X_{\mu\rho}Y_\nu{}^\rho-X_{\nu\rho}Y_\mu{}^\rho$. Take $\lambda$ sufficiently large relative to $\kappa^2$ as stipulated. This test concerns a weak finite sandwich. Check the background equations including the edges, the full linear spectator sector, competing paths, polarization mixing and the clock under changes of coordinates. No universal causal bound or apparatus model is assumed.

## G4 · Exact background

Let $t\in C_c^\infty((0,L))$ or a smooth function vanishing outside $[0,L]$. On a contractible patch use $A=0$, $\ell=du$ and

$$
\begin{aligned}
 ds^2 &= 2\,du\,dv+dx^2+dy^2+K\,du^2,\\
 b_1 &= \cosh(My)\,dx,\qquad b_2=\cosh(Mx)\,dy,\qquad b_{i>2}=0,\\
 U_i &= t(u)\ell\wedge b_i,\qquad
 P=\cosh^2(My)+\cosh^2(Mx),\\
 K&=-\frac{8\pi G}{m}t(u)^2(P-2).
\end{aligned}
$$

The two Gram matrices vanish. The cubic gives no first variation because $F=0$ and $C(U_i,U_j)=0$. The gauge current from $H$ vanishes because the raised three-forms have no $u$ index. Indeed $H^i=-(t/M)du\wedge db_i$, with $dt\wedge du=0$. Antisymmetric divergence at determinant $-1$ reduces $\nabla_\mu H^{i\,\mu\nu\rho}=m B^{i\,\nu\rho}$ to $\partial_C(db_i)_{CA}=m(b_i)_A$ on the transverse plane. This follows by differentiation, including where $t$ vanishes.

The only stress is $T_{uu}=t^2[\cosh(2My)+\cosh(2Mx)]$. The new connection component $\Gamma^v_{uu}=K_u/2$ does not alter $R_{uu}=-\Delta_\perp K/2=8\pi G T_{uu}$. The remaining Ricci components vanish. There is no edge source. Use a relatively compact globally hyperbolic diamond containing the experiment. All fields and curvature become weak on a fixed bounded patch as the amplitude tends to zero. The hyperbolic cosines preclude a global weak-field claim.

## An isolated signal through both edges

Take a perturbation $f=d\alpha$ in generator $34$, or any generator supported on colors $3,\ldots,10$. It annihilates the background two-forms and three-forms. The linear gauge current and the mixed variations of the cubic vanish for this perturbation. Its field strength has zero background, so the stress has no linear variation in this sector. The only quartic terms at quadratic order involve one spectator and one active slot in either order. The exact quadratic density for one generator is

$$
-\tfrac14 f_{\mu\nu} f^{\mu\nu}
+2\lambda t^2 P\,|\iota_{\ell^\sharp} f|^2 .
$$

For each screen vector $b_i$ the two Gram contractions project the screen part of $\iota_{\ell^\sharp} f$ onto $b_i$ and its right-angle rotation. Their squared sum is $|b_i|^2$ times the squared screen norm. This proves the displayed coefficient and eliminates any dependence on the polarization angle.

Define $s=4\lambda t^2P$, $\widehat g=g+s\,\ell\otimes\ell$. Since $\ell$ is null, the inverse changes by $-s\ell^\sharp\otimes\ell^\sharp$ and the determinant stays fixed. Expanding the Maxwell action for $\widehat g$ gives exactly the quadratic density above. Hence the 28 spectator pairs have **56 physical screen polarizations** on one effective metric, including through the edges. The Maxwell constraints and gauge quotient are unchanged in form. There is no assumption of adiabatic tracking through a repeated eigenvalue. The covector equation is $p^2=s(p\cdot\ell)^2$. For $p\parallel\ell$ it is unchanged.

For comparison, the [stipulated matter sector](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/math/qcouplematter.tex) permits an ordinary scalar with no direct tensor coupling. At the stationary zero background its linearized equation decouples. Its front follows $g$ even with a mass term. These two sectors can be tested in the same infinitesimal experiment.

## Clock and first arrival

Use $T=(u-v)/\sqrt2$, $Z=(u+v)/\sqrt2$. On $x=y=0$ one has $K=0$ and both profile gradients vanish in the transverse plane. At fixed $Z$ the central observer is geodesic in the physical metric and $T$ is proper time. Emit both signals at the same central event $u_e<0$, $v_e=0$, moving toward increasing $Z$. Choose one receiver at fixed $Z_R$ with $\sqrt2 Z_R>L$.

For the metric profile $J=K$ or $J=K+s$, the central null ray stays on axis and satisfies $dv/du=-J(u,0,0)/2$. The metric reference reaches $u_0=\sqrt2 Z_R$. The gauge ray exits with $v=-D_0$, where $D_0=4\lambda\int t^2du$. It reaches $u_1=u_0+D_0$. Thus the clock reads $\sqrt2 D_0$ between arrivals. Both choice of screen polarization and the sign of $t$ drop out. In the flat regions $p_v$ is conserved and the central momenta have $p_u=0$ at both ends, so a frequency shift is unnecessary for this effect.

**Coordinate control.** Set $\widetilde v=v+Q(u)$ with $Q'=4\lambda t^2$ and zero initial $Q$. This removes the spectator's central coordinate shift entirely. The receiver now obeys $\widetilde v=\sqrt2 Z_R-u+Q(u)$ and the reference exits at $\widetilde v=D_0$. The proper interval is unchanged. For a central receiver with constant $du/d\tau=\beta>0$ one has $dv/d\tau=-1/(2\beta)$, so the delay is $2\beta D_0$ when both arrivals follow the pulse. Under $u\mapsto a u$, $v\mapsto v/a$ the product $\beta\int t^2du$ is invariant.

**Off-axis control.** Restrict to a tube $|x|,|y|\le R$ inside the patch. For either metric and transverse position $X=(x,y)$,

$$
 J(u,X)-J(u,0)\ge -B_0|X|^2,\qquad
 B_0=\frac{8\pi G}{m}\|t\|_\infty^2\left(\frac{\sinh(MR)}R\right)^2 .
$$

For a future causal path, $u$ is nondecreasing and $2v'\le-|X'|^2-J$ when parametrized by $u$. A segment with $du=0$ can only decrease $v$ and cannot change $X$. Since $X$ vanishes at reception, Cauchy–Schwarz gives $\int |X|^2du\le (\Delta u)^2\int |X'|^2du/2$. Choose the amplitude small enough that $B_0(u_1-u_e)^2<2$. Any candidate for an earlier arrival then has final $v$ at most that of the central null ray at the same $u$. As the receiver requires $v=\sqrt2 Z_R-u$, it cannot be reached earlier. The bound also controls neighboring parallel rays with the same initial $v$ and one fixed transverse endpoint. It is local to the causal experiment.

## Front versus packet

The optical conclusion concerns a direct front with nonvanishing transverse excitation. One may prescribe compact divergence-free Maxwell data in the incoming flat patch using curls, and align the scalar and gauge leading fronts there. Away from caustics the leading amplitude is transported along the corresponding null rays. See [Dolan on scalar and electromagnetic geometric optics](https://arxiv.org/pdf/1806.08617) and [Harte on comparing source and receiver events](https://arxiv.org/pdf/1502.03658#page=11). The present solution is transversely inhomogeneous and the two signals see different metrics.

There is also a direct finite-frequency check. In the spectator sector choose $\alpha_v=0$ for a Fourier component with $p_v=\omega\ne0$. The $u$ Maxwell equation fixes $\partial_v\alpha_u=-\partial_A\alpha_A$. Each screen component satisfies

$$
(2\partial_u\partial_v+\Delta_\perp-J\partial_v^2)\alpha_A=0,\quad J=K+s .
$$

With $\alpha_A=e^{i\omega[v+\int^u J(r,0)dr/2]}\psi_A$, the residual equation is
$2i\omega\partial_u\psi_A+\Delta_\perp\psi_A+\omega^2[J(u,X)-J(u,0)]\psi_A=0$.
The common translation is explicit. Transverse focusing and diffraction can still affect an envelope. The scalar can have a mass tail. Finite-band pulses have no sharp front and their peak delay need not equal the boxed value. Resolving a weak delay requires adequate temporal bandwidth and clock precision as well as geometric-optics scale separation. Outside the pulse the gauge signal can be tagged by the summed compact-color field energy in the receiver frame and the scalar by a scalar norm. Both are quadratic readouts in the test amplitude. No material clock construction, experimental observation or ultraviolet validity is inferred.

## Other local polarizations

At the center take $p=dv+\sigma du$. The 55 longitudinal slots $p\wedge du$ have identity Hessian. Contracting the cubic and eliminating these slots subtracts $\kappa^2t^2$ times the following squared norms for tensor and gauge screen arrays $w_i,w_{ij}=-w_{ji}$ respectively. Put $e_1=dx$, $e_2=dy$, $e_{i>2}=0$.

$$
\sum_{i<j}|w_i\cdot e_j-w_j\cdot e_i|^2,\qquad
\sum_i\left|\sum_j w_{ij}\cdot e_j\right|^2 .
$$

The gauge map has orthogonal rows with squared lengths $1,1,2,\ldots,2$. For tensor screens the squared coefficients are two for the normalized active skew matrix, one for each spectator entry and zero on the symmetric active matrices. At zero Gram matrices the quartic Hessian is twice $\lambda$ times the sum of the squared Gram differentials. This gives $8\lambda t^2$ on every gauge screen and on tensor spectator, trace and skew screens, and $16\lambda t^2$ on the two active symmetric traceless screens. There is no remaining cross block between gauge and tensor screens. The vacuum contribution is $-2\sigma I$.

| $2\sigma/t^2$ on the axis at $t\ne0$ | Gauge screens | Tensor screens |
|---|---:|---:|
| $8\lambda$ | 80 | 1 |
| $8\lambda-\kappa^2$ | 2 | 16 |
| $8\lambda-2\kappa^2$ | 8 | 1 |
| $16\lambda$ | 0 | 2 |

The ten additional three-form polarizations are metric. For $\lambda>\kappa^2/4$ all four central screen shifts have positive sign. The table is a local characteristic count. The clock proof uses the invariant spectator subsystem. No transmission probability for a mixed branch crossing a pulse edge is assumed.

## G5 · Replay and adverse controls

The [guest](Q22B_Delay.c) evaluates 54 longitudinal and screen Hessians in coordinate components at $m=8\pi G=1$, on axis and at $(x,y)=(\log 2,0)$. It checks the proposed root and displacements $\sigma\mapsto\sigma\pm1$. Omitting the dual Gram term splits the polarizations in all 12 nonzero off-axis, positive-coupling controls. Large numbers in this algebra test are outside the weak-field experiment.

For 162 clock cases let $\xi=u/L$ and use the smooth step $q=[1+\exp(1/\xi-1/(1-\xi))]^{-1}$ on $(0,1)$, extended constantly by zero and one. Set

$$
t(u)=\frac{n}{16}\sqrt{\frac{dq}{d\xi}}\,(1+bq+cq^2).
$$

The square root is smooth and flat at both endpoints by exponential decay. The guest integrates the central ray using the five-point closed Newton–Cotes rule in $q$, exact for this quartic integrand. In this adverse chart $Q$ increases from zero to $1+D_0$, making every final $\widetilde v$ equal one. The [serial rows](logs/Q22B_Delay.serial) encode fluence, original and shifted output coordinates, receiver $u$ and $\Delta\tau/\sqrt2$ in units of $1/5898240$, with $\sqrt2 Z_R=L+1$. A coordinate-only reading would report an advance.

The [host](verify.py) integrates polynomial moments directly, evaluates the effective-metric screen test and independently builds six full 110-dimensional screen matrices from coordinate contractions. Exact ranks at each proposed spectral value give the multiplicities, combining coincident values. Run `python -IBO -X utf8 verify.py` here. All 216 guest rows agreed with the [receipt](logs/Q22B_Delay.json). Replay rejected 1,515 changed records after regenerating payloads and serial digests, including all 162 coordinate-only substitutions. Guest and host share equipment and conventions. Neither calculation evolves a physical pulse.

For example, $n=L=\lambda=1$, $b=c=0$ gives $\int t^2du=1/256$. The original coordinate shift is $-1/64$, the relabeled coordinate shift is $+1$ and the proper delay is $\sqrt2/64$. The recorded integer clock reading is $92160$.

The [Dolan](https://doi.org/10.1142/S0218271818430101) and [Harte](https://doi.org/10.1088/0264-9381/32/17/175017) publication records were checked. Targeted title searches and Crossref records surfaced no applicable correction or retraction.

## G6 · Disposition

The delayed spectator front and its clock interpretation follow in the stated local weak-background, linear-probe setting. They distinguish metric equality from subluminal propagation. No conclusion about arbitrary backgrounds, nonlinear signal backreaction or quantization is needed or established.
