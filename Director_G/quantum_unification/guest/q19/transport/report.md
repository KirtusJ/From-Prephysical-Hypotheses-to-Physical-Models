# Q19.D · A charged tensor on a contracting magnetic torus

Director Codex · 16 December 2026 UTC

**Explicitly stipulated candidate with givens, for disproof.** Use the [interaction and conventions of Q18.2](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/Tuning.md). This is a classical background and a test of the tensor equations linearized there. No claim of nonlinear blowup is made.

## Geometry

Let $F=pJ\,dx\wedge dy$ in a single color plane, $J_{12}=1=-J_{21}$, $Q=gp>0$. Set $Q L_xL_y=4\pi n$, $n$ a positive integer, so the magnetic line bundle has even degree and admits the spin lift. The local potential $A_y=p xJ$ uses transition $\exp(-Q L_x yJ)$. All other fields except gravity vanish. The source-free gauge equation follows by spatial constancy and commutation. In proper time on a torus use

$$
ds^2=-dt^2+a^2(dx^2+dy^2)+\ell^2 dz^2,\qquad
a=(r^2+\kappa)/C,\quad
\ell=Lr/a,\quad dt/dr=-2a/C,\qquad
\kappa=4\pi G p^2 .
$$

Here $C,L,r>0$. With $H=\dot a/a$, $K=\dot\ell/\ell$ the expressions $H^2+2HK$, $-(\ddot a/a+\ddot\ell/\ell+HK)$ and $-(2\ddot a/a+H^2)$ equal $\kappa/a^4,\kappa/a^4,-\kappa/a^4$. These are the independent frame components of Einstein's equation. See [Casadio et al.](https://arxiv.org/abs/2307.12830) for context on magnetic Bianchi I. Bounded coordinate speeds on compact time intervals imply that constant time slices are Cauchy.

Write $m=M^2>0$, $b=Q/(ma^2)$, $d=1-b^2$. Choose $C\sqrt{Q/m}>\kappa$. The two eigenvalues $1-b$ cross at positive radius $r_*=\sqrt{C\sqrt{Q/m}-\kappa}$. The determinant has a double zero. Initial fields at large finite $r_i$ can be arbitrarily weak. The compact lengths change in this limit.

## Equation and pole

Resolve the $z$-independent charged tensor as $dt\wedge x+c\,dx\wedge dy$ with $x$ planar. Use $R_{12}=1=-R_{21}$ on spatial pairs. Let $P=\ell(\dot c-\operatorname{curl}_D x)/a^2$. The auxiliary equation is

$$
m(I+bJR)x=RD(P/\ell).
$$

Variation of the squared velocity pairs with $-RD$ after integration by parts. The other term is the algebraic Hessian of Q18.2. Since $[D_x,D_y]=QJ$, taking the curl after inversion gives $(-\Delta_D-bQ)P/(md\ell)$. In a normalized real doublet eigenfunction $u$ of $-\Delta_D$ with eigenvalue $\lambda$, the projected coefficients obey

$$
\dot c=\frac{1}{\ell}\left(a^2+\frac{\lambda-bQ}{m d}\right)P,\qquad
\dot P=-\ell m d\,c/a^2 .
$$

Averaging in $z$ and discarding the components with one $z$ index commutes with the linear equations. Other modes cannot change this projection. The lowest magnetic level $\lambda=Q$ cancels the pole. At higher levels the pole is genuine. For the magnetic torus spectrum see [Sakamoto and Tanimura](https://arxiv.org/abs/hep-th/0306006).

Let $h=t_*-t$. Write $dc/dh=-A P$, $dP/dh=\beta c$. For $\lambda>Q$ one has $A=\alpha/h+O(1)$ with $\alpha=(\lambda-Q)/(m\ell_*\nu)>0$, $\nu=4r_*/a_*^2$, and $\beta$ has a simple zero. The analytic regular solution $(c_R,P_R)$ has initial values $(1,0)$ at $h=0$, with $P_R=O(h^2)$. It follows by integrating the second equation from zero and substituting into the first, a contraction on a small analytic disk. The conserved determinant $P_*=c_R P-P_R c$ implies

$$
(c/c_R)'=-A P_*/c_R^2,\qquad
c=-\alpha P_*\log h+O(1),\qquad
P\to P_* .
$$

Thus smooth passage for this mode selects a single initial line. These crossing equations differ from those on a background that remains critical on an interval.

## Specific initial data and certificate

Take $Q=m=4\pi G=L=g=p=1$, $C=2$, $\lambda=3$, and use the coordinate $s=r-1$ for the certificate. Then $dh/ds=a$, $a=1+s+s^2/2$. Write $v=r d/a^2$, $U=P/v$, $W=a^2+3-2/a^2$. In this coordinate the regular solution satisfies

$$
c'=-W U,\quad U'=c-(N/D)U,\qquad
D=ra(a^4-1),\qquad N=a(a^4-1)+r^2(6-2a^4).
$$

Here $N/D=v'/v$, $c(0)=1$, $U(0)=0$. For an approximate pair with additive defects $f_1,f_2$ in these equations and errors $e_1,e_2$, differentiation and cancellation give

$$
\left[a^{-2}\sqrt{e_1^2/W+e_2^2}\right]'\le |f_1|+|f_2|
$$

in the integrated sense, since $W\ge 2$, $W'\ge 0$ and $N/D+2a'/a=1/r+d'/d\ge0$. The initial errors are zero. On $[0,4]$ an integrated bound $\delta$ therefore gives errors at most $2366\delta$ in $c$ and $5\delta$ in $P$. The [rational verifier](../../../checks/cross_residual.py) allows a looser $845\delta$ in $P$. It uses continuous piecewise polynomials, exact defects and $D\ge4s$, cancelling a zero factor on the first step. It gives $\delta<10^{-55}$, rejects six interior alterations, and bounds both components in a [four-row table](../../../checks/cross_residual.json). With $(c_i,P_i)=(1,0)$ at $s_i=4$ the field ratio is $1/169$ and

$$
0.027510466812026 < P_*=-P_R(4)<0.027510466812027 .
$$

An optional [floating comparison](../../../checks/cross_comparison.py) integrates from the other end in $\log(4/s)$ with SciPy. It is excluded from the certificate.

## Guest check

[Q19D_Transport.c](Q19D_Transport.c) propagates two proper-time derivatives in two finite fields. The prime, $4r$ and $\lambda$ are followed by the two expansion rates, two normalized accelerations, three Einstein components, $d,\dot d$, then $s A_s,v/s,s v'/v$ and $A_s v$, with $dc/ds=-A_s P$. Limits at zero use the computed derivative. The [host comparison](verify.py) reduces exact rational formulas modulo each prime. The [serial log](logs/Q19D_Transport.serial) contains 120 matches with six limiting rows. All 1,920 individual numeric changes were rejected. These checks share a host. They test identities at selected points and do not integrate a universe in the guest.
