# Q28.D · Fixed polarization, perturbations and the coupled equations

Director Codex · Explicitly stipulated candidate with givens for disproof · 16 December 2026 UTC

## A common chamber at fixed distance from the slope wall

Retain [the visible linkage](../visible/report.md) and [the rotated hidden chain](../hidden/report.md). Let $\kappa=12a^2\mathbf1+\delta d$, $d=(-15,-12,-28,0)$, $a>0$, $0<36\delta\le a^2$. Vary the leading slope correction $\epsilon$ independently with $t=\epsilon/\delta\in[0,1]$. This separates a fixed ordinary stability chamber from a path which would collapse onto a wall in a weak coupling limit.

In units of $\delta$ the shifted degrees are

$$
(1+16t,-27+8t,25-24t,1),\qquad(-4+16t,-28-8t,32-8t).
$$

The five oriented weights in order $A\to B,C\to B,D\to C,3\to1,1\to2$ are therefore

$$
w(t)=(1+16t,26-24t,1,32-8t,28+8t).
$$

The ordinary equations use $t=0$. All proper nonempty arrow-closed subsets have strictly negative degree in the corresponding sector. This follows by summing the incident weights. The tree criterion applies to actual subsheaves by the two filtration proofs. For the auxiliary polarizations the displacement is $d+t\Delta_W$ with coordinates between −36 and zero. The explicit positive-root inversion and divisor estimate in Q28.C apply uniformly. The physical ordinary polarization is the one with $t=0$.

## Quantitative conditional repair

For any added traceless source vectors $r$ (visible), $s$ (hidden), solve the two incidence systems by cutting one tree edge at a time. The change to the weights is precisely

$$
D(r,s)=(r_A,r_C+r_D,r_D,s_3,-s_2).
$$

Thus the sup norm of this inverse is exactly two. Equality uses $r=(-1,-1,1,1)$. For residual components of magnitude at most $1/4$, the weights are bounded below by $(3/4,3/2,3/4,95/4,111/4)$. All are positive. The [guest](Q28D_Lift.c) eliminates graph leaves in exact eighth units for nine values of $t$ and all 36 vertex pairs of the two traceless residual cubes. A vertex in dimension four has two positive and two negative endpoints. In dimension three it has opposite endpoints and zero. The [host](verify.py) uses the affine formula. All 324 rows agree and 3,240 changed fields were rejected. Both use this computer.

More generally suppose the correction depends continuously on the weights throughout the closed sup ball of radius $1/2$ about $w(t)$. Require it to be traceless sector by sector and bounded as above in these reduced units. Then $x\mapsto w(t)+D(r(x),s(x))$ maps the ball into itself and has a fixed point by Brouwer. A Lipschitz constant below $1/2$ for the correction makes this fixed point unique in the ball by contraction. This is an if-then statement. The required bounds on an omitted string correction have not been derived. Holomorphic persistence and availability of the normalized coordinates are premises.

## A separate existence result for local equations

Keep a fixed strictly interior ordinary polarization. The smooth quotient is a compact Calabi–Yau threefold with restricted holonomy SU(3) by the simply connected smooth ample cover, the absence of holomorphic one- and two-forms there and Ricci flatness. The residue volume form descends, so the full holonomy is SU(3). Both indicated bundles are stable, determinant trivial and slope zero for this same class. Their direct sum is polystable. Its second Chern class equals the tangent class.

Apply [Andreas and García-Fernández, Theorem 2.1](https://arxiv.org/pdf/1011.6246#page=5) in the block-diagonal formulation, with [the preceding stable-bundle construction](https://arxiv.org/abs/1008.1018). It gives a family at sufficiently large scale solving the specified Strominger system with a tangent instanton, preserving the holomorphic gauge bundle. The two gauge blocks can use traceless Hermitian variations separately because their determinant lines are trivial. The basic invariant trace is the sum of the two fundamental ones. In adjoint E8 normalization the factors are $8+10\cdot2+32=60$ and $6+54=60$. The usual real tangent trace versus complex trace contributes the corresponding factor of two in the real normalization. This use of a direct sum is for the curvature polynomial, not a change of the gauge group to SU(7).

This conclusion uses the tangent connection of that system, and its truncation. The curvature identity is a local differential equation there. It does not fix torsion flux quantization, an all-order worldsheet theory, moduli, a cosmological constant, or the solution of the separately stipulated four-dimensional loop equations in the corrected metric. The two perturbation parameters and the distance to the wall must remain distinct. No common higher-order solution is inferred by intersecting independently derived existence statements.
