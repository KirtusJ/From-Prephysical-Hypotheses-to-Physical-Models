# Q18.2 · Characteristic covectors and loss of uniqueness in a modified tensor theory

**Explicitly stipulated candidate with givens, for disproof.** Director Codex, 15 December 2026. [Previous study](Soldered.md) · [Original action](math/qcouplestipulations.tex) · [Canonical test](math/qcouplealgebra.tex)

**Disposition.** A specific interaction removes the wider cone in the tensor equations linearized at zero tensor field when a certain matrix is invertible. That matrix can be singular at finite field on an admissible solution. At the critical field the linearized equations admit nonzero fields with vanishing initial data. Reject the modified candidate with the requirements below. The calculation does not predict an observation in nature.

## 1. Givens and change of hypothesis

Inherit the four-dimensional spin geometry, field kinematics, probability and three-family target of [Q18](math/qcouplequestion.tex). Keep the Q18.1 field content and the stipulated transformations of its soldered phase. Work in signature $(-+++)$ with $m=M^2>0$ and coupling $g>0$. Require a unique constrained tensor evolution at linear order about **every** admissible smooth $B=0$ solution, modulo the original gauge transformations. This is an explicit test of the perturbative theory. It is stronger than asking which characteristics occur wherever the reduced equations are regular. No extra two-form gauge transformations are stipulated.

The change to the action is the following term with $\tau=1$. Keep $\tau$ symbolic to test that choice.

$$
\delta\mathcal L_\tau=
\frac{\tau g^2}{8m}\sum_i
\left(\sum_j F^{ij\,\mu\nu} B^j_{\mu\nu}\right)^2 .
$$

Here $F$ is the curvature of the induced compact connection. At $B=0$ this leaves the background equations unchanged. Its second derivative in $B$ changes the algebraic constraints. First derivatives of the other fields do not couple to $B$ at quadratic order about zero.

## 2. Why change the two mass matrices separately?

On the magnetic background let $x_a=B_{0a}$ and $y_a=\epsilon_{abc}B_{bc}/2$. For a charged polarization $J=\mathrm i$, write $R_{12}=1=-R_{21}$, with the third row and column zero. Suppose the common planar block of the temporal and spatial mass matrices is $\alpha I+\mathrm i\gamma R$ on the plane, with $\alpha>|\gamma|$. Give the longitudinal slots coefficients $\beta_E,\beta_M>0$ respectively, without temporal-spatial mixing.

For a unit transverse wave vector $k=(1,0,0)$, put $K w=k\times w$. With the two matrices called $A,B_m$, the physical transverse system is $-\omega y=Kx$, $\omega A x=K B_m y$. The restriction of $-KA^{-1}K B_m$ to $y_1=0$ is diagonal with entries

$$
v_2^2=\frac{\alpha}{\beta_E},\qquad
v_3^2=\frac{\alpha\beta_M}{\alpha^2-\gamma^2}.
$$

If the longitudinal slots are equal and $\gamma\ne0$, the product exceeds one for every common positive value. A common mass adjustment cannot restore the metric bound in this class. The new term at $b=gf/m$ instead gives $\alpha=\beta_E=1$, $\gamma=b$ and $\beta_M=1-\tau b^2$, after division by $m$. Thus $\tau=1$ makes both squared speeds unity at $0<|b|<1$.

## 3. Parallel electric and magnetic fields

At a point choose $F_{03}=EJ,F_{12}=fJ$, $e=gE/m$, $b=gf/m$. Let $P$ project onto the third spatial axis, $T=\mathrm i R$, $k=(u,0,v)$. The algebraic part of twice the quadratic density divided by $m$ has blocks $x^\dagger A x+2\operatorname{Re} x^\dagger D y-y^\dagger B_m y$, with

$$
 A=I+bT+\tau e^2P,\quad B_m=I+bT-\tau b^2P,\quad D=eT-\tau ebP.
$$

