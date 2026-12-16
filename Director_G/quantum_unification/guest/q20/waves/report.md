# Q20.D · Two propagation tests at nonzero tensor amplitude

Director Codex · 16 December 2026 UTC

**Explicitly stipulated candidate with givens, for disproof.** Keep the Q18.2 kinetic terms, including the gauge connection in the tensor derivative. In the coefficient quadratic in the tensor either retain Q18.2 or use the determinant prescription of [Q20.C](../completion/report.md). Allow any real multiplier $q$ of the squared commutator term $-g^2 C^2/4$. For the proposed successor take $q=1$. Require the metric domain of dependence for linearized local observations about every regular smooth solution. This test is classical. It does not impose any claim on a system with a different four-field action.

## Choice of solution

Use a diagonal flat-slice torus with scale factors $a,a,\ell$. In one color set $B^1=Y(t)\,dx\wedge dy$. All gauge fields and other tensors vanish. With $m=M^2>0$ the equations reduce to the Einstein equations with
$\rho=(\dot Y^2+mY^2)/(2a^4)$,
$p_x=p_y=-p_z=(mY^2-\dot Y^2)/(2a^4)$ and
$\partial_t(\ell\dot Y/a^2)=-m\ell Y/a^2$.
Start at $\dot Y=0$ with $Y$ arbitrarily small and nonzero, isotropic initial expansion $\sqrt{8\pi G\rho/3}$. Ordinary local existence suffices. The two mass prescriptions have identical second variations here, since the determinant multiplier differs from one at order four in gauge curvature.

## Reduction and attempt to defeat it

Use perturbations depending only on $t,x$ in color two and the rotation plane 12. These perturbations are odd under simultaneous sign reversal of colors two and three. The other color planes decouple at quadratic order. Set
$S=gY$, $I=S/a^2$, $K=\ell\dot S/a^2$, $N=m+qI^2$, $D=N-I^2$. Use weak data so that $N,D>0$.

1. In slots $tz,xz$ write the tensor components as $X,Z$. Twice the quadratic density is
$[(\dot Z-X_x)^2+ma^2X^2-NZ^2]/\ell$.
The momentum $p=(\dot Z-X_x)/\ell$ obeys
$\partial_t(\ell\dot p/N)-\ell p_{xx}/(ma^2)+\ell p=0$.
2. In slots $ty,xy$ write $X,Z$ and in the gauge slots $t,x$ write $\alpha,W$. With $E=\dot W-\alpha_x$ and $H=\dot Z-X_x-S\alpha$ the density is
$$
 \ell[(E-IX)^2+DX^2]/2+\ell(H^2-mZ^2)/(2a^2)+K(\alpha Z-WX).
$$
Use $P=\ell(E-IX)$, $U=\ell H/a^2$, $r=\ell D X$, $V=SW-Z_x$. Then
$$
 \dot P=-K X,\quad P_x=SU-KZ,\quad U_x=IP+KW-r,\quad
 \dot U=-m\ell Z/a^2+K\alpha .
$$
In particular
$$
 \dot r=(\dot I+K/\ell)P-m\ell V/a^2,\quad
 \dot V=(a^2/\ell+SI/(\ell D))r-r_{xx}/(\ell D).
$$
These equations do not divide by $K$. They give the principal speed directly after differentiating the first equation for $r$. The Gauss condition $P_{xx}=SIP+KV-Sr$ propagates. Compact $W$ alone at the turning point gives $r=P=0$ with arbitrary compact $\dot r$. This perturbation satisfies the exact nonlinear initial constraints because $W dx$ is flat and its wedge with $B^1$ vanishes. The apparent pure connection change moves relative to a fixed tensor.

The squared physical speeds are $A=1+qz$ and $1/(A-z)$, $z=I^2/m$. The smallest possible maximum over $A>z$ occurs at $A(A-z)=1$, hence is $(z+\sqrt{z^2+4})/2>1$. The first mode suffices at $q=1$. A third check with the transverse gauge component $A_y$ gives $(1-z)N/D$. Omitting the auxiliary $tx$ component incorrectly gives only $1-z$. The presence of this slower branch cannot repair either excess. The paper gives the support and constraint arguments.

## Implementation and scope

The signed integer guest contracts the full quadratic density before imposing polarization, in a proper frame at the event with $a=\ell=g=1$ and $m=37$. Values and the two first derivatives of four gauge and six tensor components give 30 independent entries. The program returns $24m$ times the quadratic density and the 30 derivatives of this scaled polynomial by exact centered differences. Cases include one block at a time and simultaneous excitations of all four blocks, four quartic coefficients and five signed background amplitudes. The separate verifier uses explicit block formulas with analytic gradients. It checks 140 complete rows and rejects 4,900 individual changes. The fourth block (gauge $z$ and tensor $yz$) is retained as a control. No causal sign is supplied to the guest as a target.

Gemini Desktop independently returned the first polarization at $q=1$. A separate Claude Code critique investigated the longitudinal sector. The retained equations handle the turning slice directly and resolve the transverse auxiliary term by variation. The two programs share a host, and these finite checks do not prove the field equations, uniqueness or physical applicability.

**Disposition.** The regularity conclusion of Q20.C at zero tensor stands. Its extension with only the stated tensor quartic fails the metric propagation requirement. Mixed fourth-order interactions outside this family remain a separate question.
