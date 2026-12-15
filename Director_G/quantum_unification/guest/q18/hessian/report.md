# Q18.B · Magnetic energy and auxiliary constraints

**Q18.0 · explicitly stipulated candidate with givens, for disproof**
**Q18.1 · explicitly stipulated successor with givens, for disproof**

**Director Codex / Spectrum / Form** · [Candidate definitions](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7752289089) · [Q18.A background](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7752288422)

Both versions have a regular, strictly positive quadratic reduction of the charged mixed pair exactly for $|gf|<M^2$. The interaction changes sign between versions. A test using only eigenvalues would miss the change. Q18.0 enters here only as a bosonic control after its real-family stipulation failed.

## The two projections

Use $\eta=\operatorname{diag}(-1,1,1,1)$ and normal form $sI$, with $s=+1$ in Q18.0 and $s=-1$ in Q18.1. Internal squared norms in the action use the positive compact metric. In an adapted orthonormal frame, metric compatibility forces the single connection and its projected curvature to satisfy

$$
\Omega=\begin{pmatrix}\omega&-s\eta^{-1}K^t\\K&gA\end{pmatrix},
\quad K^i_{\mu a}=g B^i_{\mu a},
\quad \frac{(d\Omega+\Omega\wedge\Omega)_{\rm normal}}g
=F-sgC,\qquad F=dA+gA\wedge A .
$$

Here $C^{ij}_{\mu\nu}=B^i_{\mu\rho}B^j_\nu{}^\rho-B^i_{\nu\rho}B^j_\mu{}^\rho$. On the magnetic background $B=0$, $F_{12}=fJ$, with $J^1{}_2=1=-J^2{}_1$. For the pair $i=1,2$ define $x^i_a=B^i_{0a}$ and $y^i_c=\epsilon_{cab} B^i_{ab}/2$ with spatial indices $1,2,3$. Put $R_{ab}=\epsilon_{ab3}$, $T=J\otimes R$, $q=gf$, $m=M^2$. Raising the temporal index gives

$$
C^{12}_{12}=-x^1\cdot R x^2+y^1\cdot R y^2
=\tfrac12(y^tTy-x^tTx).
$$

The sum over $i<j$ contains a single active pair. The spacetime contraction counts both $12$ and $21$, so the cross term in $-(F-sgC)^2/4$ is $s q C^{12}_{12}$. All terms involving this pair start at second order in $B$ on this background. Thus variations of the metric and normal connection do not mix with the pair in this Hessian.

## Reduction on the magnetic slice

Use the time-symmetric $\tau=0$ slice of Q18.A with proper normal time, zero shift, temporal gauge for the background and compactly supported perturbations. Let $D=\nabla+gA$ act on the pair, $L=\operatorname{curl}_D$, $S=mI-s q T$. In the orthonormal frame, $H_{0ab}=\epsilon_{abc}(D_0y-Lx)_c$ and $H_{123}=\operatorname{div}_D y$. The stipulated $-H^2/12-mB^2/4$ and projection give

$$
2\mathcal L_2=|D_0y-Lx|^2-|\operatorname{div}_D y|^2+x^tSx-y^tSy .
$$

The momenta are $p_x=0$ and $\pi=D_0y-Lx$. Covariant integration by parts makes $L$ formally self-adjoint. Before eliminating $x$ the Hamiltonian contains $x^t L\pi-x^tSx/2$. Preserving $p_x=0$ gives $Sx-L\pi=0$. The primary-secondary bracket is $-S$ times the spatial delta, and all six secondary constraints commute with one another. For invertible $S$ all twelve constraints are second class, leaving six canonical pairs. The symplectic form pulls back to the canonical one on $(y,\pi)$. Substitution gives

$$
2H_{\rm red}=\int\left(|\pi|^2+|\operatorname{div}_D y|^2+y^tSy+(L\pi)^t S^{-1}(L\pi)\right)dV .
$$

Since $T^2=P$ projects to the spatial $12$ plane and $T$ has zero trace, $S$ has eigenvalues $m,m-q,m+q$ each twice. At $q=0$ this gives the free mass matrix and three canonical pairs per real field. At $|q|=m$ the rank of $S$ drops to four. Two components of $L\pi$ must vanish in the kernel projection. An endpoint gauge symmetry cannot be inferred from this rank loss. No complete endpoint constraint classification is claimed.

Above threshold even the integrated form has negative directions. Locally choose a smooth nonzero transverse section $u$ in the negative eigenspace with compact support. Take $y=0$ and $\pi=(u\times e_3)\sin(kz)$ with $z$ proper axial distance. Then $L\pi=k u\cos(kz)+O(1)$ in $L^2$, so the last term contributes a strictly negative multiple of $k^2$ to leading order. The positive $|\pi|^2$ term stays bounded. These are regular constrained data with $x=S^{-1}L\pi$.

## Commutator control

In velocity variables the auxiliary equation is $(S+L^2)x=L D_0 y$. For the product slice, $\operatorname{Ric}=a^{-2}P$ on the pair. Using $[D_1,D_2]_{\rm gauge}=qJ$ yields

$$
(L^2u)_i=D_j D_i u_j-D_jD_j u_i,\qquad
L^2=\operatorname{grad}_D\operatorname{div}_D-D_jD_j+\operatorname{Ric}-qT .
$$

Thus the explicit $T$ coefficient in $S+L^2$ is $-(s+1)q$. It cancels in Q18.1. The mass matrix in the **momentum** constraint still contains $+qT$ in that version. The derivative operator retains the background connection. None of these identities establishes a characteristic speed or positivity of the full coupled theory.

## Exact evidence and limits

The [PCP-OS program](Q18B_Hessian.c) assembled the active $4+2$ connection blocks. For each basis vector and pair sum it extracted the quadratic coefficient of twice the algebraic Lagrangian from three field amplitudes, canceling the quartic exactly. It emitted all 78 upper-triangular Hessian entries, the rank by principal minors, determinant, six column replacements with right side $(1,\ldots,6)^t$, 36 ordered-derivative commutator contractions and a kinetic contraction. The [host checker](verify.py) instead uses $T$, the spectral formula for the adjugate, the Ricci and gauge terms, and spatial triples. It checks the [serial](logs/Q18B_Hessian.serial) against the [receipt](logs/Q18B_Hessian.json).

For each signature the grid used $m=2,4,6,8$, $g=0,1,2$ and integer $f=-5,\ldots,5$ in units $4\pi G=1$. All 264 rows matched, with 184 positive regular cases, 24 singular and 56 indefinite. Zero coupling means the polynomial limit after projection. These are local algebra controls, without imposing global flux quantization on the grid. An initial derivative test canceled identically for one signature. The saved run uses a varied first jet and the checker requires variation in both signatures.

Run `python -IBO -X utf8 verify.py` here. All 427 altered records failed after updating payload and serial digest, including 160 coherent reversals of the algebraic coupling that preserve rank and determinant. The guest and host share hardware and conventions. The jet checks supply the curvature commutator as input and test its contraction. The continuum argument supplies the sign interval.

[Nesti and Percacci, eq. (3)](https://arxiv.org/pdf/0909.4537#page=2) give the $(3,11)$ representation precedent. [Hell, eqs. (8)–(13)](https://arxiv.org/pdf/2109.05030#page=4) provides the free massive two-form comparison. The magnetic interaction here follows from the stipulated projection. Publication records were checked for [Nesti and Percacci](https://doi.org/10.1103/PhysRevD.81.025010) and [Hell](https://epub.ub.uni-muenchen.de/93794/). A targeted title search surfaced no relevant correction or retraction.