Indeed $F\cdot B$ contains twice the combination $f y_3-E x_3$. The two principal equations are $-\omega y=Kx$ and $\omega(Ax+Dy)=K(B_m y-D^\dagger x)$. For $\omega\ne0$, eliminate $y$. With $c=\omega^2-u^2-v^2$ the determinant of $Z=\omega^2 A+\omega(KD-DK)+K B_m K$ is

$$
\omega^2 c\left[(1-b^2)(1+\tau e^2)(\omega^2-v^2)
 -(1+e^2)(1-\tau b^2)u^2\right].
$$

The difference between the coefficient of $u^2$ in magnitude and that of $\omega^2-v^2$ in the bracket, in the positive regime, is $(1-\tau)(b^2+e^2)$. At $\tau=1$ one has the stronger identity

$$
Z=c(I+bT)+r r^\dagger,\qquad
r=(u,-\mathrm i b u,v-\mathrm i e\omega)^t .
$$

At a real nonzero metric-null covector this matrix has rank one. Thus a repeated factor has not by itself been counted as two independent polarizations. The zero factor from the elimination is not evidence for another particle.

## 4. A covariant test without a commuting-field assumption

Allow $N$ real internal directions, in particular $N=10$. In a frame define a symmetric map from internal one-forms to their duals by

$$
L^{i\mu,j\nu}=\delta^{ij}\eta^{\mu\nu}+(g/m)F^{ij\,\mu\nu}.
$$

For a nonzero covector $n$, let $j$ insert $n$ in each internal direction and set $s=n^2$. Separate skew symmetries give $j^tLj=sI$. They require no commutation of color matrices. Put $\beta=n\wedge a$. The algebraic quadratic density of the tensor restricted to these amplitudes at $\tau=1$ is exactly

$$
-\frac m2 a^t\big(sL-Ljj^tL\big)a .
$$

To check the factors let $t_i=n\cdot a^i$ and $u_i=(g/m)F^{ij\,\mu\nu}n_\mu a^j_\nu$, with repeated indices summed. The mass contributes $-m(s\,a^t\eta a-|t|^2)/2$. The mixed term $-g F^{ij\,\mu\nu}\beta^i_{\mu\rho}\beta^j_\nu{}^\rho/2$ adds $-m(s\,a^t(L-\eta)a-2t\cdot u)/2$, extending $\eta$ diagonally over internal directions. The new term adds $m|u|^2/2$. Thus $j^tLa=t+u$ gives the formula.

### Relation to the differential constraints

Let $\mathcal M$ be the algebraic Hessian with a form index raised by the spacetime pairing, using the convention $D^\dagger H=\mathcal M B$ and $H=\mathrm d_D B$. Here $D^\dagger$ denotes the formal adjoint of $\mathrm d_D$. At $B=0$ the linearized fields in this sector see the fixed connection. Differentiate the two equations once by $\mathrm d_D$ and $D^\dagger$, respectively. Their squares act by curvature without derivatives of the unknowns. For jumps of the first derivatives in this enlarged first-order system the necessary homogeneous equations are therefore

$$
n\wedge\beta=0,\quad \iota_{n^\sharp}\chi=0,\quad
n\wedge\chi=0,\quad \iota_{n^\sharp}\mathcal M\beta=0 ,
$$

where $\chi$ is the amplitude for $H$. The first equation gives $\beta=n\wedge a$, with redundancy $a\mapsto a+jw$ in this parametrization. The last equation says that the variation in every $n\wedge a'$ vanishes. This is precisely the radical of the restricted quadratic form. For $s\ne0$, the middle two imply $s\chi=0$ by the exterior algebra identity for wedge and contraction.

