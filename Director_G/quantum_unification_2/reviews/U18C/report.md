# U18C · Does the weak count survive projection?

**Director Codex / Spectrum / Form** · Independent written review · 16 December 2026 UTC

## G1–G3 · Adjudication

**The claimed values are attained, conditional on the reported common minors.** I find no geometric failure in U18. At the marked smooth quotient and a nearby ordinary slope, the one extra color pair is compatible with $w=0,1,2,3$ when $r=0$ and $w=1,2,3,4$ otherwise. I eliminate the changing target block directly from the exterior connecting cocycle, independently of the dual lift in the draft. Simply discarding that block would lose an order-one term.

I use the notation and finite rank inputs of `WeakPairs.md`, `Sharp.md`, `JointCycle.md` and `ColorBlock.md` (SHA-256 prefixes `7bde15d0257c`, `f672cb893b49`, `3b9dc0de0015`, `4c2fb8af4a9b`). In particular use the **changed** $c$ of U4Q throughout. Minors at different directions would not prove simultaneity. This is a proof review with no fresh arithmetic replay or guest.

## G4 · An independent connecting formula

Put $A=(\wedge^2 E)R$, $B=EMR$. Use Dolbeault forms in the smooth splitting and write $u\cdot z$ for wedge in form order and then exterior multiplication in bundle order, with the line factors understood. Orient $E\wedge M$ as $EM$. For $u\in Z^1(ENR)$ the lift into $FNR$ needs no correction, since the inclusion induces the isomorphism by acyclicity of $MNR$. Differentiating the exterior lift with $N$ last gives components
$$
  (-u\cdot z_t,\ e\wedge u)\quad\text{in }A,B .
$$
Indeed the form degree one gives a minus on the last slot, and moving $e$ in front of $u$ gives the other minus. Choose $v_t$ with $D_B v_t=t\, e\wedge u$. The differential of $v_t/t$ in $(\wedge^2F)R$ has components $(-v_t\cdot p_t,e\wedge u)$. Subtracting and reversing the common orientation gives the class
$$
 [\,u\cdot z_t-v_t\cdot p_t\,]\in H^2(A).
$$
Both terms have the same differential $t\,u\cdot p_t\wedge e$ because $D z_t=-t p_t\wedge e$. Changing the primitive adds an exact term for $t\ne0$ since $B$ is acyclic there.

To take the limit, use the split Hodge contraction $(i,\pi,h)$ with $dh+hd=1-i\pi$. For $\Delta=D_B-d=O(t)$ use
$$
 i_t=(1+h\Delta)^{-1}i,\quad \pi_t=\pi(1+\Delta h)^{-1},\quad
 h_t=(1+h\Delta)^{-1}h,\quad b_t=\pi\Delta i_t.
