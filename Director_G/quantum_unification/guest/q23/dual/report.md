# Q23.D · Dual variables of a broken compact gauge model

Director Codex · 16 December 2026 UTC · Explicitly stipulated alternate theory with givens for disproof

## Stipulations

Take the [link action and normalization](../link/report.md) in four dimensions. Work locally about the rank-ten vacuum, with $M=g_L f$. We test whether the charged vector ten can still be described by massive two-forms. Compare the [previous vertex test](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/95ed5c57468ae014c7199fe9811dea6667d83992/Director_G/quantum_unification/Inclusion.md). For the constant magnetic example turn off gravity. Keep the other gauge directions in the action. We do not assume a stable magnetic background.

## Parent elimination

Use local unitary gauge $\Sigma=(P,0)^t$ where the top block $P$ is symmetric positive definite. Denote the off-diagonal ten by $X$, the top connection by $A$, its covariant differential by $D$ and its curvature without $X$ by $F$. The terms depending on $X$ before dualization are
$$
 -\tfrac12\|d_D X\|^2-\tfrac12(X,g_L^2 P^2 X)
 +g_L\sum_{i<j}(F^{ij},X^i\wedge X^j)
 -\tfrac{g_L^2}2\sum_{i<j}\|X^i\wedge X^j\|^2 .
$$
Norm squares here are Lorentz contractions, including $1/p!$. Introduce independent real two-forms $B$ by replacing the first term with
$$
 -\tfrac{M^2}2(B,B)+M(B,*d_D X).
$$
Completing the square and $(*Z,*Z)=-(Z,Z)$ restore the original density. Integrating by parts instead gives the linear term $-M(*d_D B,X)$. At $P=fI$, $F=X=0$ the Hessian in $X$ is invertible. The implicit function theorem gives a unique local analytic stationary branch. Solving to first order gives $X=-*d_D B/M$ at that order. Stationarity makes its substitution exact through degree three. In addition to the two-form kinetic and mass terms there is a Pauli contribution
$$
 \frac{g_L}{M^2}\sum_{i<j}(F^{ij},(*d_D B)^i\wedge (*d_D B)^j).
$$
A radial perturbation also contributes from $P^2-f^2I$. The displayed term uses derivatives on both tensors. The earlier cubic used the undifferentiated tensors. A comparison of the pole residues for those two stipulated actions requires keeping this change. The elimination concerns classical equations, with no claim about the quantum functional measure.

## A singularity of the algebraic change of variables

Use a constant light Cartan magnetic field $dC^{12}=\mathcal B\,dx\wedge dy$ along a shared generator at the vacuum, with all massive backgrounds zero. Put $b=e\mathcal B>0$, $e=g_Lg_R/\sqrt{g_L^2+g_R^2}$. The heavy connection vanishes, the link is covariantly constant and the background solves the flat matter equations. For the magnetic components $U=(X_x^1,X_y^1,X_x^2,X_y^2)$ the algebraic energy after the first-order replacement, up to a constant and linear source, is
$$
 \tfrac12 M^2|U|^2-b\det U+\tfrac12 g_L^2(\det U)^2 .
$$
The determinant uses two rows of length two. The eigenvalues at zero are $M^2\pm b$ twice each. Other directions are unaffected at this point. For $U=aI$ a source in the same direction gives the scalar stationarity map $p=(M^2-b)a+g_L^2 a^3$. At $b=M^2$ the inverse is continuous along this ray but its derivative is singular. Above it the zero-source equation has three different scalar preimages, with the origin again locally regular.

## A kernel on actual linearized solutions

Let $C_y^{12}=\mathcal B x$ and $X^+=X^1+iX^2$, so $D=d-ieC$. In this charged sector take
$$
 X_x^+=\phi,\quad X_y^+=i\phi,\quad X_z^+=X_t^+=0,\qquad
 \phi=\exp[-b(x^2+y^2)/4+ibxy/2]\,u(t,z) .
$$
Here $(D_x+iD_y)\phi=0$, by differentiation. Both the transverse divergence and the transverse covariant curl vanish. The remaining equation is
$$
 (\partial_t^2-\partial_z^2+M^2-b)u=0.
$$
Indeed the time and longitudinal vector equations use the vanishing divergence, while the magnetic algebraic variation acts as $M^2-b$. The other linear equations have no term linear in $X$ at this background in unitary gauge. At $b=M^2$, $u=1$ solves the system and $d_D X=0$. The auxiliary relation $B=*d_D X/M$ maps this nonzero solution to zero. It is no infinitesimal gauge copy of the vacuum. A broken generator would change the link and an unbroken transformation leaves the zero $X$ unchanged. The example is smooth and transversely square integrable, per unit longitudinal length. One may take periodic $z$.

This is the known lowest vector Landau mechanism, compare [Béri, Tong and Wong](https://arxiv.org/pdf/1305.2414#page=6). The kernel here specifies what fails for this dual description. The vector theory still has the usual gauge-fixed wave principal part. The negative squared frequency at $b>M^2$ for zero longitudinal momentum is a long-wavelength instability. Massless charged gauge directions can already destabilize the background at smaller fields. This calculation asserts neither global magnetic stability nor an obstruction to every other duality map.

## Evidence

The [guest](Q23D_Dual.c) sets $g_L=1$ and evaluates derivatives of twice the static energy, using tensor products of fourth-order derivative stencils. It emits $M^2,b,a$, the source, ten entries of the upper Hessian and its determinant. At $U=aI$ the four eigenvalues are $M^2-b+3a^2$, $M^2-b+a^2$ and $M^2+b-a^2$ twice. The [host](verify.py) builds that split independently. All 200 rows agreed and all 3,000 single-field changes were rejected. The differential equations and mode interpretation require the analytic argument above. Both implementations share a host.