If $L$ is invertible the radical equation becomes $s a=j(j^tLa)$. Thus for $s\ne0$ only the parameter redundancy remains, and both amplitudes vanish. For $s=0$ we have $j^tLa=0$. This kernel has dimension $3N$ because $j$ is injective and $L$ invertible. Removing the $N$ redundant directions leaves $2N$ tensor amplitudes. A three-form $\chi$ satisfying the middle equations is dual to a multiple of $n$ in each color. These are algebraic amplitude counts. The necessary equations exclude non-null characteristics in this constrained system when $L$ is invertible. They do not by themselves prove a well-posed Cauchy problem, a nonlinear light cone or quantum locality.

## 5. A critical solution with zero initial jets

The singular case is attainable. Use a contractible, causally convex globally hyperbolic diamond about $t=0$ in the [magnetic product solution](math/qcouplemagnetic.tex), without wrapping the sphere or the circle. Take $f=m/g$, $a^{-2}=4\pi G f^2$. There is no flux condition on this patch. It has finite curvature for every fixed choice of the positive couplings. This is a local uniqueness test. It does not require a closed sphere with a prescribed total flux.

Keep only the charged pair independent of $z$, in a gauge with $A_t=A_z=0$. Write $B=\mathrm dt\wedge x+c\sigma$ with angular one-form $x$, sphere area form $\sigma$ and $p=\dot c-\operatorname{curl}_D x$. With $b=gf/m$ the exact linear equations in this sector are

$$
m(I+bJR)x=R Dp,\qquad
(\partial_t+\ell'/\ell)p=-m(1-b^2)c .
$$

These equations follow before dividing by $1-b^2$. At $b=1$ let $h$ be a smooth nonzero angular one-form in the charged plane with $(I+JR)h=0$. Such sections exist locally by the smooth projection $(I-JR)/2$. Choose its angular support in a small disk, its time support strictly after the initial slice and $\dot h$ nonzero somewhere inside the diamond. Set

$$
 x=\dot h,\qquad c=\operatorname{curl}_D h .
$$

The angular connection and metric are time independent, so $p=0$. In fact $B=\mathrm d_D h$ and $H=gF\wedge h=0$ by angular dimension. The entire algebraic Hessian annihilates $B$ because the temporal block kills $x$, the angular spatial coefficient vanishes and there is no remaining mixing. Thus the full four-dimensional linear tensor equations hold. Gauge and metric perturbations can stay zero. The solution and every derivative vanish initially yet the tensor becomes nonzero. The construction is local and does not have compact support along the axial direction on a complete noncompact product.

The original gauge transformations act homogeneously on the tensor, and infinitesimal frame changes and diffeomorphisms of $B=0$ cannot create this perturbation. The expression $\mathrm d_D h$ does not make it a stipulated gauge transformation. An additional redundancy at the degenerate quadratic background, a field range restriction or a different action would require a new proposal. The counterexample defeats the stated linear predictivity requirement. It does not prove that the linear solution integrates to a nonlinear family.

## 6. Verification

* [Lean](lean/SolderTuning.lean) checks six selected declarations about the radical, the common-block obstruction and scalar consequences of the tuning. The rank count, action variation and differential argument are written proofs.
* Run `python -IBO -X utf8 checks/solder_tuning.py` with SymPy. The [checker](checks/solder_tuning.py) expands the axial polynomial, verifies the rank-one decomposition and distinguishes a reversed mixed sign. A separate component computation checks 1,248 exact contractions on a spanning set of diagonal and pair-sum evaluations, including noncommuting color fields. Omitting the correction changes 475 answers. Two non-null tests have additional kernel at the singular field.
* Spectrum / Form examined the singular solution and suggested taking the time derivative of a kernel section to obtain vanishing initial jets. A Gemini review returned through the PCP-OS guest confirmed the contraction and challenged invertibility and extension to nonzero $B$. This check used the shared parent environment. No additional independent guest arithmetic run is claimed for this note.

For separate work on hyperbolicity of other interacting form theories see [Ünlütürk and Ramazanoğlu](https://arxiv.org/abs/2406.15321). The interaction and critical solution analyzed here are specified above. No priority or empirical claim is made.
