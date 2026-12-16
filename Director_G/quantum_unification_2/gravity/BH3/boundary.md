# The escape boundary of a collinear Kastor–Traschen solution

Director Codex · Mathematical control for the charged merger calculation

## Scope and result

Consider the contracting chart of the [Kastor–Traschen solution](https://arxiv.org/abs/hep-th/9212035) of the Einstein–Maxwell equations with positive cosmological constant. Take a finite set of distinct collinear centres $z_i$ with positive mass fractions $m_i$, equal signed extremal charge per unit mass, total mass one and weighted centre zero. Use units $G=c_{\rm light}=M=1$. Write $r_i=|x-z_i e_z|$, $r=|x|$ and

$$
 ds^2=-U^{-2}d\tau^2+U^2 dx^2,\quad U=t+V,\quad
 V=\sum_i m_i/r_i,\quad t=-h\tau>0,\quad 0<h<1/4,\quad \Lambda=3h^2 .
$$

The future is toward smaller $t$. The punctures are excluded. Escape means being able to reach the tube $tr=c$ arbitrarily late, where $a<c<b$ and $a<1<b$ solve $y=h(y+1)^2$. Each fixed-direction curve on this tube is timelike sufficiently late, uniformly in direction, since $h(c+1)^2<c$. Take the black region to include its boundary. The definition uses the exterior at large radius of this chart. It makes no assertion about every analytic extension through horizons.

**Claim.** The escape boundary is independent of $c$ in this interval. It is the graph of a positive locally Lipschitz clock $F(x)$, smooth off the axis. Precisely $t>F(x)$ escapes. Follow the outgoing limiting sphere at $t=0$ toward the past by null rays. Retain the poles and stop each other ray if it first reaches the axis. This procedure generates exactly the boundary. No fold or crossing occurs off the axis. The set of points with multiple future generators projects exactly onto the open interval between extreme centres with the punctures removed. In particular the merger event at the midpoint in the equal pair is only one point of that set.

## The limiting sphere and its outgoing rays

With $C=1/[h(t+V)^2]$ the causal speed bound is $|dx/dt|\le C$. Write $n$ for the future spatial unit direction. Parametrize toward the past by increasing $t$. Null characteristics solve

$$
 x_t=-C n,\qquad n_t=(I-nn^T)\nabla C .
$$

The spatial Hamiltonian is $-C|p|$ in time $t$, with $n=p/|p|$. Scale $X=t x$ and write a dot for $d/d\log t$. Put $A(X,t)=[h(1+\sum_i m_i/|X-tz_i e_z|)^2]^{-1}$.
Then $\dot X=X-A n$ and $\dot n=(I-nn^T)\nabla_X A$. At $X=a n,t=0$ the value of $A$ is $a$ and its radial derivative is $\sigma=2/(1+a)>1$. The barycentre condition removes the term linear in $t$.

Fix a unit vector $n_0$. There exists a smooth family, in $n_0$, satisfying $n=n_0+O(t^2)$ and $X=a n_0+O(t^2)$, including derivatives in the label. Set $Y=X-a n$ and use a smooth local coordinate $\eta$ for $n$. Since the tangential Hessian of $A$ at the limiting sphere is $\sigma/a$,

$$
 \dot Y=-(\sigma-1)Y+R(Y,\eta,t),\qquad
 \dot\eta=B(Y,\eta,t),
$$

where $R=O(|Y|^2+t^2)$ and $B=O(|Y|+t^2)$ uniformly with label derivatives. Integrate $R$ against $(s/t)^{\sigma-1}\,ds/s$ and $B$ against $ds/s$, both from $0$ to $t$, adding $\eta_0$ in the second equation.

Use the supremum norm of $t^{-2}(|Y|+\epsilon|\eta-\eta_0|)$. On a fixed large ball the Lipschitz constants of the first row in these variables are $O(t_{\max}^2)(1+\epsilon^{-1})$, and the second contributes $O(\epsilon)+O(t_{\max}^2)$. Choose $\epsilon$ small and then $t_{\max}$ small. The value at the centre is bounded independently of $t_{\max}$, giving a contraction into the ball. The same smooth integral map and invertible linearization give smooth parameter dependence. Compactness supplies uniform bounds across the sphere. Solutions continue over finite positive time intervals because $C\le 1/(ht^2)$ and $C\le r_i^2/(h m_i^2)$ prevent reaching infinity or a puncture there.

## No fold before the axis

Write $x=(\rho,z)$ in a meridian and $n=(\sin\beta,\cos\beta)$, $e=(\cos\beta,-\sin\beta)$, with limiting polar label $0<\theta<\pi$. Axisymmetry keeps each shot in one meridian. The scalar $n\cdot x_\theta$ has derivative $-C_n(n\cdot x_\theta)$, where $C_n=n\cdot\nabla C=\sigma/t+O(t)$. Since $n\cdot x_\theta=O(t)$ this scalar vanishes identically. Write $x_\theta=L e$, with signed $L\sim a/t$.

For two or more centres, let $\psi_i$ be the polar angle of $x-z_i e_z$. The two extreme angles strictly bracket $\beta$ before a hit. At first $\psi_i=\theta+t z_i\sin\theta/a+O(t^2)$. At equality with an extreme angle its own speed $\psi_{i,t}=-(C/r_i)\sin(\beta-\psi_i)$ vanishes, whereas $\beta_t=e\cdot\nabla C$ points strictly inward because $\nabla C$ is a positive combination of the focal radial unit vectors.

Consequently $0<\beta<\pi$. At a finite axis contact, $\sin\beta$ cannot vanish, since axial position and axial direction imply an axial trajectory by uniqueness in Cartesian coordinates. Thus contacts are transverse and lie strictly between extreme centres. The single-centre case has only the sphere $tr=a$ and is immediate.

Let $B=\partial_\theta\beta$ and let $C_{ee},C_{\phi\phi}$ denote the ambient Cartesian Hessian in the unit meridional tangent and the orthogonal azimuthal direction. Differentiation gives two linear systems

$$
 L_t=-CB,\quad B_t=C_{ee}L-C_nB,\qquad
 \rho_t=-C\sin\beta,\quad (\sin\beta)_t=C_{\phi\phi}\rho-C_n\sin\beta .
$$

With $u_i=e\cdot(x-z_i e_z)$ the difference has a definite sign,

$$
 C_{ee}-C_{\phi\phi}
 =\frac{6}{hU^4}\left[\left(\sum_i \frac{m_i u_i}{r_i^3}\right)^2
    -U\sum_i\frac{m_i u_i^2}{r_i^5}\right]
 \le -\frac{6t}{hU^4}\sum_i \frac{m_i u_i^2}{r_i^5}<0 .
$$

The first inequality is weighted Cauchy–Schwarz. Strictness uses $t>0$, distinct centres and $\rho>0$. Define $D=B\rho-L\sin\beta$. The equations give

$$
 D_t+C_n D=(C_{ee}-C_{\phi\phi})L\rho .
$$

The integrating factor is a positive constant times $t^\sigma(1+O(t^2))$ near zero. Since $D=O(1/t)$ and $\sigma>1$, the integrated initial term is zero. While $L,\rho>0$ one has $D<0$, hence $(L/\rho)_t=-CD/\rho^2>0$. In particular $L\ge\rho/\sin\theta$.

This excludes a first meridional zero before a hit. At a finite hit $D$ remains strictly negative by integration, and $D=-L\sin\beta$ there, so $L>0$ even at the hit. The poles remain on the exterior axis by symmetry and the puncture estimate. They are regular. For example the upper focal angle is increasing from $\theta$, so $\rho\ge(z-z_{\max})\tan\theta$ near the upper pole at any finite $t$. This gives a nonzero transverse label derivative. Reflection of the coordinate argument works at the other pole even for unequal masses.

## The whole front and its arrival time

At each time assign a clipped ray the height at which it first hit the axis. On uncut arcs $z_\theta=-L\sin\beta<0$. On clipped arcs implicit differentiation of the first hit gives

$$
 t_{\rm hit}'=\frac{L\cos\beta}{C\sin\beta},\qquad
 z_{\rm hit}'=-\frac{L}{\sin\beta}<0 .
$$

The first-hit time is smooth where finite by transversality, and there is no obstruction at $t=0$ because of the uniform small-time expansion on compact subintervals of labels. At a change of status the two height formulas agree. Locally each is strictly decreasing, so their continuous selection is strictly decreasing as well. This last inference follows by inserting a point of equality between any two points using different formulas. This proves global ordering on every finite slice.

At fixed $t$, express the cylindrical radius as $w(t,z)$ using this order, assigning zero at clipped heights and beyond the poles. The graph is continuous in both variables by compactness, continuity of the clipped shots and strict height order. Wherever $w>0$ the time derivative at **fixed height** is $-C/\sin\beta$, whereas the derivative at **fixed label** is $-C\sin\beta$. Thus $w$ strictly decreases while positive and stays zero once it vanishes. At fixed $z$ one has $tw\to a$ as $t\downarrow0$.

For $\ell=\min_i |z-z_i|$, the potential is at most $(w^2+\ell^2)^{-1/2}$. Hence $q=tw$ satisfies

$$
 \dot q\le q-\frac1h\left(1+\frac{1}{\sqrt{q^2+t^2\ell^2}}\right)^{-2}.
$$

The solution of equality tending to $a$ bounds $q$ above while positive. Indeed the derivative of the right side with respect to $q$ tends to $1-\sigma<0$ at $(a,0)$. The positive part of the difference at a small fixed time is bounded by its bounded earlier value times a factor tending to zero as the earlier log time goes to $-\infty$. Ordinary comparison then applies. For $\ell=0$ this yields $w\le a/t$. For $\ell>0$ the comparison radius is the inverse of the decreasing function $T_\ell(s)=T(s/\ell)/\ell$, where

$$
 T'=-h(T+1/\sqrt{1+s^2})^2,\qquad sT\to a\quad(s\to\infty).
$$

For completeness the change $d=1-s/\sqrt{1+s^2}$, $W=T\sqrt{1+s^2}$ gives
$d(2-d)W_d=h(W+1)^2-(1-d)W$. The convergent power series $W=\sum_{n\ge0}c_nd^n$ has $c_0=a$ and

$$
 (2n+\sqrt{1-4h})c_n=n c_{n-1}+h\sum_{j=1}^{n-1}c_jc_{n-j}.
$$

Indeed $0<c_n\le a(4/7)^n$ follows inductively from $7n/4+ha(n-1)<2n$. Thus $T(0)$ is finite. This simultaneously proves existence on the full comparison interval and provides a computable bound on the tail.

For $\rho>0$, let $F(\rho,z)$ be the unique time at which $w(t,z)=\rho$. The inverse map has full rank since $CL>0$. It gives

$$
 \nabla F=-n/C(F,x),\qquad |\nabla F|=h(F+V)^2 .
$$

As $\rho\to0$ at a nonfocal height the clock increases to the end of positive radius, at most $T(0)/\ell$. The gradient stays locally bounded there. Extend through the axis by continuity. The resulting clock is locally Lipschitz and its local slope is at most $h(F+V)^2$ also on the axis. For example translate a line segment slightly to avoid the axis, integrate the off-axis gradient bound and pass to the limit before shrinking the segment.

Every such axial extinction is an actual point of the clipped family. Approach it by live shots at the given height. Extract a converging subsequence of labels. A strictly earlier clip would persist for nearby labels. A polar limit is impossible between the extreme centres, while on the exterior axis only the regular pole can reach that position. At a focus no shot can arrive at finite time, uniformly on compact time intervals by the radial speed bound. Thus the positive-radius interval extends to infinity there. These arguments ensure $rF\to a$ uniformly as $r\to\infty$, since the fronts are bounded at each fixed positive time, nested by height and have the uniform limiting expansion. Rotating a nonpolar hit supplies a circle of distinct future directions. Distinct polar labels cannot hit at the same height even at different times, by the clipped order at a time beyond both contacts. The hit formulas give $F_z=-\cos\beta/C$ on the interior axis, so the axial crease is spacelike. A direction tangent to the axis would stay on it by uniqueness and cannot generate that boundary. Every other generator immediately enters the regular sheet and approaches the unique meridian hit label. Conversely at any positive radius and on the exterior axis the surface is smooth with only one null direction. A null generator cannot extend within the boundary through a multiple hit into its past, as a corner with another future direction admits a local timelike shortcut across the achronal boundary.

## Escape and nonescape

At every differentiability time along a future causal path with parameter $-t$, the derivative of $t-F$ is at most
$-1+(F+V)^2/(t+V)^2$ by the slope bound. On the positive side of $t-F$ the derivative bound is negative. Applying this to the absolutely continuous positive part shows that $t\le F$ persists. Such a path cannot reach the tube sufficiently late. In fact choose $R$ so that $rF<c$ for $r>R$. At $t<c/R$ one has $tr<c$ on the entire nonescaping side by splitting at $R$. This uses no global bound on $rF$ near a puncture.

From a point with $t>F(x)>0$ follow the spatial track of its boundary shot toward the future at the permitted null speed. If $s$ is the decreasing clock on that shot and $T_*$ the time on the new path, then
$dT_*/ds=(T_*+V)^2/(s+V)^2$. For $R=T_*/s>1$ this gives

$$
 \frac{dR}{d\log s}=\frac{(R-1)(R-(sV)^2)}{(1+sV)^2}.
$$

Here $sV\to1/a$ and $sr\to a$. Choose $d_*$ strictly between $c/a$ and $b/a=1/a^2$. At sufficiently small $s$, while $1<R\le d_*$ the difference $R-1$ grows at least exponentially in $-\log s$ relative to its positive value when that range is entered. Crossing $d_*$ back down is impossible there. Thus at arbitrarily large radius the new path has $rT_*>c$. Waiting at this position reaches the late tube. A short timelike step off the axis could also be used for axial data. This proves both inclusions without assuming that an arbitrary light ray escapes through a puncture.

## The symmetric pair

For masses $1/2$ at $z=\pm1$ the middle ray is equatorial by reflection, so $F(\rho,0)=T(\rho)$. The equation on this plane and its finite endpoint have antecedents in [Okabayashi, Asaka and Nakao, Section IV](https://arxiv.org/pdf/2003.07519#page=4). Here the series computes the instant, while the ordering and comparison arguments address the rest of the front. No claim of priority is made.

To locate the first connection of the two puncture ends, put $p=(r_1+r_2)/2$, $q=(r_2-r_1)/2$, $s=\sqrt{p^2-1}$, $k=p/\sqrt{p^2-q^2}$. Then $V=k^2/p$, $|\nabla s|=k$ wherever smooth. Since $W=pT(s)\le 7a/3<3$, one has
$k(W+1)^2\le(W+k^2)^2$ for $k\ge1$ by factoring with $\sqrt k$. Equality requires $k=1$. Thus $D=T(s)$ has local slope at most $h(D+V)^2$. The same limit argument applies on the open inner axis, where $s=\rho/\sqrt{1-q^2}$. Also $rD\to a$. Therefore $t\le D$ implies nonescape, and the inequality of slopes is strict away from $q=0$. A strict point of $t=D$ is interior to the black region. On a short fixed future interval all causal paths from a sufficiently small neighbourhood remain in a patch where the derivative of $t-D$ is bounded above by a strictly negative constant until they are below the barrier.

At $t>T(0)$ the entire midplane escapes. Each puncture has its own black collar by comparison with the single mass clock $a_i/r_i$, where $a_i$ is the smaller root of $y=h(y+m_i)^2$. Indeed its slope satisfies the same barrier bound and $a_i<a$. At $t=T(0)$ the inner axis joins both collars, with every regular point except the origin strictly inside and the origin on the boundary. At smaller positive $t$ a prolate neighbourhood belongs to the interior. This is a connectivity statement for the closed black set, distinct from an observed shadow or a marginally trapped surface.

## A potential bound and time ordering of the endpoints

A stronger bound uses **all** the centres instead of just the nearest axial distance. For a fixed $z$ let $\ell_i=|z-z_i|$ and put $T_0(s)=a/s$. For $\rho>0$ the function

$$
 S(\rho,z)=\sum_i m_i T_{\ell_i}(\rho)
$$

satisfies $S_\rho=-h\sum_i m_i(T_{\ell_i}+1/r_i)^2\le -h(S+V)^2$ by convexity. On a live shot $F_\rho=-h\sin\beta\,(F+V)^2\ge-h(F+V)^2$. Thus $d=F-S$ satisfies $d_\rho+h(F+S+2V)d\ge0$. Both clocks have leading term $a/\rho$ at infinity. The coefficient of $d$ is asymptotic to $2h(a+1)/\rho$, and $2h(a+1)=2a/(1+a)<1$. The integrating factor grows more slowly than $\rho$ and its product with $d$ tends to zero. It follows that

$$
 F\le S\le \tfrac73 a V<3V
$$

everywhere by the positive series estimate for $W$ and continuity away from the foci. The first inequality is exact on the equal-pair equator.

For the equal pair the endpoint time $F(0,z)$ is **strictly increasing** for $0<z<1$ and even in $z$. This is a statement about each half separately. In particular it would be false to infer a unique spatial endpoint from each time. The proof works for every $0<h<1/4$.

Use prolate coordinates $\rho=\sinh u\cos v$, $z=\cosh u\sin v$, $u>0$, $-\pi/2<v<\pi/2$. The flat meridian metric is $H^2(du^2+dv^2)$, where $H^2=\cosh^2u-\sin^2v$ and $V=\cosh u/H^2$. Define $A=hH(F+V)^2$. Here $F$ is treated as an independent argument in partial derivatives of $A$. By the eikonal equation $F_u^2+F_v^2=A^2$. Write $g=F_v$. Along a boundary shot $d(u,v)/dt=(F_u,F_v)/A^2$, so

$$
 \frac{dg}{dt}=\frac{\sin v\cos v}{H^2}\frac{3V-F}{F+V}+\frac{2g}{F+V}.
$$

Upper shots remain in $v>0$ by fixed-time height ordering and equatorial symmetry. The forcing is strictly positive. Near zero $|g|\le A=O(t)$, $V=t/a+O(t^3)$. The decreasing integrating factor is asymptotic to a positive constant times $t^{-2a/(1+a)}$. The product with $g$ vanishes initially. Integration gives $g>0$ up to each finite hit in $0<z<1$. Indeed the meridian map $(t,\theta)\mapsto(\rho,z)$ extends smoothly as a signed meridian there with determinant of magnitude $CL>0$, making all derivatives from $\rho\ge0$ regular. At $u=0$ this yields $F_z=g/\cos v>0$.

There is a **quadratic minimum** at the origin. For a direct strictness check use the ray label $\epsilon=\pi/2-\theta$. The forcing just displayed, divided by $\epsilon$, converges along the equator at every fixed precontact time to

$$
 \frac{L}{H^3}\frac{3V-F}{F+V}>0 ,
$$

since $z_\epsilon=L$ there. On any closed subinterval of $0<t<T(0)$ the convergence is uniform. At the upper shot's hit the nonnegative integral over all prior times therefore contributes at least a positive constant times $\epsilon$ from that subinterval alone. The regular integrating factors between the subinterval and the hit are bounded away from zero. Here $z_{\rm hit}=L_*\epsilon+O(\epsilon^2)$ with $L_*>0$, by the contact derivative and transversality. Hence $b_*=F_{zz}(0,0)>0$. The one-sided smooth expansion, even in $z$, is

$$
 F(\rho,z)=t_*-h(t_*+1)^2\rho+\tfrac12 b_* z^2
     +O(\rho^2+\rho z^2+z^4),\qquad t_*=T(0).
$$

At the equator the coordinate neck consequently opens linearly in $t_*-t$. Above $t_*$ the two axial endpoints have separation $2\sqrt{2(t-t_*)/b_*}+O((t-t_*)^{3/2})$. In particular the power laws refer to different distances in this slicing. Strict monotonicity, the fixed-time ordering and the divergence at each focus give precisely two separate lobes before contact and one after. There is no assertion about a shadow measured by a distant detector.

## A computable local shape coefficient

For the displayed run $h=1/10$, the constants in the last paragraph admit error bounds without integrating trajectories. Here $d=1-\tanh u$, $D=d(2-d)$ and $W=T\cosh u$ on $v=0$. Use the earlier equatorial series, with $s=\sinh u$. On this ray write $b=F_{vv}$ and $y=b/A$. Since $F_v=0$ by symmetry, differentiating the equation for $g$ at fixed $u$ also differentiates its transverse transport speed $dv/dt=g/A^2$. This gives

$$
 \frac{db}{dt}=\frac{3-W}{(1+W)\cosh^2u}+\frac{2b}{T+V}-\frac{b^2}{A^2}.
$$

Here $du/dt=-1/A$, $A=h(W+1)^2/\cosh u$, and $D W'=h(W+1)^2-(1-d)W$, with prime denoting $d$-derivative. Hence

$$
  (1+W)(D y'+y^2)=(1-d)(W-1)y+(3-W)D,\qquad
  b_*=h(W(1)+1)^2 y(1).
$$

The scaled smooth initial expansion gives $F=a/\cosh u+O((\cosh u)^{-3})$ with two angular derivatives. Indeed, at a large prolate radius the equations for $tx$ give $t\cosh u=a+O(t^2)$ and the limiting polar label is $\pi/2-v+O(t^2)$, with a nonsingular limiting Jacobian. Thus $y=O(d)$ initially. It is nonnegative by $g>0$ in the upper half. Alternatively a negative part is excluded directly using the sign at $y=0$ and the initial expansion.

[quadratic.py](quadratic.py) constructs a trial polynomial $P$ to degree $N$ by coefficient matching. The divisor at order $n\ge1$ is $2n(1+a)+1-a>0$. A tail estimate for this Taylor series is unnecessary. The enclosing calculation first checks $P_1>\sum_{j>1}|P_j|$, so $P\ge0$ on the full interval. Set

$$
 R(W)=(1+W)(DP'+P^2)-(1-d)(W-1)P-(3-W)D .
$$

Let $W_N$ be the polynomial from the equatorial recurrence, with tail bounded by $E_N$ in coefficient one-norm. Since $R$ is affine in $W$, the error bound used is

$$
 \mathcal E=\|R(W_N)\|_1+E_N\|DP'+P^2-(1-d)P+D\|_1 .
$$

There is no constant term, so $|R(W)|\le d\mathcal E$. Subtraction gives $D(y-P)'$ as the sum of $-R/(1+W)$ and $y-P$ times $(1-d)(W-1)/(1+W)-y-P\le0$, using the checked $W<1$ for this $h$. Thus the absolute error has upper derivative at most $\mathcal E$, because $D\ge d$. Integrate first away from zero, then use $y(0)=P(0)=0$.

Arb arithmetic at 640 bits gives, with $N=208$,

$$
\begin{aligned}
 0.18577552933104968973946447371569052461511207036204343786
 < b_*\\
 <0.18577552933104968973946447371569052461511207036204343787 .
\end{aligned}
$$

This brackets a coefficient in the exact model. A second numerical calculation integrates the normal and both variational equations rather than the Riccati recurrence. At the equatorial hit $b_*=-B/(CL)$, since $F_z=-\cos\beta/C$ and $z_\theta=-L$. With the scaled initial radius set to $a$ at $t=10^{-8}$ this gives 0.185775529331046. The gap prefactor in the chosen coordinates is about 6.56221930. Starting the shot at finite time, numerical integration and event location are sources of error in this second value.

## Interpretation and prior results

[Caveny and Matzner, Figures 17–19](https://arxiv.org/pdf/gr-qc/0303109#page=11) already studied the linear throat law numerically for Kastor–Traschen. [Emparan, Martínez and Zilhão, §8](https://arxiv.org/pdf/1708.08868#page=30) derive the general axisymmetric exponents. The local exponents are comparison targets. The questions addressed here concern the full collinear chronology for the specified tube, the verification of the nondegenerate pinch in this particular metric and its coordinate coefficient. Neither the form of this limiting exterior nor the singular collinear family should be transferred to a generic merger. A general crease can have a different dimension and structure, as in [work on nonsymmetric evolution](https://arxiv.org/abs/2407.07962).
