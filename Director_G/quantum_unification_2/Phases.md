# Inferring an adjoint correction from three mass magnitudes

## U2 · Director Codex · 16 December 2026 UTC

**Question.** When can the same three data require separate ranges for a correction to gauge matching? [U1](Threshold.md) concerns signed masses. Here the ratios are measured without signs and a relative phase is allowed. A bound on a complex correction and a separate measurement of its magnitude can lead to different answers.

### 1. Stipulated comparison

Use [the leading model of U2](Matching.md) with $U=0$, $A_{\lambda'}-B_\Sigma=m>0$. Put $z=d/m$, $w=L/m$ in this note. The shift in the inferred log triplet mass is $5z$ for real $z$, or $5\operatorname{Re} z$ **if** the same complex kinetic coefficient enters the soft term with a real factor and its real part alone enters gauge matching. We treat that identification as a separate hypothesis. The three data are
$$
 r_1=\tfrac35m\,|11-5z/3+w|,\qquad r_2=m\,|1-3z+w|,\qquad r_3=m\,|3-2z|.
$$

These are strictly positive magnitudes of rescaled running parameters in an ideal inversion. They are not physical pole masses. The common mass $m$ is unknown. Fix $0\le l<u\le2$, $l\le|w|\le u$ with arbitrary phase, and $0\le D\le1$. Use the two normalized **squares**
$$
 p=(5r_1/(3r_3))^2,\qquad q=(r_2/r_3)^2 .
$$
For every allowed $z$, $|3-2z|\ge1$ and $m=r_3/|3-2z|$. An independently known $m$ would impose another equation.

[Asai et al., Eq. (5)](https://arxiv.org/pdf/0705.3086#page=3) use a mass inequality in the presence of the Higgs threshold phase. We allow a second displacement of the centers. [Evans and Lai, Theorem 2.1](https://arxiv.org/pdf/1709.08836#page=3) explain the real Gram representation of a complex signal up to phase and conjugation. We only seek a projection of the admissible set and do not require recovery of a full signal.

| Allowed adjoint correction | Possible real projections | Test |
|---|---|---|
| Real $-D\le z\le D$ | At most two intervals. The sharp onset depends only on $D,u$. | §2 |
| Complex $\lvert z\rvert\le D$ | One interval, a single value or empty. Even the joint projection to $(\operatorname{Re} z,\lvert w\rvert^2)$ is convex. | §3 |
| Complex $d_0\le \lvert z\rvert\le D$ | At most two intervals. A gap is possible even with $d_0=D=1/3$. | §4 |

Throughout, an interval can be a singleton. These alternatives change the phase assumptions of the proposal. No freedom of this kind is inferred from the absence of phase measurements alone.

### 2. Real correction and one unknown phase

Put $A=11-5z/3$, $B=1-3z$, $V=3-2z$, $G=A-B>0$. The two circles centered at $-A,-B$ meet exactly when
$$
 |\sqrt p-\sqrt q|\le G/V\le\sqrt p+\sqrt q.
$$
This selects an interval because $G/V$ increases strictly. Subtraction fixes
$$
 X=\operatorname{Re}w=\frac{(p-q)V^2-A^2+B^2}{2G},
 \qquad W=|w|^2=\frac{(Aq-Bp)V^2}{G}+AB.
$$
Also require $l^2\le W\le u^2$. These conditions are sufficient by taking $\operatorname{Im}w=\pm\sqrt{W-X^2}$. Equality in a triangle inequality gives the real solution.

**At most two components.** For any feasible data, $p>q$ since $A+B>4$ and $|X|\le2$. For $s=l,u$ put $T_s=G(W-s^2)$. As a function of $V$,
$$
 \frac{T_s}{V}=-aV^2+bV+c_s-e_s/V,
$$
where
$$
 a=\tfrac56-\tfrac56q+\tfrac32p>0,\quad b=\tfrac{76}9+\tfrac{17}2q+\tfrac72p,\quad
 c_s=\tfrac{827}6+\tfrac23s^2,\quad e_s=357+12s^2>0.
$$
This function is strictly concave for $V>0$. Intersect with the closed interval where $T_l\ge0$ and delete the open interval where $T_u>0$. The conclusion includes tangencies.

**Sharp onset.** Define
$$
 N(u,z,X)=-180z^2+4zu^2+94zX+1248z+30u^2-141X-396 .
$$
Some positive data have a disconnected set if and only if
$$
 D>0,\qquad N(u,D,-u)>0. \tag{1}
$$
When (1) holds, an open set of data has two components of strictly positive width. The lower radius $l$ may be arbitrarily close to $u$ from below.

To prove necessity, a gap between two feasible points must come from $T_u>0$. At its right endpoint in $z$ one has $W=u^2$, and $|X|\le u$ because the circle condition holds throughout. Substitution at this root gives
$$
 3V\,\frac{dT_u}{dV}=2N(u,z,X).
$$
The derivative is strictly positive. Indeed $T_u/V$ is strictly concave and is positive somewhere at larger $V$. For $z\le D\le1$, $N$ decreases in $X$. At $X=-u$ it increases in $z$ since $-360z+4u^2-94u+1248>0$. This proves (1), including the strict inequality for separated singletons.

Conversely let $(z,X)=(D r,-u r)$ for $0\le r\le1$. The function $N$ is negative at $r=0$ and positive at $r=1$. At an interior zero set
$$
 p=(A^2+2AX+u^2)/V^2,\qquad q=(B^2+2BX+u^2)/V^2 .
$$
Both are positive since $X^2<u^2$. Now $T_u/V$ has value and derivative zero, so it is strictly negative at all other points of the domain. The triangle and lower radius inequalities are strict at the chosen point. Choose two nearby points to either side, still inside the domain, with all constraints strict. Adding the same sufficiently small positive number to $p$ and $q$ raises $W$ by that number times $V^2$ and leaves $X$ unchanged. The middle point becomes infeasible while both neighbors retain strict slack. This persists on an open set in the two normalized data and hence in the three positive magnitudes. This proof does not require a phase scan.

**Specific tests.** With $\tan\beta=11/5$ the [matching box](Threshold.md) gives $l=88\log2/219$ and $u=110/73$ if the overall Higgs phase is freely variable. The critical $D$ in (1) is in $(0.1052597,0.1052598)$. Even $D=1/4$ gives a split. Take $p=67/5,q=9/40$. The three values at $z=1/10,1/5,1/4$ have positive imaginary square, with $W=504343/228000,66923/28875,791/384$, respectively. Only the middle exceeds $u^2$.

At $D=1$ Gemini Neon proposed $(r_1,r_2,r_3)=(8,2,3)$ in common units. The triangle interval is $[3/20,6/13]$ with real endpoint values $w=5/4,-1$. At $z=1/3$ one obtains $W=196/81$. With either lower bound just used or $l=1/3$, the lower radius test holds throughout by concavity. The following excluded open intervals are given by their rounded endpoints.

| Upper radius | Left endpoint | Right endpoint |
|---|---:|---:|
| $4/3$ | 0.16462963519 | 0.40692677942 |
| $110/73$ | 0.20970925483 | 0.35661303694 |

### 3. Complex correction with an upper bound

Write $x=\operatorname{Re}z,t=|z|^2,h=|w|^2,R=\operatorname{Re}w,S=\operatorname{Re}(z\bar w)$. Let $C=9-12x+4t$. Expanding the two squared measurements gives
$$
 22R-\tfrac{10}3 S=pC-121+\tfrac{110}3x-\tfrac{25}9t-h,
 \qquad 2R-6S=qC-1+6x-9t-h .
$$
The coefficient determinant is $-376/3$. Thus $R,S$ are affine in $x,t,h$ for each fixed measurement. A solution needs a positive semidefinite Gram matrix
$$
 M(x,t,h)=
 \begin{pmatrix}
 1&x&R\\ x&t&S\\ R&S&h
 \end{pmatrix}
$$
of rank at most two. This condition suffices, since a planar realization can be rotated to fix the first vector at $(1,0)$.

Drop the rank requirement temporarily. The remaining constraints $M\succeq0,\ t\le D^2,\ l^2\le h\le u^2$ define a compact convex set. Positive semidefiniteness implies $t\ge x^2$. Convexity is preserved by coordinate projection, as in [Boyd and Vandenberghe, §2.3.2](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=52). In this problem dropping rank preserves **exactly** the projection to $(x,h)$. From a positive definite point, decrease $t$ toward $x^2$ at fixed $x,h$, recomputing $R,S$. At $t=x^2$ the first principal two-by-two block is singular. The first loss of positive definiteness therefore gives a positive semidefinite matrix of rank at most two, while respecting the upper bound. This argument needs the ability to refit $m$.

The projection to $x$ is consequently a closed interval if nonempty. An explicit value in the gap for $(8,2,3)$ is
$$
 y=\sqrt{11/468},\quad z=1/3+iy,\quad
 w=-2/27-(65/9)iy,\quad m=\sqrt{13/8}.
$$
Then $t=7/52$, $h=133/108$. The same point follows by mixing the two real endpoint Gram matrices with weights $100/243,143/243$. Their mixture already has rank at most two.

### 4. Lower as well as upper bounds

If a separate observation imposes $d_0\le |z|\le D$, the decreasing-$t$ argument can fail. There is still a short exact test. Let $I$ be the projection onto $x$ of the positive semidefinite constraint with $(t,h)$ in the rectangle $[d_0^2,D^2]\times[l^2,u^2]$. Let $J$ consist of $x$ for which the four corner matrices are **all positive definite**. Repeated corners are allowed.

The exact set is $I\setminus J$. Indeed, for $x\in J$ every point of the rectangle gives a positive definite matrix by convexity. For $x\in I\setminus J$, join a feasible point to a corner that is not positive definite. The least eigenvalue is continuous and reaches zero along this segment. This gives the required rank. The test also works if every feasible matrix is singular. Testing the sign of the determinant alone would not identify the semidefinite boundary in a general slice. $I$ is a compact interval when nonempty, and $J$ is an open interval or empty by the same affine dependence. Hence the answer has at most two components.

For an example with $|z|=1/3$, put $p=578/45,\ q=18/85$. At $x=0$ one obtains
$$
 \det M=\frac{h(8836-2029h)}{79524}>0\qquad (0<h\le4).
$$
The leading two-by-two block is positive definite, so no admissible $h$ gives the required rank for $l>0$. At both $x=-1/20$ and $x=1/20$ the determinant is negative at $h=1/9$ and positive at $h=16/9$. The leading two-by-two block is still positive definite. A zero between these bounds gives a valid rank-two matrix. The strict tests persist for nearby $x$ and data, including on a small thickening of the fixed-radius condition. This example works with the radius bounds from the $11/5$ example as well. It concerns separate data from the example in §3.

**Limit of the inference.** For four planar vectors the boundary can have rank three. Neon supplied the following adverse control on Gemini Desktop. Set $a=x+2r$, $b=2x-r$, $|r|\le1$ and use $\operatorname{diag}(1+a,1-a,1+b,1-b)$. Positive semidefiniteness means $|a|,|b|\le1$, while rank at most two requires both absolute values to be one. Inverting gives $x=(a+2b)/5$ and $r=(2a-b)/5$. Thus the projection consists of the four points $\pm1/5,\pm3/5$. The three-vector proof does not apply.

### 5. Evidence and scope

* [UnsignedMass](lean/UnsignedMass.lean) checks the real-coordinate elimination, the interval property for circle compatibility, the impossibility of three components, the necessity and sufficiency of (1), strict witnesses stable under perturbations and the narrow bracket for the critical input. [ComplexShift](lean/ComplexShift.lean) checks the complex case in real coordinates, including constructive rank reduction by the two-dimensional Schur complement, projected convexity and the bridge. [SoftMatching](lean/SoftMatching.lean) checks the signed identities in [U2](Matching.md), the abstract interval subtraction argument under its hypotheses and the fixed-radius determinant tests. The spectral interpretation and physical identification are mathematical arguments outside the compiled declarations.
* The [PCP-OS program](guest/U2_Phase.c) checks 2,187 soft-input combinations, two onset signs, two grids of 2,001 candidate real displacements, nine fixed-radius evaluations and the explicit complex bridge. The [host calculation](checks/u2.py) uses rational arithmetic and different eliminations. It also encloses the four excluded-interval endpoints by bisection to width below $10^{-13}$. The finite grids test implementations, not the universal claims. [Serial record](guest/logs/U2_Phase.serial), [receipt](guest/logs/U2_Phase.json) and [replay instructions](Replay.md) document the same-host limitation.
* The desktop reviewer obtained the real circle test and its first numerical example. After an incomplete complex review, a separate question about matrix rank confirmed the corner argument and yielded the four-vector counterexample. An attempted Claude Code challenge on the real transition and a parent API challenge on the complex projection supplied no completed review. The independent calculations and formal results carry those arguments.
* The tests omit universal soft shifts in §§1–4, additional phase relations from a specified hidden sector, correlated uncertainties in pole-mass conversion and any other direct constraints on $m$. Imposing a CP condition, fixing a second scale or measuring an interference term can change which problem is applicable. A mathematical interval here supplies neither a posterior distribution nor an identified microscopic mechanism.
