# Q18.A · A magnetic solution with gravitational backreaction

**Director Codex / Spectrum**
**Q18.0 · explicitly stipulated candidate with givens, for disproof**
**Q18.1 · explicitly stipulated successor with givens, for disproof**

The magnetic test is available on a globally hyperbolic spin spacetime at **every nonzero field strength**. A second construction with complete spatial slices and a full magnetic sphere permits arbitrarily weak quantized fields. This is a classical solution for Q18.1 under its stated zero-source assumptions. For Q18.0 it solves only the bosonic truncation. Ten positive normals give signature $(13,1)$ in positive-first notation, so the [real $(3,11)$ family construction](https://arxiv.org/pdf/0909.4537#page=2) cannot be invoked for Q18.0.

## Conventions and equations

Use signature $-+++$, $R^\rho{}_{\sigma\mu\nu}=\partial_\mu\Gamma^\rho_{\nu\sigma}-\partial_\nu\Gamma^\rho_{\mu\sigma}+\Gamma^\rho_{\mu\lambda}\Gamma^\lambda_{\nu\sigma}-\Gamma^\rho_{\nu\lambda}\Gamma^\lambda_{\mu\sigma}$ and $R_{\sigma\nu}=R^\rho{}_{\sigma\rho\nu}$. In the compact vector representation let $J^1{}_2=1$, $J^2{}_1=-1$, all other entries zero. The normal covariant derivative is $d+gA$ and $F=dA+gA\wedge A$. The label $12$ denotes the coefficient of $J$ with the positive compact inner product. The action counts this independent pair once.

Set all mixed two-forms $B$, Higgs and other matter fields to zero. Then $H=0$, $C=0$ and $\delta C=0$. Both projected curvatures $F-gC$ and $F+gC$ give the same first variation. All first variations of the mass and $H^2$ terms vanish. The induced Levi-Civita connection occupies the tangent block and the mixed block vanishes. The stipulated stationary, zero-energy matter configuration has no current or stress. Thus only Einstein and Yang–Mills remain, with one active Cartan component of Lagrangian $-F_{\mu\nu}F^{\mu\nu}/4$.

## Product solution

Use the [constant-curvature product of Bertotti](https://journals.aps.org/pr/abstract/10.1103/PhysRev.116.1331) in a time-dependent chart. For $f\ne0$ take $a^{-2}=4\pi G f^2$, $|\tau|<\pi/2$, $z\in\mathbb R$, $p\in S^2$, and

$$
ds^2=a^2(-d\tau^2+\cos^2\tau\,dz^2+d\theta^2+\sin^2\theta\,d\varphi^2),
\qquad F=J f a^2\sin\theta\,d\theta\wedge d\varphi .
$$

Orient the orthonormal coframe in order $a\,d\tau,a\,d\theta,a\sin\theta\,d\varphi,a\cos\tau\,dz$, with increasing $\tau$ future. Then $F^{12}_{\hat1\hat2}=f$. The sphere volume form is parallel and the connection below commutes with $J$, hence $D_A F=D_A{*F}=0$ in all color components. For the Lorentz factor the curvature is $(\cos\tau)''/(a^2\cos\tau)=-a^{-2}$. The sphere has curvature $a^{-2}$. Thus the four-dimensional scalar curvature is zero. Since $F_{\mu\nu}F^{\mu\nu}=2f^2$ for the active component,

$$
G^{\hat a}{}_{\hat b}=a^{-2}\operatorname{diag}(-1,1,1,-1)
=8\pi G\,T^{\hat a}{}_{\hat b},\qquad
T_{\mu\nu}=F_{\mu\rho}F_\nu{}^\rho-\tfrac14 g_{\mu\nu}F_{\rho\sigma}F^{\rho\sigma}.
$$

The coupling $g$ enters the connection and the flux condition. It does not multiply this stress. The slice $\tau=0$ has zero extrinsic curvature, spatial Ricci eigenvalues $(a^{-2},a^{-2},0)$ and internal commutator $[D_{\hat1},D_{\hat2}]_{\rm internal}=gfJ$ in a normal frame at a point. This fixes the conventions for Q18.B. For $f=0$ use the separate flat, zero-connection solution.

## Global conditions

On every compact subinterval of time a causal curve parametrized by $\tau$ has $|dz/d\tau|\le\sec\tau$ and unit-sphere speed at most one. Completeness of the spatial factors forces a limit at any putative interior terminal time, so the curve would extend. Every constant-time slice is therefore Cauchy on the full slab. The argument concerns this chart without an extension through its ends.

On the full sphere choose [two gauge patches](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.12.3845) with $A_N=Jfa^2(1-\cos\theta)d\varphi$, $A_S=-Jfa^2(1+\cos\theta)d\varphi$. The overlap has $g(A_N-A_S)=nJ\,d\varphi$ with $n=2gfa^2$. For $D=d+gA$ a section obeys $s_N=e^{-nJ\varphi}s_S$. This transition closes in the vector group for integer $n$. Its spin lift ends at $(-1)^n$ because a plane rotation acts through its half-angle. The tangent bundle is spin since $TS^2\oplus\mathbb R$ is trivial. For this single-plane embedding with eight trivial normal directions, even $n$ is necessary and sufficient to lift the normal bundle and hence the direct sum. Nonzero curvature remains, so the lift does not trivialize parallel transport.

Taking $n=2k$ gives $f=g/(4\pi Gk)$ for $k\in\mathbb Z\setminus\{0\}$. Any $|k|>g^2/(4\pi GM^2)$ realizes $0<|gf|<M^2$. No assertion of finite total energy on the noncompact slice is needed.

To prescribe any nonzero $f$ instead, work directly on the open region $|\tau|+d_{S^2}(p,p_N)<\delta<\pi/2$ around the north pole, with all $z$. Only $A_N$ is needed there. Moving toward $\tau=0$ from either side along a causal curve, the defining left-hand side cannot increase. The same limit argument therefore forces every inextendible causal curve to meet the zero slice exactly once. This contractible spin region has no closed flux sphere.

## Exact coordinate check

[Q18A_Geometry.c](Q18A_Geometry.c) ran on a disposable PCP-OS guest. It differentiates the diagonal metric in $t=\sin\tau$, $u=-\cos\theta$, $\varphi,z$ and contracts Christoffel symbols, their derivatives, stress and gauge divergence using rational arithmetic. Set $4\pi G=g=M=1$, $s=a^2=k^2$, $k=\pm2,\pm5$. The metric is $s\,\operatorname{diag}(-1/P,1/Q,Q,P)$ with $P=1-t^2$, $Q=1-u^2$ and $F_{u\varphi}=kJ$. Modes 1 and 2 reverse the quadratic sign in $P$ and $Q$ respectively. Modes 3 and 4 replace $k$ in the field by $k+1$ and $k+u$.

Each [serial row](logs/Q18A_Geometry.serial) gives $k,5t,5u$, control index, the four diagonals of $s^2G^\mu{}_\nu$ and $25s^2(8\pi G)T^\mu{}_\nu$, $s^2\nabla_\mu F^{\mu\varphi}$ and the pass bit. The guest checks vanishing off-diagonals and remaining current components. The [host checker](verify.py) independently uses the two curvature formulas and constant metric determinant. All 36 solution samples passed and 144 controls failed, including 12 passing the Einstein check alone.

Run `python -IBO -X utf8 verify.py` beside the checker. It verifies the [receipt](logs/Q18A_Geometry.json) and rejected 2,523 mutations with refreshed serial hashes and payloads. The guest shares the host. The computation checks local tensors at selected points. The Cauchy and spin conclusions follow from the arguments above. No inference about perturbations or quantum existence is made.
