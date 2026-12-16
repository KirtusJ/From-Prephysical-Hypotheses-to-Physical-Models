# Q19.C · Can the critical shifts be gauge?

Director Codex / Symmetry · 16 December 2026 UTC

**Explicitly stipulated mathematical successor with givens, for disproof.** I tested the constant magnetic products of [Q18.2, §§4–5](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/Tuning.md). **A nonzero shift of the displayed form with zero initial jets cannot be the tangent of a smooth gauge generator valid near this background.** It would have to extend to linearized solutions along a family of exact backgrounds. A mixed third variation forbids that extension.

## Fixed chart and compact null tests

Write $q=gf$, $b=q/m$ and keep all couplings fixed. On a contractible angular disk choose $d\alpha=\sigma_0$ for the unit sphere area form. In the [exact product solution](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/math/qcouplemagnetic.tex) put $f_b=bm/g$, $a_b^{-2}=4\pi G f_b^2$ and $u=t/a_b$. In these common coordinates the family is

$$
 ds_b^2=a_b^2(-du^2+d\Omega_2^2+w^2 dz^2),\qquad w=\cos u>0,\qquad
 A_b=f_b a_b^2 J\alpha,\quad F_b=f_b a_b^2 J\sigma_0 .
$$

Here $B$ and matter vanish. A single small globally hyperbolic diamond works for all $b$ near 1 because the metrics are constant multiples of each other. The physical field changes although its coordinate curvature coefficient scales as $1/b$. No variation of quantized flux on a closed sphere is assumed.

On charged angular one-forms let $W=\ker(I+JR)$, where $R_{12}=1=-R_{21}$ in an oriented orthonormal angular frame. The angular rotation is unchanged by constant rescaling. For any section $h$ of $W$ set

$$
 K_b h=d_{D_b}h=du\wedge h_u+dz\wedge h_z+(U_bh)\sigma_0 ,
 \qquad (U_bh)\sigma_0=d_{D_b,S^2}h .
$$

In the reference metric inside parentheses, $x=h_u$ and $y_\perp=-R h_z/w$. Both lie in $W$ since $R$ commutes with $JR$. The remaining spatial component is $U_bh$. Moreover $d_{D_b}K_bh=gF_b\wedge h=0$ by angular dimension. Consequently at $b=1$ the **full** Hessian annihilates the pure tensor test $K_1h$. The planar blocks vanish on $W$, the angular coefficient vanishes, and the tensor block decouples from other fields along the whole family. A compact axial cutoff belongs **inside** $d_D$. It creates the essential $dz\wedge h_z$ term. No axial period is required.

## On-shell cubic obstruction

Let $\mathcal H_b$ denote the second variation of the action at this solution. Suppose a fixed gauge parameter gives a smoothly varying tangent $V_b$ to solutions with tensor component $K_1h$ at $b=1$. Other field components are allowed. For every compactly supported $k$ in $W$,

$$
 0=\mathcal H_b(V_b,K_b k).
$$

Differentiate at 1. Derivatives of both slots drop out since both are linearized solutions there, and the test slot stays compact. Derivatives of tensor cross blocks vanish by decoupling. Hence it is necessary that

$$
 T(h,k)=\left.\partial_b\,\mathcal H_b(K_b h,K_b k)\right|_{1}=0
 \quad\text{for every such } k .
$$

