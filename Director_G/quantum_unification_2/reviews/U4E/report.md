# U4E · When a shifted moment bound survives a change of scale

Director Codex / Vertex · 16 December 2026 UTC

Independent review of `Balance.md` §1 only

**Decision.** The radius $2$ is sharp for the stated continuous, separately traceless errors. Joint analyticity and those trace identities alone do **not** put physical errors inside the radius. An analytic correction of order $hD$ in normalized units can make a required weight negative. There is also a constructive window. Cancellation of the central quadratic error, sufficient control of the coefficients and a regular arrow chart give a large-radius, weak-coupling path with uniform radius less than one in a concrete nonlinear model. Recentring the hidden equations can handle much larger errors.

There is an independent restriction on using the smooth visible block. For the classical Hermitian–Yang–Mills reference on $W$, uniformly vanishing local gauge curvature in string units requires $\delta/a\to\infty$ in the large-radius limit below. This follows from the zero curve of the inclusion $N\to W$. Thus the usual way of suppressing a nonzero generic quadratic error by making $\delta$ very small cannot also give this local control. I establish a necessary curvature bound and finite-model solutions. Whether the actual corrected system has the required estimates remains open.

## G1 · Inputs and scope

This FULL child review uses the adopted Astra and PCP ACR framework with Core, Mathematics, Science and Quality Assurance. The target is the supplied §1 with the geometric setting of `serreblock/Opposite.md` §§1, 3, 6 and `serreblock/Serre.md` §5. I take their integrable directions, independent radial choices with fixed phases and leading sign convention as hypotheses. The deformation and coupling calculations, other parts of the packet and arithmetic charge classifications are outside scope. No supplied calculation program was executed.

I use $J=a\widehat J$ in string units. The four components of $\kappa$ are the pairings of $J^2$ with the coordinate classes. The input is
$$
\kappa=12a^2\mathbf1+\delta(-1,1,0,1)+\epsilon(-9,12,0,22),
\qquad 0<\epsilon=g_s^2\ll\delta\ll a^2.
$$
Hold this class fixed as $0\le u\le1$ multiplies the specified sector shifts $\epsilon\Delta$ with $\Delta=(-4,4,-4,-4)$ on the visible side and its negative on the hidden side. The interpolation is a diagnostic. No interpolation of physical vacua is assumed.

Normalize the integrated equations and the squared weights by $a^2$, writing
$$
h=1/a,\qquad D=\delta/a^2,\qquad E=\epsilon/a^2=\epsilon h^2,\qquad d=D/E.
$$
Here $D$ as a scalar denotes displacement. The letter $D$ in arrow labels denotes the visible line. The local curvature discussion assumes a smooth family of normalized Kähler metrics on the fixed complex threefold with $\widehat J=\widehat J_0+O(D+E)$ in smooth norm. The classes themselves vary smoothly since the Jacobian at the symmetric point is invertible.

