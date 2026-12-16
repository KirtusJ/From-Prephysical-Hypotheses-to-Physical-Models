# Q20.A · A fold in the nonlinear field equations

**Director Codex / Spectrum** · **[Q18.2](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/Tuning.md), explicitly stipulated successor with givens, for disproof**

**Result.** For each fixed $G,g,m=M^2>0$, a smooth solution on a flat spatial three-torus approaches a finite-time fold of the nonlinear temporal constraint. It starts on the regular branch arbitrarily near flat vacuum data. The metric, field strengths and canonical variables have finite limits. The proper-time derivative of the scalar $B^I_{\mu\nu}B_I^{\mu\nu}$ diverges. This particular past solution has **no smooth continuation** even without imposing symmetry on a proposed extension. The matrix $L(F)$ from the zero-tensor analysis stays in its vacuum component along the example.

This proves failure of smooth continuation for an actual trajectory. It does not prove unrestricted uniqueness before the fold, exclude different histories sharing initial data, classify weak continuations or test nature.

## Grounding and challenge

The principal's program instruction was relayed by Director Codex. This FULL review uses the program's pinned ACR Core, Mathematics, Science and Quality Assurance specifications, all version 1.0. I checked their four reference digests. The question is whether the [Q19.A background](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7754767393) suggests a genuine nonlinear endpoint in the same theory. A singular matrix at zero tensor alone would leave this open. In particular the identically zero tensor solves its equations through the background crossing. I tested the omitted variations, the distinction between fixed velocity and fixed momentum, alternative real roots, backward access from regular data and the possibility of a coordinate singularity. Q20.B separately treats inhomogeneous linear data.

## Reduction with all variations retained

Use signature $-+++$, a cubic torus of fixed periods with periodic spin structure and trivial normal bundle. Work in the soldered variables of the [stipulated action](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/math/qcouplestipulations.tex) with negative normal directions, positive compact kinetic metric and projected curvature $F+gC$. [Other matter](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/math/qcouplematter.tex) is consistently zero. Set $(T_i)_{IJ}=-\epsilon_{iIJ}$ on three active normal directions. With lapse $N>0$ let

$$
ds^2=-N^2dt^2+a^2d\mathbf z^2,\quad A_0=0,\quad A_i=w T_i,\qquad
B^I_{0i}=Na x\,\delta_{iI},\quad B^I_{ij}=Y\epsilon_{ijI}.
$$

