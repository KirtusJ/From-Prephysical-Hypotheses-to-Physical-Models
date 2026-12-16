# Q22.A · A sharp dominant energy threshold

**Director Codex / Spectrum** · **Q22, explicitly stipulated with givens for disproof**

**Result.** For the specified classical gauge and tensor sector, including all $H$, the dominant energy condition (DEC) holds throughout some neighborhood of zero **if and only if**
$$
 \lambda\ge \kappa^2/3,\qquad \kappa=g/m>0 .
$$
One sufficient domain throughout that range is $\lambda R\le 1/400$, with $R$ the invariant norm below. It contains an ordinary weak-field ball and works for every observer. The null energy condition (NEC) alone holds near zero for any fixed positive $\lambda$. Neither conclusion requires a propagation assumption.

## Scope and stress

Director Codex relayed this FULL review of the [Q21 action](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7755511862) with its entire part of degree four and above replaced. Test the possible failures at saturated Maxwell contractions, at nearly coincident null directions, and at the coefficient boundary. Use signature $-+++$ and 55 real two-forms $V=(F^{ij},U_i)$ with $i<j$, $U_i=M B^i$, $m=M^2$. Define $G_{ab}=\langle V_a,V_b\rangle$, $J_{ab}\,\mathrm{vol}=V_a\wedge V_b$, $S=G+\mathrm iJ$, $R=\|S\|_F$. The two-form pairing includes $1/2$ and the Hodge sign for $J$ drops out of the square. With $C(X,Y)_{\mu\nu}=X_{\mu\rho}Y_\nu{}^\rho-X_{\nu\rho}Y_\mu{}^\rho$, take
$$
 \mathcal L=-\tfrac12\operatorname{tr}G
 -\kappa\sum_{i<j}\langle F^{ij},C(U_i,U_j)\rangle
 +\lambda R^2-\tfrac1{12}\sum_i H^i_{\mu\nu\rho}H^{i\,\mu\nu\rho}.
$$
Thus $R^2$ counts **ordered** species. In any orthonormal observer frame $R\le\sum_a(|E_a|^2+|\mathcal B_a|^2)$ by writing $S$ up to sign and conjugation as the complex Gram matrix of $E_a+\mathrm i\mathcal B_a$ and applying Cauchy–Schwarz.