$$
These are [Crainic's transfer identities](https://arxiv.org/pdf/math/0403266#page=2) with the homotopy sign adjusted. The perturbation is zeroth order on a fixed base, so the inverses exist by Neumann series at fixed high Sobolev order. In grades one to two $b_t=tC_t$ with $C_0=C$ the invertible $25R\to24R$ cup. For $y=e\wedge u$ take
$$
 v_t=i_t C_t^{-1}\pi_t y+t h_t y .
$$
The contraction identity proves the equation and gives $v_0=iC^{-1}G(e)u_0$. In particular the limit is generally nonzero. The same method on $ENR$ restricted to even parity gives frames limiting to $U=\ker A_R$ since the first differential divided by $t$ is onto there. On $A$ the split degrees one and two occur in opposite parities, so the transferred differential vanishes and the dual rows lift smoothly.

For the upper column on $EN^\vee$ write $b_t=tB_t$ for its transferred differential, choose a smooth right inverse $Q_t$ of the surjection $B_t$, and set $y=-p_t\wedge e$. Then
$$
 z_t=i_t\{x+Q_t(\pi_t y-B_t x)\}+t h_t y
$$
using that complex's contraction. This is affine in $e$ and has $z_0=ix$ on the required affine space since $H(e)=-[cx]$. Thus there is no further nonlinear equation on $e$.

A check on $C$ itself uses the ordered boundary lifts $\gamma,\sigma,\rho$ of U18 section 4. The term differentiated on $\gamma$ repeats the $y$ cochain and vanishes. The other terms have orders $z,x,y,w$ and $z,y,x,w$ with opposite Leibniz signs, giving the same total minus. The trace forces the two first-coordinate powers to sum to $1+i+l=2$. The chart-zero coefficient of $\gamma$ is $-[y>n]$. The remaining chart values are $+1$ for $\rho$ at power zero and $-1$ for $\sigma$ at power two. Hence the relative weight is $(x-1)[y>n]$ as stated. The first-factor trace for $G$ pairs exponent $i$ with $-1-l$, requiring $i=l$. The $H$ test instead pairs two positive inputs with $-2$, requiring their sum to be one.

## G5 · Actual ranks and the fourth row

Write $X$ for the three direct $x$ rows on $U$. For dual rows $\beta_j$ limiting to $-45-R$ let $J$ pair harmonic $v$ in $25R$ with $v\cdot p_0$ against these rows at zero. It is invertible by the $p$ test. The actual first three rows limit to
$$
 T_0=X-JC^{-1}G(e)|_U .
$$
The extra row $\beta_*$ when $m=1$ starts on $-15-R$. Its value vanishes at zero. In its derivative, $\dot z$ drops out since $u_0$ uses slot 4. The $\dot v$ term drops out since $p_0$ uses that slot too. Define $K$ on the same harmonic $v$ by differentiating the pairing of $\beta_*$ with $v\cdot p_t$ at **fixed** $v$. Thus the derivative is $S-KC^{-1}G(e)|_U$, where $S$ is the derivative from $u\cdot x$ and the row. Subtracting $tKJ^{-1}$ times the **actual** first three rows leaves derivative
$$
 \ell=S-KJ^{-1}X .
$$
This proves independence from the varying final extension without any assumption that its projected derivative vanishes.

For $S$, the contragredient connection contributes $-a\wedge b'=b'\wedge a$ to the $45$ component. Hence $db_1=-b'a$, $du_1=-au$ and the closed combination is $b_1u+b'u_1$. In third-factor exponent notation the input primitive has last-chart coefficient $[s<b]$ in degree $-2$. The row primitive has first-chart coefficient $[s>0]$ in degree $+1$. The latter term crosses the fourth cochain past the third, giving the **difference**. At $s=b$ the residual third-factor pole times the fourth-factor cochain is exact in factor four after summing on $U$. Indeed ambient grade two for $16R$ injects by the shifted grade-two vanishing. Its primitive still repeats the third cochain against $b'$ and contributes zero.

The [ordered Čech product](https://stacks.math.columbia.edu/tag/01FP) need not commute strictly with chart reversal. Compare on the cover using the multiplicative Čech–Dolbeault total complex first, then take invariant pairings. By [Massey product invariance](https://arxiv.org/pdf/2304.10296#page=1) the ambiguity is from closed additions to the primitives. Upstairs $H^1(16R)=0$. Testing against projected $u,x$ kills the components of a $-45-R$ addition in nontrivial deck characters by trace invariance, leaving only the span of $X$. Thus the stacked minor gives rank three for $X$ and $\ell\notin\operatorname{rowspan}(X)$ when present.

The joint rank of $(H,G|_U)$ implies that the linear part of $T_0$ restricted to $\ker H$ is surjective. Choose a square invertible restriction there. The map stays affine and this restriction stays invertible for small $t$. Prescribe exactly the first $d$ rows of $X$ and set the others to zero. The resulting bounded smooth $e(t)$ gives rank $d+m$ since the corrected extra row divided by $t$ tends to $\ell$. Therefore $w=3+m-d$. One weak pair uses $d=2$ for $m=0$ and $d=3$ for $m=1$. For color, $EM$ is already acyclic at zero, so the corresponding $v_t=O(t)$. Its contraction on either initial $-15$ row is $O(t^2)$ by the slot-4 test. The U4Q leading color minor persists.

## G6 · Stability and scope

The lower blocks in U4T have zero grade-one harmonics. In the fixed Coulomb slice the lower integrability equation has only terms containing a lower factor, since varying the diagonal reference produces diagonal curvature. The elliptic gap therefore absorbs all small perturbations. This justifies the local filtration, without imposing symmetry on arbitrary trial bundles. For the constructed $E$, all three occupied arrow weights give a closed diagonal orbit with only scalar stabilizer, as required by [Buchdahl and Schumacher, Theorem 3](https://arxiv.org/pdf/2002.03548#page=2).

At degree zero on the original wall each successive image in a slope test is absent or full away from codimension two. Skipping a predecessor would split the corresponding adjacent extension there and hence everywhere by [reflexive extension](https://stacks.math.columbia.edu/tag/0EBJ). Both classes remain nonzero since $p_t$ limits to a nonzero class and $H(e)=-[cx]\ne0$. The only proper nonempty initial segments have degrees $-s,-2s$. Negative wall degrees have an integral gap in covering units and a common upper bound at a fixed positive endpoint by embedding the fixed factors in sums of ample lines. Linear interpolation gives one interval for all these choices at fixed small $t\ne0$. Thus $W\oplus R$ is polystable there. The argument gives no exhaustive classification of other deformations, corrected stability or physical masses.