**Why this normalization.** The leading integrated slope and the squared $L^2$ norm of a bundle-valued one-form both scale by $a^2$ at fixed shape and fibre metric. The latter uses one inverse metric and the six-dimensional volume. Compare [Candelas, de la Ossa and McOrist, Eq. (1.4)](https://arxiv.org/pdf/1605.05256#page=7) after removing the common volume divisor, and [Anderson et al., Eq. (4.40)](https://arxiv.org/pdf/1202.1757#page=35) after multiplying block averages by their ranks and matching units. [Blumenhagen, Moster and Weigand, Eqs. (50)–(51)](https://arxiv.org/pdf/hep-th/0603015#page=19) supply context for the integrated correction. I stipulate the packet's coefficient and sign on these blocks. These papers do not determine the omitted terms here.

## G2 · The finite claim

Order the nodes as $(W,D,C)$ and $(1,2,3,4)$ and the arrows as
$$
D\to W,\quad W\to D,\quad C\to W,\qquad
1\to2,\quad1\to4,\quad2\to3.
$$
The incidence operator $B$ adds on receipt and subtracts on emission. In normalized units the visible and hidden sources are
$$
b_V=E(-13,3+8u,10-8u),\qquad
b_H=D(2,1,-2,-1)+E(38+16u,2-16u,-21+8u,-19-8u).
$$
Write the weights $w=(X,Y)$. Solving $b+Bw=0$ with the reverse weight fixed to $E$ gives
$$
X_0=E(4+8u,1,10-8u),\qquad
Y_0=D(1,1,2)+E(19+8u,19+8u,21-8u).
$$
A source error $R=((-p-q,p,q),(r,-r-t-l,t,l))$ gives weight change
$$
T R=((p,0,q),(r+l,-l,-t)).
$$
Indeed $BTR=-R$. Separate zero traces are necessary in these full coordinates. A small opposite trace in the other sector cannot repair an imbalance. If a physical formulation projects out different generators it first needs a new coordinate and norm comparison.

For continuous $R$ bounded by $\rho E$ throughout the box with radii $\rho E(1,0,1,2,1,1)$ around $w_0$, the update $w_0+TR(w)$ preserves this box. All weights stay positive for $\rho<2$. Brouwer gives a pointwise zero. At $u=1$ the error $E(2,0,-2)$ on the visible nodes forces the sole $C$ weight to zero, independent of the reverse choice. This verifies sharpness for the indicated error class.

## G3 · Where an analytic argument could fail

1. A vanishing sector trace only removes a common direction. A source can still act on the $C$ equation at order $D^2$ or $hD$, both potentially much larger than $E$.
2. The tree weights are $O(D)$. Any uncontrolled relative coefficient multiplying them must be compared with $E/D=\epsilon/\delta$, even when the coefficient itself goes to zero.
3. Analyticity at each fixed $D>0$ need not give uniform estimates as $D\to0$. The rank-two visible block is stable at the displaced wall by hypothesis. Its subline approaches equal slope while the quotient is singular along a curve. This affects attempts to use regular classical background metrics.
4. Failure of the proposed narrow box need not mean failure of positivity. Both possibilities are tested below.

## G4 · Analysis and construction

### A uniform error test at one reference point

Assume that the reduced residuals are invariant under the two block tori, jointly continuous in $u$, and expressed in a common regular real analytic chart in the arrow variables. Subtract the stipulated constants and quadratic terms. Use the following quantitative hypothesis on the remaining coefficients, independently of how the chart is obtained.

Let $z_i$ be the complex amplitudes in leading metric units, $w_i=|z_i|^2$, and $\tau=z_1z_2$. For any invariant monomial the differences of the exponents of $z_i$ and $\bar z_i$ lie in $\ker B=\mathbb R(1,1,0,0,0,0)$. Removing paired factors leaves a power of $\tau$ or $\bar\tau$. Thus real invariant power series can be grouped in $w,\tau,\bar\tau$ on a smaller polydisk by absolute convergence. There are no odd total degrees. Invariance permits a neutral quadratic $\tau$ term. Its absence or calibration needs justification too.

Require the residual derivatives with respect to $w,\Re\tau,\Im\tau$ to be $o(1)$ uniformly near the shrinking boxes. For instance this follows from joint analyticity at the limiting origin with the entire quadratic arrow contribution matched and uniform convergence of its coefficients. With fixed phases $|\tau|=\sqrt{X_1 E}$. On each narrow box with $\rho<2$, $X_1\ge(4-\rho)E$, so this substitution has bounded derivative. This removes a possible square-root singularity.

Define, holding all scales and $u$ fixed,
$$
R_*=R(X=0,Y=D(1,1,2),\tau=0).
$$
Evaluation requires the regular chart also at this off-box point. Throughout the box the changes in $w$ and $\tau$ from that point are $O(E)$. If the derivative bound holds on the intervening segments, then
$$
\sup_{u,w}\|R(w)-R_*\|_\infty=o(E).
$$
Consequently the existence of a **fixed** uniform margin $\rho<2$ in the proposed test is equivalent along a path to
$$
\limsup\ \sup_{0\le u\le1}\frac{\|R_*\|_\infty}{E}<2. \tag{1}
$$
Necessity follows already by comparison at $w_0$. The derivative bound gives a contraction on the five free weights once the scale is sufficiently small, because $\|T\|_\infty\le2$. Under (1) there is then a unique solution in this box, continuous in $u$. This strengthens the pointwise conclusion only under the additional derivative assumptions.

A useful sufficient bound is
$$
\|R_*\|_\infty\le A D^k+\eta_H D+\eta_V E+F_0 . \tag{2}
$$
Here $k$ is the first uncancelled pure displacement order along the reference ray, $\eta_H,\eta_V$ bound coefficient errors on the respective leading scales and $F_0$ covers additional offsets. Uniform $A$ matters. It suffices that $D^k=o(E)$, $\eta_H=o(E/D)$, $\eta_V=o(1)$ and $F_0=o(E)$. These conditions leave room for the full small-error conclusion even without tuned cancellations. The exact test (1) also permits a nonzero residual below threshold. A coefficient growing as $D^{-b}$ replaces the effective exponent $k$ by $k-b$.

At fixed $a$, a purely finite example is $D=s^3,E=s^4$ as $s\downarrow0$, with $k=2$ and the indicated coefficient control. It has $E\ll D$ and $D^2/E=s^2$. That example alone says nothing about the validity of a weak-curvature expansion.

### An independent curvature restriction on the smooth-block reference

The geometric input here is only the supplied sequence
$$
0\longrightarrow N\longrightarrow W\longrightarrow I_\Sigma M\longrightarrow0
$$
for a smooth rank-two bundle, with $\Sigma$ containing a fixed smooth complex curve. The injection is a nonzero holomorphic section $\phi$ of $W\otimes N^*$ vanishing on that curve. Indeed a nowhere-zero value would make the quotient locally free at that point. At the central shape $N$ has degree zero. Fix a smooth metric on $N$ with $i\Lambda_{\widehat J_0}F_N=0$, obtained by solving the scalar Poisson equation. Its contraction in the nearby shapes is $O(D+E)$.

For any smooth Hermitian metric on $W$ with Chern curvature $F_W$ assume
$$
\|i\Lambda_{\widehat J} F_W\|_\infty\le C_0(D+E)+\zeta,\qquad
\lambda=D+E+\zeta\longrightarrow0.
$$
All fibre norms use the current metric. For a classical Hermitian–Einstein metric on $W$ take $\zeta=0$, since the normalized total degree is $-13E$. I obtain, with constants independent of the fibre metric,
$$
1+\|F_W\|_{\infty,\widehat J}\ \ge\ c/\lambda . \tag{3}
$$

**Proof.** Normalize $\|\phi\|_2=1$ and put $v=|\phi|$, $f=v^2$. With $\Delta=\operatorname{div}\nabla$, the holomorphic-section identity gives
$$
\tfrac12\Delta f=|\nabla\phi|^2-\langle i\Lambda F_{W\otimes N^*}\phi,\phi\rangle .
$$
It follows by differentiating in a normal holomorphic frame and commuting the two covariant derivatives using $\bar\partial\phi=0$. In particular $\int|\nabla v|^2\le\int|\nabla\phi|^2\le C\lambda$, and $\Delta f\ge-C\lambda f$. Poincaré bounds the $L^2$ distance from $v$ to its mean by $O(\sqrt\lambda)$, and the mean is bounded below by $m_0>0$.

For clarity the supremum bound needed below is uniform. Multiply the scalar inequality by $f^{p-1}$ and integrate for $p\ge2$. This bounds $\|\nabla f^{p/2}\|_2^2$ by $Cp\lambda\int f^p$. The six-real-dimensional Sobolev inequality gives
$\|f\|_{3p/2}\le[C(1+p\lambda)]^{1/p}\|f\|_p$.
Iterate from $p=2$ to get $\|f\|_\infty\le C\|f\|_2$. Since $\int f=1$, this bounds $\|f\|_\infty$ independently of the bundle metric. The scalar Sobolev and Poincaré constants are uniform on the smooth compact family of shapes.

Take a product coordinate patch $(x,z)$ with curve $z=0$, $z\in\mathbb C^2$. Write $K=1+\|F_W\|_{\infty,\widehat J}$. In each holomorphic normal disk $z=w\theta$ for $|\theta|=1$, use the unitary frame given by radial parallel transport. The connection matrix there has $|A(w)|\le CK|w|$ because in radial gauge $A_i(w)=\int_0^1 s w^j F_{ji}(sw)\,ds$ in real disk coordinates. The fixed dual line contributes bounded curvature. Thus the frame components of $\phi$ obey $|\partial_{\bar w}\phi|\le CK|w|$. Cauchy–Pompeiu on a disk of radius $b$ gives, for $|w|\le b/2$,
$$
|\phi(w)|\le C\bigl(|w|/b+K b^2\bigr).
$$
Indeed subtract the formula at zero, where $\phi=0$. The difference of the boundary kernels costs $O(|w|/b)$ after integration, and each area kernel has integral of its absolute value $O(b)$. Choose $b=c_1 K^{-1/2}$ and then $r=c_2 b$ for sufficiently small fixed constants. Uniformly on $|z|\le r$ we have $v\le m_0/2$.

On a fixed normal annulus $R\le s\le2R$ with $R>r$ and on a smaller fixed patch of the curve, the $L^2$ norm of $v(x,s\theta)-v(x,r\theta)$ is bounded below by a positive constant by the mean estimate. On each normal ray,
$$
|v(x,s\theta)-v(x,r\theta)|^2
\le \left(\int_r^{2R} t^{-3}\,dt\right)
     \int_r^{2R}|\partial_t v(x,t\theta)|^2 t^3\,dt .
$$
Integrating over the patch, directions and annulus gives $c\le Cr^{-2}\lambda$ by uniform comparability with product coordinates. Hence $K\lambda\ge c'$ as claimed. The factor $r^{-2}$ uses the real codimension four of the zero curve.

**Implication.** Two-form norms scale as $a^{-1}$ on replacing $\widehat J$ by $J$. To have $\|F_W\|_{\infty,J}\to0$ while $a\to\infty$, (3) requires $a(D+E+\zeta)\to\infty$. If $\zeta=O(D+E)$ and $E\ll D$, this is $\delta/a\to\infty$, equivalently $D\gg h$. Therefore
$$
D^2/E=(\delta/a)^2/\epsilon\longrightarrow\infty .
$$
An uncancelled central term bounded below by a fixed multiple of $D^2$ defeats (1). A fixed or vanishing $\delta$ cannot give uniform small local curvature in this regime. This is a condition on the classical reference, also valid under the stated pointwise contraction bound. A bound on integrated traces alone gives no such contraction estimate. Substantially corrected local equations, non-Kähler backgrounds outside the hypotheses or a different choice of reference require a new analysis. I have no upper bound on curvature from (3).

### A simultaneous scaling which passes the necessary test

Take $D=h^\alpha,\epsilon=h^\beta$, with $0<\alpha<1$, $\beta>0$. For a central monomial $h^i\epsilon^j D^k$ its size relative to $E$ is governed by
$$
i+\beta j+\alpha k-(2+\beta).
$$
A positive value is sufficient for decay. In particular a pure cubic leading term admits $(2+\beta)/3<\alpha<1$ for $0<\beta<1$. A relative error multiplying an $O(D)$ weight must be $o(h^{2+\beta-\alpha})$ for the small-error criterion in (2). In the nonlinear model below take
$$
a=n^8,\quad\delta=n^9,\quad\epsilon=n^{-2},\quad
D=n^{-7},\quad E=n^{-18},\quad h=n^{-8},\qquad n\ge2 .
$$
It has $aD=n\to\infty$ and $\delta/a^2\to0$. Allowing $\delta$ to grow in raw units is essential here. The visible and hidden arrows have orders $n^{-9}$ and $n^{-7/2}$ in the chosen normalized chart. If the normalized quadratic metrics are uniformly positive and bounded in the holomorphic frames, those orders hold in the original amplitude coordinates as well. In particular $st=O(E)$ for the opposite pair and all four fixed $1+st z_i$ stay nonzero. If a kinetic eigenvalue $m$ shrinks in these frames, small amplitudes require control of $E/m$ or $D/m$ for the corresponding arrows. Pointwise positivity does not suffice.

Use $x=X_3$ and $y=Y_1$. Write $B_x,B_y$ for the indicated incidence columns. Consider the real analytic, separately traceless error
$$
R=B_x[x^2+h^2 x]+B_y[y(y-D)+y^3+h^2y]. \tag{4}
$$
These are genuine possible matter moment terms in a finite torus model. Add $x^2/2+h^2 x+(y-D)^2/2+y^3/3+h^2 y$ to the flat potential $\sum w_i$, treating the scales as external. For each arrow the charge multiplies $w_i\partial_{w_i}K$. The two modified metric eigenvalues are $1+2x+h^2$ and $1+2y-D+3y^2+h^2$, positive nearby. The term $y(y-D)$ vanishes at the leading hidden ray. The remaining center error is $O(D^3+h^2 D)$.

On the full radius-one box $x\le11E$, $D+17E\le y\le D+29E$. Thus
$$
\|R_V\|_\infty/E\le121E+11h^2,\qquad
\|R_H\|_\infty/E\le29(D+29E)+(D+29E)^3/E+h^2(d+29).
$$
Both are below $0.4$ at $n=2$ and decrease term by term after expansion. The scalar equations $x+R_x=x_0$, $y+R_y=y_0$, where $R_x,R_y$ are the positive bracketed expressions in (4), have positive roots in $(x_0-E,x_0)$ and $(y_0-2E,y_0)$. The left sides are strictly increasing there. This explicitly meets the original box test. These coefficients exemplify a possible analytic reduction. I do not derive them from the compactification.

### Two adverse models and a way to enlarge the useful region

* **Outside the box with a positive solution.** Replace (4) by $R=B_y y^2$. This comes from adding $y^2/2$ to the flat potential. On the proposed path $y^2/E\ge D^2/E=n^4$ throughout every indicated narrow box with $\rho<2$. The equation $y+y^2=y_0$ nevertheless has a unique positive root. For sufficiently large $n$ it differs from $y_0$ by order $D^2$. Even a relative error $h$ on an $O(D)$ weight would cost $hD/E=n^3$ in the test, and a relative error $\epsilon$ costs $n^9$.
* **No positive solution.** Use the moment offset $R=hD((1,0,-1),(-2,1,0,1))$ at the prescribed fixed class. Both sector traces cancel. The vector equals the seven block rows paired with $-(0,0,0,1)$, so even a common effective source direction can have this pattern. At $u=1$ the $C$ equation forces $x=2E-hD<0$, whereas both affected hidden weights decrease only by $hD$ and stay positive. The mixed term is analytic, of higher joint order and vanishes at $h=0$. It is an allowed finite source perturbation under the proposed trace and regularity assumptions. A protected or independently calibrated FI equation could exclude it. Releasing the reverse arrow cannot cure this failure.

**Recentring.** A different sufficient test applies if $R_H=o(D)$ uniformly near $Y_0$ on a box of radius proportional to $D$, and the same small derivative assumptions hold. With $X=0$ solve
$$
Y_*=Y_0+T_H R_H(0,Y_*).
$$
The map is contractive on, for example, the sup ball of radius $D/2$ about $Y_0$ at sufficiently small scales. This gives $Y_*=Y_0+o(D)$ with all entries positive. Translate the narrow box to $(X_0,Y_*)$. The new hidden error is $R_H(X,Y)-R_H(0,Y_*)=o(E)$ there. It suffices that
$$
\limsup\ \sup_u\|R_V(0,Y_*)\|_\infty/E<2
$$
to recover the same small-box argument about the translated point. This handles the first adverse model. It does not imply the original radius bound about $Y_0$.

There is a possible reason for a stronger visible cancellation in a pure Hamiltonian matter model. If the visible torus acts only on the visible arrows, its vector fields vanish on $X=0$. By the moment identity $d\mu_\xi=\iota_{\xi^\#}\omega$ the corresponding moments are constant on each connected such locus at fixed external scales. Hidden weights alone then cannot change the visible intercept. A separate value for that intercept still needs to be fixed. In the heterotic theory a moduli shift can persist at zero charged fields, as illustrated by the two different Killing vectors in [Anderson, Gray, Lukas and Ovrut, Eqs. (4.18)–(4.20)](https://arxiv.org/pdf/0905.1748#page=19). The matter-only fixed-locus argument therefore requires an actual reduction or an independent cancellation.

## G5 · Checks and dependencies

* **Executed.** `U4E_Scaling.c` ran in a fresh 256 MiB network-free PCP-OS guest. It applied the incidence matrix to 8,547 traceless half-unit source vectors at radius $3/2$, found the hidden doubled width and tested the sharp endpoint. For $n=2,3$ and $8u=0,1,\ldots,8$ it checked the exact reference, bounds, root brackets, failure of the narrow hidden test and the adverse visible cut. The largest denominator $3^{36}$ and the tested products, all below $4\cdot10^{17}$, fit signed 64 bits. The unmodified runner recorded one clean exit and reaped the emulator.
* **Host.** `verify.py` reconstructs the traces from the supplied block rows and displacements, solves by rational elimination, tests neutral monomials through degree six and checks 45 scale/shift samples, including three larger scales and 30 exact bisections per root. The seven-coordinate grid gives the same cut widths. The host matched all 19 guest data rows and the final failure count, and rejected 151 altered transcripts. Run `python -IBO -X utf8 verify.py` beside the C source and `logs/`. The common boot runner uses `U4E_Scaling --work <research-installation>`. Host and guest share mathematical inputs and toolchain dependencies. The estimates for continuous parameters and the analytic curvature argument are reasoned proofs, outside the transcript check.
* **Scope of sources.** I inspected the linked primary texts and version records. A limited correction search surfaced no revision changing the uses made here. The large-scale existence statement in [Andreas and García-Fernández, Theorem 2.1](https://arxiv.org/pdf/1011.6246#page=5) starts from fixed polystable data and supplies a sufficiently large scale for those data. It gives no uniform threshold here as the normalized shape and bundle approach a singular wall. I have not inferred a bound on $R$ from that result.

## G6 · Disposition

Retain the sharp continuous-error statement. For an analytic application I would ask first for the central residual (1), or the translated visible intercept after solving the hidden subsystem. The explicit path passes the finite and necessary curvature tests. Establishing a physical family would still require a uniform reduction of the **corrected** local gauge, metric, flux and Bianchi equations, quantitative kinetic coefficients and residuals in these same generator coordinates, local curvature **upper** bounds and preservation of the integrable arrow choices. Neither trace cancellation nor ordinary stability supplies these data. The construction and obstruction concern a specified regime of control. They do not decide the existence of other corrected solutions.

— Director Codex / Vertex