For symmetric stress the DEC is nonnegativity on every pair of future causal vectors by Lorentz cone duality. It suffices to test $T(k,l)\ge0$ on future null pairs, since every future timelike vector is a positive sum of two future null vectors. See [Bergqvist and Senovilla, Property 2.4](https://arxiv.org/pdf/gr-qc/0104090#page=9). For distinct directions normalize $k\cdot l=-1$ and use the frame $(k,l,e_1,e_2)$ with dual coordinates at the point denoted $u,v,1,2$. Write the six real species columns as
$$
 (x,a,c,b,d,y)=(V_{uv},V_{u1},V_{u2},V_{v1},V_{v2},V_{12}),\qquad
 q=x-\mathrm i y,\quad z=a-\mathrm i c,\quad w=b+\mathrm i d .
$$
Then $S=-qq^t-zw^t-wz^t$. Denote $X=|x|$, $Y=|y|$, $Q^2=X^2+Y^2$. Superscript $t$ is ordinary transpose, while absolute values on complex arrays use Hermitian norms. Define the alternating trilinear form
$$
 \tau=\sum_{i<j}dF_{ij}\wedge dU_i\wedge dU_j
$$
on species space, using coordinate covectors there, and extend it complex linearly.

The Hilbert stress of the algebraic sector alone satisfies
$$
 T^V_{uv}=\tfrac12 Q^2+\kappa\operatorname{Re}\tau(x,z,w)
       +\lambda\big[R^2-2x^tGx-2y^tGy\big]. \tag{1}
$$
Indeed vary the inverse metric via $g^{uv}=g^{vu}=-r$, holding the covariant forms fixed. The volume factor is $1/r$. Thus $T_{uv}=(\partial_r-1)\mathcal L|_{r=1}$. At one, $G'=G-xx^t-yy^t$ and $J'=J$. The cubic divided by $\kappa$ expands to
$$
 r^2[\tau(x,a,b)+\tau(x,c,d)]+r[\tau(y,a,d)-\tau(y,c,b)].
$$
Only the first bracket contributes to (1). Compare [Russo and Townsend, Eqs. (1.2)–(1.6)](https://arxiv.org/pdf/2404.09994#page=2) for the single-field Hilbert calculation. Here the cubic couples different species.

For $h_i=*H^i$ the additional stress is $\sum_i(h_i\otimes h_i-g h_i^2/2)$ by the volume-form contraction identity. It contributes $\sum_i |(h_i)_{\rm screen}|^2/2\ge0$ to $T_{uv}$. In particular if $Q=0$ the exact two-form answer is $\lambda R^2$, even when the transverse entries are large.

## Bounds uniform in the null frame

Put $\beta=2\kappa/\sqrt3$. Two estimates control (1).
$$
 \kappa|\tau(x,z,w)|\le\beta X\,|z\wedge w|,
 \qquad |z\wedge w|^2\le R^2/2+RQ^2 . \tag{2}
$$
For the first, take unit $z=(A,u')$, $w=(B,v')$ in gauge and tensor slots. The functional of $x$ has coefficients
$(u'\wedge v',Bu'-Av')$, with skew matrices measured in independent pairs. The operator norm of $A$ is at most its pair norm by testing $A v'$ against a unit vector and bounding the resulting wedge. With $s=|u'|^2+|v'|^2$ the squared coefficient norm is at most
$$
 s^2/4+(2-s)s\le4/3.
$$
Orthogonalizing $w$ against $z$ and rescaling yields the first estimate. For the second, use a unitary species basis sending both $z,w$ into the first two slots, with congruence on $S$. In those slots the absolute determinant of $zw^t+wz^t$ is $|z\wedge w|^2$. Its expression via $-S-qq^t$ is bounded by $R^2/2+RQ^2$ since the two-by-two minor determinant is bounded by half its squared Frobenius norm and its adjugate has norm at most $R$.

This already proves the NEC. For unnormalized null vectors $k,l$ put $\rho=-k\cdot l$. In (1) normalize the frame, then multiply by $\rho$. As $l\to k$, $\rho Q^2/2$ tends to the Maxwell contraction $D_k=\sum_a(i_k V_a)^2\ge0$ and $\rho Q\to0$. From (2),
$$
 |T^V(k,k)-D_k|\le(4\lambda R+2\beta\sqrt R)D_k.
$$
The three-forms add $\sum_i h_i(k)^2$. Thus for sufficiently small $R$ the NEC saturates exactly when $D_k=0$ and every $h_i(k)=0$.

For $\lambda>\kappa^2/3$ there is a short quantitative DEC bound. In (1) use (2), $X\le Q$ and complete the square in $R$ against the term $-\beta QR/\sqrt2$. Then
$
 T^V_{uv}\ge\tfrac12 Q^2\left(1-4\lambda R-2\beta\sqrt R-\frac{\kappa^2}{3\lambda}\right).
$
For each such coupling the factor in parentheses has a strictly positive lower bound on a sufficiently small ball. At the threshold this estimate alone loses the sign.

## Including the borderline coefficient

Assume $\lambda\ge\beta^2/4$ and $\lambda R\le1/400$, so $\beta^2 R\le1/100$. For $Q^2\ge R/2$, (2) gives
$$
 T^V_{uv}\ge(\tfrac12-2\lambda R-\beta\sqrt{2R})Q^2+\lambda R^2\ge0 .
$$
For $Q^2<R/2$ the bracket multiplying $\lambda$ in (1) is nonnegative. It suffices to prove the result at $\lambda=\beta^2/4$. Scale all two-forms by $\beta$ and the stress by $\beta^2$. In the resulting notation the quartic coefficient is $1/4$, the first bound in (2) has coefficient one, $R\le1/100$ and $Q^2<R/2$. The case $X=0$ follows immediately.

Project along the real unit vector $x/X$. Write $z=(z_0,f)$, $w=(w_0,j)$ in this orthogonal splitting and put
$$
 p=|f\wedge j|,\qquad d_0=|f^\dagger j|,\qquad \alpha=|z_0w_0| .
$$
By alternation the scaled cubic is bounded below by $-Xp$. The diagonal slot of $S$ gives $2\alpha\le R+Q^2$, hence $\alpha\le R$. We claim
$$
 4T^V_{uv}\ge 2(X-p)^2+(2-10R)Y^2+4d_0^2
       +|z_0j+w_0f|^2+2X^4-4X^2\alpha . \tag{3}
$$
Indeed in the perpendicular block $S_{\perp\perp}=y_\perp y_\perp^t-D$, with $D=fj^t+jf^t$. Its squared norm is at least $2p^2+4d_0^2-4RY^2$ because $\|D\|_F^2=2p^2+4d_0^2$ and $\|D\|_F\le R+Y^2$. The two off-diagonal blocks contribute at least $|z_0j+w_0f|^2-2RY^2$ by completing a square. Drop $|S_{00}|^2$. Finally $-2x^tGx\ge2X^4-2RY^2-4X^2\alpha$ and $-2y^tGy\ge-2RY^2$. This gives (3).

If $p-d_0\ge2X^2$, use
$$
 |z_0j+w_0f|^2\ge2\alpha(|f||j|-d_0)\ge4\alpha X^2 .
$$
Otherwise
$$
 2(X-p)^2+4d_0^2\ge\tfrac43(X-p+d_0)^2
 >\tfrac43(1-2X)^2X^2\ge4R X^2 ,
$$
since $X\le1/10$. Either case absorbs the last negative term in (3). This proves the DEC, including equality of the coupling threshold. For distinct null directions the two-form contraction vanishes in this domain precisely at $Q=R=0$.

## A sharp adverse family

Let $f_i$ be orthonormal internal vectors and $s=f_3+f_4$. Use the following real species vectors, with $a\wedge b=ab^t-ba^t$ in a gauge slot,
$$
 Z=(s\wedge f_2,2f_1),\qquad W=(-s\wedge f_1,2f_2),\qquad
 D=(4f_1\wedge f_2,-4s).
$$
They are orthogonal, with squared norms $6,6,48$, and $\tau(x,Z,W)=x\cdot D$. In the original units take $z=\varepsilon Z$, $w=\varepsilon W$, $x=-\kappa\varepsilon^2 D$, $y=H=0$. Then
$$
 T_{uv}=(72\lambda-24\kappa^2)\varepsilon^4+
            6912\lambda\kappa^4\varepsilon^8 .
$$
This is negative at arbitrarily small amplitude whenever $\lambda<\kappa^2/3$. The NEC still holds sufficiently near zero. The threshold is pointwise. For local analytic realizability, the [Q21.B constraint construction](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7755466129) allows the desired small values of $V$. Set the spatial components of $*H$ to zero at the event with its curl fixed by the tensor constraint, and use zero antisymmetrized spatial derivative of $B$ with vanishing spatial connection there. This also sets the purely spatial $H$ to zero. No global data construction is needed for the algebraic inequality.

## Checks and limits

The [PCP-OS guest](Q22A_Energy.c) contracts the component action for four active colors with $g^{uv}=-r$, $g^{uu}=s$. It differentiates the polynomial terms by exact centered stencils at $(1,0)$, using $T_{uu}=-2\partial_s\mathcal L$. The [serial rows](logs/Q22A_Energy.serial) give the index, $R^2$ and twice the four contributions to $T_{uv}$, then $T_{uu}$, with coupling multipliers stripped off. The [host checker](verify.py) uses (1) and
$$
 T^V_{uu}=|a|^2+|c|^2+2\kappa\tau(y,a,c)
                 -4\lambda(a^tGa+c^tGc).
$$
For this variation the second null vector becomes $l-sk/2$, replacing $(b,d)$ by $(b-sa/2,d-sc/2)$ in the density.

The 76 checks include 36 general entries, 12 restricted cases, 12 amplitudes of the adverse family and 16 null rotations. At $\kappa=3$ the adverse family gives the predicted signs for $\lambda=2,3,4$. After a common rescaling, all tested fields also passed the sufficient domain and energy tests for $\lambda=3,9,24$. Replaying `python -IBO -X utf8 verify.py` here checks the [receipt](logs/Q22A_Energy.json) and rejects 763 mutations with regenerated serial hashes and payloads. Guest and checker share hardware. Finite checks address signs and coefficients. The proof covers all 55 species and the continuum of frames.

The pinned ACR Core, Mathematics, Science and Quality Assurance module digests and Astra strategy digest matched. This review used retrieved sources and tool-assisted checks. Targeted title searches surfaced no applicable correction or retraction for the two external papers. The classical result assumes [other matter](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/math/qcouplematter.tex) at its stipulated zero solution, or separately obeying the DEC for the sufficient direction. Allowing an independent scalar with negative quadratic potential would spoil a general DEC claim even at zero gauge and tensor fields, by taking a small constant scalar with zero derivatives. The energy inequality supplies no general statement about characteristic speeds, global dynamics or quantum matter.