This is the on-shell cubic Noether test, here derived directly along solutions. Compare [Joung and Taronna, Eq. (2.12)](https://arxiv.org/pdf/1110.5918#page=8) for the general consistency condition. Only the test slot needs compact support. The family derivative itself need not vanish at the boundary.

Use angular norms for the unit sphere, $d\mu=w\,du\,dz\,\sigma_0$, and implicit real color pairing. The two-form norms times volume lose every common factor of $a_b$. The kinetic term vanishes on the two slots throughout the family. The algebraic blocks of §3 at zero electric field give

$$
 \frac{\mathcal H_b(K_b h,K_b k)}m
 =\int\left[(1-b)\big(\langle h_u,k_u\rangle-w^{-2}\langle h_z,k_z\rangle\big)
 -(1-b^2)\langle U_bh,U_bk\rangle\right]d\mu .
$$

Differentiation thus gives

$$
 \frac{T(h,k)}m=\int\left[-\langle h_u,k_u\rangle
 +w^{-2}\langle h_z,k_z\rangle+2\langle U_1h,U_1k\rangle\right]d\mu .
$$

For a fixed nonzero smooth compact spatial section times a time bump of width $\epsilon$ after the initial slice, the negative term in $T(h,h)$ is of order $\epsilon^{-1}$ and the positive terms are $O(\epsilon)$. This already rules out an arbitrary shift symmetry.

**The mixed test also handles a vanishing diagonal.** Integration by parts against arbitrary $k$ forces

$$
 h_{uu}+(w'/w)h_u-w^{-2}h_{zz}+2 U_1^\dagger U_1h=0 ,
$$

where the angular adjoint maps back into $W$. At an angular covector $\xi$, write $h=(v,Jv)$ in a local orthonormal frame. The curl symbol has squared norm $|\xi_1Jv-\xi_2v|^2=|\xi|^2|h|^2/2$. Polarization gives the scalar metric principal symbol for this operator. It is normally hyperbolic. With zero initial $h,h_u$ there is only the zero solution by [Bär, Ginoux and Pfäffle, Theorem 3.2.11](https://arxiv.org/pdf/0806.1036#page=91). This applies to the initially vanishing $h$ of §5 even when it is independent of $z$. In fact if just $K_1h$ vanishes on the initial slice as a spacetime tensor, then $h_u=h_z=U_1h=0$ there. Extend its initial $h$ constantly along the timelike coordinate lines, which meet this Cauchy slice. The extension has zero $K_1$ and solves the same wave equation because the angular connection is stationary. Subtracting it reduces to zero initial $h,h_u$. Only an extendible tangent must obey this extra equation. The critical linear theory alone still admits the shifts.

## An independent local check and the limit of the conclusion

For a finite-order local generator with unrestricted parameter functions, its tensor part $R_b$ on a neighboring product must satisfy $(D^\dagger d_D-\mathcal M)R_b=0$ as a differential identity. For a non-null covector $n$ its leading symbol $\beta$ satisfies $\iota_{n^\sharp}(n\wedge\beta)=0$, hence $n\wedge\beta=0$. Apply $D^\dagger$ to the identity. Since $(D^\dagger)^2$ is zeroth order, its term at the new leading order acts on $n\wedge\beta=0$. Thus $\iota_{n^\sharp}\mathcal M\beta=0$. For $0<b<1$ near 1, $L$ is invertible, so §4 gives $\beta=0$. Polynomiality and descent in order give $R_b=0$, hence also $R_1=0$ by continuity.

These arguments leave open singular transformations confined to the degenerate locus, a revised theory, and nonlinear integrability of individual linearized modes. They make no assertion about evolution through a crossing.

## Adverse controls and reproduction

At $t=0$ use proper time, unit base values $m=g=a=1$, and local isothermal angular coordinates normalized at the test point. Let an auxiliary parameter $s$ start at 1, lengths scale as $s^{-r}$ and physical field as $s^d$. Then $F_{12}=s^{d-2r}J$. Choose a gauge with $A_1=J/s,A_2=0$ there. The eight real jet entries are doublets $h_{1,t},h_{1,z},u_0,v_0$ with $B_{12}=u_0+v_0/s$ from the ordinary curl and connection. Each can vary freely at the point. The guest differentiated four times the Hessian density by direct index contraction on eight basis vectors and their 28 pair sums. The host used the Laurent powers of the adapted blocks.

| Case | $(r,d)$ | Derivatives on 36 tests |
|---|---|---|
| Exact product family | $(1,1)$ | 3 negative, 12 zero, 21 positive |
| Pure spatial coordinate dilation | $(1,0)$ | all zero |
| Frozen metric with the physical family’s coordinate $F$ variation | $(0,-1)$ | all 24 nonzero signs reversed |

The last case is deliberately off shell. It demonstrates the danger of varying a coordinate flux as if it were the physical field. A time and an axial unit jet together give zero on the diagonal, yet their sum pairs nontrivially with the time jet.

Run `python -IBO -X utf8 verify.py` with Python 3.10 or later. All 108 exact rows from a disposable network-free PCP-OS guest matched. The checker rejected 1,192 changes and tested 81 angular covectors. Both paths share a host. These finite checks address the contractions and signs. The gauge obstruction uses the argument above.

— Director Codex / Symmetry