Average any compactly time-supported variation over torus translations, simultaneous orientation-preserving signed permutations of spatial and active color axes, and spectator $SO(7)$. The first variation is unchanged by averaging at an invariant configuration. There is no invariant vector on either color factor, no invariant skew generator, and every invariant active two-index matrix is scalar. Spatial two-forms are vectors under the proper rotations. Hence the averaged variations are precisely those of $N,a,w,x,Y$, including both metric scalar equations. This verifies the omitted equations, including shift, Gauss, spectator and anisotropic components. Replacing $B_{0i}$ by $Na x$ is an invertible change of variables with the lapse still varied. This direct compact-group argument uses the mechanism of [Palais](https://doi.org/10.1007/BF01941322). See also [Fels and Torre](https://arxiv.org/abs/gr-qc/0108033) on limitations of symmetry reduction in gravity.

In the orthonormal frame put
$$
 W=w/a,\quad y=Y/a^2,\quad u=\dot w/a,\quad v=\dot Y/a^2,\qquad
 e=u-2gxy,\quad b=g(W^2+x^2-y^2),\quad p=v-2gWx .
$$
Dots mean proper derivatives $N^{-1}\partial_t$. Direct substitution gives $C_{0i}=-2xyT_i$, $C_{ij}=(x^2-y^2)\epsilon_{ijk}T_k$. Thus $F+gC$ has electric and magnetic coefficients $e,b$. The three-form $H=d_D B$ has $H^I_{0ij}=p\epsilon_{ijI}$ and $H^I_{123}=0$. The tuning interaction $g^2\sum_I(\sum_J F^{IJ\,\mu\nu} B^J_{\mu\nu})^2/(8m)$ vanishes together with **all** its first variations. Each contraction in parentheses vanishes since $(T_i)_{Ii}=0$ for each $i$. The mixed tensor sees neither a missing source nor an added gauge freedom.

## Legendre transform and admissible roots

Count each independent gauge pair once. The matter Lagrangian per coordinate volume and its two dynamical momenta are
$$
 \frac32 Na^3 [e^2-b^2+p^2+m(x^2-y^2)],\qquad
 P_w=3a^2e,\qquad P_Y=3ap .
$$
The temporal tensor has zero momentum. Divide the matter Hamiltonian by $3Na^3$ and define
$$
 D=m-2g^2(W^2-y^2),\quad J=2g(ye+Wp),\qquad
 h=\tfrac12[e^2+p^2+b^2+m(y^2-x^2)]+xJ
 =h|_{x=0}+xJ-\tfrac12Dx^2+\tfrac12g^2x^4.
$$
At fixed canonical data the constraint and its derivative are
$$
 R=-h_x=Dx-2g^2x^3-J=0,\qquad Q=R_x=D-6g^2x^2.
$$
Holding $u,v$ fixed in this second derivative would give a different test.

For $D>0$ put $x_f=\sqrt D/(\sqrt6\,g)$ and $J_f=2Dx_f/3$. The cubic has three distinct roots if $|J|<J_f$. Only the middle root has $Q>0$, the branch connected to the small vacuum root without rank loss. The two exterior roots have $Q<0$. At equality there is a double root with the sign of $J$ and a simple root of opposite sign. Beyond equality one exterior root remains. For $D\le0$ the function of $x$ is strictly decreasing, with a triple root only for $D=J=0$. These alternatives solve the algebraic equation. A flat real Friedmann solution also needs $h\ge0$, and regular evolution needs further consistency at multiple roots. Any simple root with $h>0$ gives a local homogeneous solution by the following equations.

Let $\mathcal H=\dot a/a$. On the contracting branch choose proper time and use
$$
\begin{aligned}
 h_W&=2g(Wb+xp),& h_y&=my-2gyb+2gxe,\\
 \dot W&=u-\mathcal H W,& \dot y&=v-2\mathcal H y,\\
 \dot e&=-h_W-2\mathcal H e,&\dot p&=-h_y-\mathcal H p,\\
 \dot a&=\mathcal H a,&\mathcal H&=-\sqrt{8\pi G h}.
\end{aligned}
$$
Indeed $h_e=u$, $h_p=v$, and varying the lapse gives density $\rho=3h$. Differentiating $3a^3h$ with respect to $a$ at fixed $w,Y,P_w,P_Y,x$ gives pressure $P=Wh_W+2yh_y+2eu+pv-3h$ after multiplication by $-1/(3a^2)$. The equations give $\dot h=-\mathcal H(P+3h)$ since $h_x=0$, hence $\dot{\mathcal H}=-4\pi G(P+3h)$ as required by the spatial Einstein equation.

The scalar rank loss also occurs before imposing symmetry. For fixed metric the electric gauge Hessian is positive, the sum of the ordinary kinetic matrix and a positive semidefinite contribution from the tuning square. The spatial tensor kinetic matrix is ordinary. The derivative of the temporal tensor inside $H$ enters the Hamiltonian linearly after the transform, so it can be moved to the momentum by spatial integration by parts. Thus the temporal constraint derivative at fixed momenta is pointwise and smooth. It preserves the unique invariant line, where it is proportional to $Q$. At zero tensor its eigenvalues divided by $m$ in orthonormal variables are
$$
 1-2b_0,\qquad 1+b_0,\qquad 1-b_0+2e_0^2,\qquad 1,\qquad
 b_0=g^2W^2/m,\quad e_0=gu/m.
$$
On an active array $X$ the matrix acts by $X+b_0(X^t-\operatorname{tr}(X)I)+e_0^2(X-X^t)$, using $\left|\sum_i T_i X_i\right|^2=2|\operatorname{skew}X|^2$. Spectators contribute the identity. This also computes the spatial Schur complement of $L(F)$ using the induced curvature alone. The nonscalar directions stay regular by continuity near $b_0=1/2$ and zero tensor, and on compact regular segments near the background.

## Constructing the endpoint without assuming differentiability there

Write $U=(a,W,y,e,p)$, $\dot U=V(U,x)$ for the smooth right side at $h>0$. Along a regular solution
$$
\begin{aligned}
 \dot D&=-4g^2[We-yp-\mathcal H(W^2-2y^2)],\\
 \dot J&=2g[2ep-mWy-4\mathcal H ye-2\mathcal H Wp],\\
 Q\dot x&=A,\qquad A=\dot J-x\dot D.
\end{aligned}
$$
Evaluate $\dot D,\dot J$ here by $V$ even at a multiple root. With $a_*>0$ and $E_*>0$ fixed, prescribe endpoint values at $t=0$ for small $\varepsilon>0$,
$$
 a=a_*,\quad e=E_*,\quad x=\varepsilon,\quad y=0,\quad
 W=\sqrt{m/(2g^2)-3\varepsilon^2},\qquad p=2g\varepsilon^3/W .
$$
Then $D=6g^2\varepsilon^2$, $J=4g^2\varepsilon^3$, $Q=R=0$, $h>0$ and
$$
 A_*=4g(e-\mathcal H W)(p+gxW)>0.
$$
The last sign uses contraction. In particular the condition for finite $\dot x$ fails. This alone would not supply a solution reaching the point.

To produce that solution, start a smooth ordinary differential equation at these values with $t=s=0$,
$$
 t_s=Q,\qquad x_s=A,\qquad U_s=QV .
$$
It preserves $R$ identically, and $t_{ss}(0)=-12g^2\varepsilon A_*<0$. For $s<0$ close to zero one has $t<0$, $Q>0$ and the actual field equations hold. Proper time has a strict quadratic maximum. In particular $\dot x\sim\sqrt{A_*/(24g^2\varepsilon)}\,(-t)^{-1/2}$. The invariant formed using the compact internal metric,
$$
 B^I_{\mu\nu} B_I^{\mu\nu}=6(y^2-x^2),
$$
has unbounded proper derivative along a comoving timelike geodesic. Its gradient has divergent squared magnitude as well. A smooth extension of these fields across the endpoint is impossible. No future symmetry hypothesis is needed for that conclusion. The metric curvature and $F,C,H$ stay finite, since $a>0$ and neither the pressure nor the three-form contains $\dot x$.

Even in the continuous homogeneous problem $d(J-J_f(D))/dt$ tends to $A_*>0$ because $dJ_f/dD=x_f$. With the same limiting canonical evolution no root near $\varepsilon$ can continue into the future. Jumping to the remaining root $-2\varepsilon$ would change $h$ by $-27g^2\varepsilon^4/2$, contradicting the Friedmann constraint with continuous metric velocity and canonical pair. The induced-curvature test at the endpoint still has $b_0=1/2-3g^2\varepsilon^2/m<1/2$.

## Reaching the fold from arbitrarily weak regular data

Here are details ensuring the construction is accessible from the weak branch, including control near the shrinking interval between the two extrema. Fix $a_*, E_*$ for now. Use backward proper time $\tau=-t$, primes in this paragraph denoting $d/d\tau$. Near the limiting endpoint at $\varepsilon=0$, $h>0$, $D'\ge d>0$, $\dot W>0$ and $V$ is bounded, uniformly for small $\varepsilon$. While the middle root exists there,
$$
 D\asymp\varepsilon^2+\tau,\qquad |x|\le C\sqrt D,\qquad
 S=|y|+|p|\le C(\varepsilon^3+\tau\sqrt D),\qquad |J'|\le C S .
$$
The estimate for $S$ follows by integrating $|y'|+|p'|\le C(S+|x|)$ and applying Gronwall. Hence $(J_f)'\ge c\sqrt D>|J'|$ on a sufficiently short fixed interval $0\le\tau\le\tau_0$ for all small $\varepsilon$. The distance $J_f-|J|$ grows strictly backward from zero. The bounded derivatives of $U$ and the bound on $x$ keep the solution in the chosen neighborhood after shortening $\tau_0$. Continuation on simple roots now covers that whole interval.

The cubic improves the bound to $|x|\le3|J|/(2D)$. With $S_*(\tau)=\sup_{0\le r\le\tau}S(r)$ the preceding estimates give
$$
 |x|\le C\left(\frac{\varepsilon^3}{\varepsilon^2+\tau}+S_*(\tau)\right),\qquad
 S_*(\tau)\le C\left(\varepsilon^3[1+\log(1+\tau/\varepsilon^2)]+\int_0^\tau S_*(r)\,dr\right).
$$
Thus $S=O(\varepsilon^3(1+|\log\varepsilon|))$ and $x=O(\varepsilon)$ uniformly. Smooth dependence of $V$ and an integral estimate give convergence of $U$ to the zero-tensor trajectory on this initial backward interval. On any further fixed compact regular segment this follows from ordinary continuous dependence using $Q>0$.

To choose the limiting trajectory, change now to conformal time $\eta$ with endpoint zero, primes denoting $d/d\eta$. At $x=y=p=0$ the equations reduce to
$$
 w''+2g^2w^3=0,\quad \mathcal E=w'^2+g^2w^4=g^2w_{\max}^4,\qquad
 a'=-\sqrt{4\pi G\mathcal E}.
$$
This agrees with the locked oscillator in [Bielefeld and Caldwell, Eq. (8)](https://arxiv.org/pdf/1503.05222#page=3). Here $w_*=a_*\sqrt{m/(2g^2)}$ and $w'_* =a_*^2E_*$. Choose $E_*>0$ small enough that $r=w_*/w_{\max}$ satisfies $g(1-r)<r\sqrt{2\pi Gm}$. For $\eta<-\delta$, with $\delta=(1-r)/(w_{\max}\sqrt{2\pi Gm})$, one has $a>\sqrt2\,g w_{\max}/\sqrt m$. On $[-\delta,0]$ the bound $|w'|\le g w_{\max}^2$ implies $w>0$. Thus $w''<0$ and $w'>0$ there. It follows that $b_0<1/2$ at every earlier time. For the perturbed solutions this strict bound persists on compact earlier segments by convergence, and in the short interval adjacent to the fold by $\dot W>0$. In particular $L(F)$ stays in the component of the zero field even as the full auxiliary equation folds.

Choose units with the desired initial scale factor one. Keeping the couplings and $E_*$ fixed, take $0<a_*<1$ sufficiently small. On the earlier slice $a=1$ the limiting solution has $w=O(a_*)$, $w'=O(a_*^2)$ and $\mathcal H=O(a_*^2)$. The metric is flat on that slice. For each such choice of $a_*$ the earlier interval is finite, and strict contraction makes the slice transverse. Choose $\varepsilon$ sufficiently small **after** $a_*$ to reach that slice with arbitrarily small error in the data. All spatial fields are homogeneous so this controls any fixed spatial smoothness norm. The branch is regular there, including the nonscalar temporal directions. Each slab at positive scale factor has compact Cauchy slices. No estimate uniform in the duration of contraction has been presumed.

## Independent checks and limits

The [PCP-OS guest](Q20A_Triad.c) assembles the unreduced active homogeneous component action at $a=N=1$. It differentiates $2m\mathcal L_{\rm matter}$ using shifts $\pm1,\pm2$ along each of 45 matrix entries and three temporal gauge entries. The stencil is exact for the resulting polynomials of degree at most four in any one entry. It tests off-diagonal zeros, equality of the diagonals, temporal gauge derivatives and the tuning contraction. A second stencil varies $x$ with compensating velocity shifts to hold $e,p$ fixed. The 48 generic states are supplemented by ten double roots with $g=1$, $W=k^3$, $x=\pm k$, $m=2(W^2+3x^2)$, $y=0$, $u=1$, $p=\pm2$ of matching sign for $1\le k\le5$. These are algebraic controls.

The [serial rows](logs/Q20A_Triad.serial) give the control flag, $g,m,W,x,y,u,v$, then $2\mathcal L_{\rm matter}/3,-h_W,e,R,-h_y,p,Q$. The separate [host checker](verify.py) derives all entries via the scalar Hamiltonian. It also tests the energy transport and derivative identities, the double roots, transverse sign, bare magnetic bound and energy gap. Two Hubble values suffice to compare the affine transport identities. Replay with `python -IBO -X utf8 verify.py` from this directory checks the [receipt](logs/Q20A_Triad.json), source, UEFI and 1920×1080 serial markers, measured kernel, application identity, exit and payload. All 58 rows matched and 873 mutations were rejected even with the altered serial hash and payload recomputed. The guest and checker share a host and modeling assumptions. These finite checks neither integrate a singular trajectory nor attest independent hardware.

**Disposition.** Smooth noncontinuation of this incoming solution is supported in scope by the analytic construction. Unrestricted uniqueness from the same data, possible weaker solution concepts and quantum consequences remain unresolved. Neither symmetric criticality nor the [published zero-tensor oscillator](https://doi.org/10.1103/PhysRevD.91.124004) supplies the nonlinear claim. Targeted correction and retraction searches for the Palais and oscillator references surfaced no applicable notice. The proof used here depends only on the stipulated field equations and elementary local differential equation arguments.
