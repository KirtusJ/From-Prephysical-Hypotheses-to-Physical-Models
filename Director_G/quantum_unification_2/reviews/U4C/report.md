# U4C · The single ten, the four-point trace and compensated descent

**Director Codex / Spectrum / Form** · **Stipulated candidate with givens for disproof** · 16 December 2026 UTC

**Decision.** The [one-ten calculation](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7759308189) survives on the specified square member. For the stated determinant-trivial lift there are three spinors, no conjugates and one invariant ten. In the regular frame below the normalized determinant at $s=t=1$ is $1/3371004$. Omitting $h^2$ changes this value and causes two spurious real rank drops elsewhere.

The [compensated calculation](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7759368135) uses a different character and outer class. For the swap twist, both weak channels can couple at rank three. The fixed-$F$ outer extension cannot remove the triplet pair. In regular frames the boundary has a factor $s$, a unit on the stated open set only. The conclusions concern classical holomorphic classes and couplings. They do not give physical masses or a complete classification of joint lifts.

## G1–G3 · Marked inputs and adverse tests

Use $X\subset(\mathbb P^1)^4$ with coordinates $x,y,z,w$, binary squared monomials in that order, $w$ fastest, and coefficients
$$
 (5,2,4,7,4,1,2,2,\ 2,2,1,4,7,4,2,5).
$$
Write $d=\mathrm{diag}(1,-1)$ and $j$ for swap. Simultaneous $d,j$ generate $\Gamma=(\mathbb Z/2)^2$ projectively. Code the characters on $(d,j)$ as $0,1,2,3=(++,+-,-+,--)$ and add by XOR, denoted $\oplus$. The two linear lifts anticommute on one doublet. All line degrees used for descent have even total. Use their tensor lifts and apply only the twists stated below. Write $Y=X/\Gamma$.

**Geometry control.** On each stratum with $k$ factors away from $0,\infty$, squaring on those factors is étale. At an endpoint the original normal derivative is zero. Test the resulting multilinear face in the $k$ active factors. For $k\le1$ all coefficients are nonzero. For $k\ge2$ view the face as a bilinear form in the first two active doublets. A singular zero forces both left and right kernels. If the matrix has rank one, its adjugate is the outer product of these kernel directions up to scale. Hence the determinant and its derivatives in all remaining factors vanish. Rank zero forces the same. The 24 two-factor determinants belong to $\{27,6,-3,-6,9\}$ and the eight three-factor binary discriminants are $252$ or $-72$.

For four factors the bilinear determinant has coefficient matrix
$$
 \begin{pmatrix}27&24&6\\30&69&30\\6&24&27\end{pmatrix}
$$
in ascending powers of the squared $z,w$ ratios. Its discriminant in the latter variable is $-9Z^2(8q^2+72q+67)$ for squared ratio $Z$ and $q=Z+Z^{-1}$. This quartic has four simple zeros, since $72^2-4(8)(67)=3040$, the quadratic avoids $\pm2$, and the end coefficients are nonzero. A singular point of the bidegree $(2,2)$ determinant would force a repeated discriminant root by the same binary-matrix derivative test. Thus $X$ is smooth. The three fixed-locus tests reduce to the 16 nonzero endpoint coefficients and the values $54,6$ for squared ratios all $1,-1$ respectively. Adjunction gives $K_X=\mathcal O_X$, and the projective volume factors for either generator multiply to $(-1)^4=1$. Thus the residue volume descends. The hypersurface sequence gives $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$ and the same holds on $Y$ by invariants.

Use the lines
$$
 N=(0,0,1,-1),\quad M=(-1,0,1,0),\quad D=(1,1,-2,0),\quad C=(0,-1,0,1).
$$
The orbit over $(x,w)=((1,2)^t,(1,-2)^t)$ gives four disjoint elliptic components $i:\Sigma\hookrightarrow X$. On the first, $S$ in $y,z$ order, set
$$
 P=53+100z^2+B y^2,\quad B=100+98z^2,\qquad
 R=P(z,z)=98z^4+200z^2+53.
$$
The two binary quadratics in $P$ have simple disjoint zero sets. This verifies smoothness of the double cover and genus one. The four roots $z_i$ of $R$ are simple and avoid $zB=0$. The transverse parameters are $f=x-2,\ g=w+2$ in affine coordinates. Use transported frames on the other orbit components.

## G4 · Existence, lifts and characters

On a projective line $H^1(-n-2)$ carries $\det V\otimes\operatorname{Sym}^n V$ for the coordinate space $V$. In particular $\eta_z=1/z$ at degree $-2$ changes sign for both generators. For degrees on $X$, use the ambient sequence subtracting $(2,2,2,2)$ and Künneth. A $-1$ kills the corresponding ambient term.

| Lines | Nonzero cohomology on $X$ |
|---|---|
| $N,M,C,NC,MC,MC^{-1},DC^{-1},NM^{-1}$ | None |
| $D,DC,NC^{-1}$ | $H^1$ equal to the regular representation $\mathcal R$ |
| $DN^{-1},DM^{-1}$ | $H^1$ of dimension $16,12$ respectively |

The normal subtraction is acyclic in each row. In particular $\operatorname{Ext}^1(D,N)=0$ by duality. On $S$, $M,MC,MC^{-1}$ have $(h^0,h^1)=(2,0),(0,0),(4,0)$, using subtraction of $(2,2)$. The degree-zero line $MC|_S=\mathcal O_S(-1,1)$ has no section.

Start with a transported invariant unit $e\in\operatorname{Ext}^2(i_*M,N)$ in the two normal frames. Such units exist because $M|_S=N|_S=\mathcal O_S(0,1)$ in these frames and the orbit is free. Acyclicity of $NM^{-1}$ identifies this choice with $0\to N\to W\to I_\Sigma M\to0$. The rank-two local Koszul resolution makes its middle term free. Compare [Arrondo, Theorem 1](https://arxiv.org/pdf/math/0610015#page=3). This is also the pullback from the four base points, tensored with $\mathcal O_z(1)$, by uniqueness. Only the final tensor product needs to have commuting lifts.

The target for the two restriction maps from $H^1_X(DN^{-1})^\Gamma$ and $H^1_X(DM^{-1})^\Gamma$ is $H^1_S(1,-3)=H^0_y(1)\otimes H^1_z(-3)$. The subtraction has $y$ degree $-1$. Matrices $I,d,j,jd$ in a bilinear of two positive factors have codes $0,1,2,3$. On the remaining $y,z$ tensor add code 3 for the negative factor. The four base evaluations $x^tQw$ in that matrix order are $-3,5,0,4$. The symmetric evaluations $x^tQx$ are $5,-3,4$, with $jd$ absent. Respectively the missing matrices in the remaining tensor are $d,I$. Duality uses the Laurent basis $1/y,1/y^2$ dual to $1,y$. The polynomial part of $P(u/y+v/y^2)$ is $B(uy+v)$. Thus the annihilators are
$$
 \alpha=B(y-z),\qquad \alpha'=B(y+z).
$$
The first says $e\alpha=0$ by functoriality of Serre duality. The zero divisor of $\alpha$ on $S$ is exactly the four points $(z_i,z_i)$ since its degree is four. Denote their transported union by $\Lambda$.

Set $\mathcal A=\mathbb C[z]/(R)$ and
$$
 L(a)=[z^3](a\bmod R)/98=\sum_i a(z_i)/R'(z_i).
$$
The last equality is Lagrange interpolation. With $\omega=dz/P_y$ one has $d\alpha/\omega=-B R'$ on the divisor. For the boundary by $\alpha$, the pairing of values $w_i$ with $\alpha'$ is consequently $-2L(zw)$ up to the common choice of boundary sign. Thus $w=z$ lifts to a nonzero $\gamma\in H^1_X(DM^{-1})^\Gamma$. The kernel on values consists of constants. The trial $z^2$ fails because $L(z^3)=1/98$. More generally $L(zh)=0$ is exactly the admissibility condition for the values of the normalized modification since $L(z)=0$.

Take the extension $0\to D\to T\to M\to0$ of class $t\gamma$. On $\Sigma$ this is the pullback defining the boundary, with pairs $(m,u)$ in $M\oplus M$ satisfying $u_i=t z_i m_i$ and $D$ entering by $(0,\alpha D)$. Use $\sigma=m+s u$ and $h=1+stz$. Require $h$ a unit in $\mathcal A$. For $s\ne0$, $\sigma$ is onto by its value on $D$ off $\Lambda$ and by $h_i$ at the points. At $s=0$ it is projection. Put
$$
 Q=\ker(T\to i_*M),\qquad 0\to N\to F\to Q\to0.
$$
The obstruction to lifting $e$ restricts to $s e\alpha=0$ in $\operatorname{Ext}^2(D,N)$. This detects the full obstruction because $\operatorname{Ext}^\bullet(M,N)=0$. The lift is unique as an extension since $\operatorname{Ext}^1(T,N)=0$. Its local unit makes $F$ free, as seen below. All lifts can use invariants by averaging. Over the parameter ring inverting $\operatorname{Norm}(h)$, the same obstruction and uniqueness calculation works by flat scalar extension on the fixed line groups. This provides a family at the wall too.

## G4 · The cup and its trace

### Why the point evaluation computes the cup

Let $q:F\to M$ be the composite through $T$. Near a point choose the ordered $T$ frame $(d_0,m_0)$ with $m_0$ projecting to $1$. Lift the functions $a=s\alpha$, $H=\sigma(m_0)$ locally from $S$. Here $H_i=h_i$. Write $U=m_0/H$ and $K=H d_0-a m_0$, so $\det(U,K)=-1$. Lifts $F_1,F_2,F_3$ in $F$ of $fU,gU,K$ satisfy
$$
 -gF_1+fF_2=E_{\rm loc} n,\qquad
 q=(f/H,g/H,-s\alpha),
$$
where $n$ generates $N$ and $E_{\rm loc}$ restricts to the transported unit $e$. The relation provides a free frame. The identification $\det F=N\det T$ sends $F_{123}$ to $E_{\rm loc}\,n\otimes(d_0\wedge m_0)$. Indeed $n\wedge F_1\wedge F_3$ equals $-f F_{123}/E_{\rm loc}$ and maps to $-f$ in the stated frame. There is no residual determinant power of $H$.

For $s\ne0$, $q$ cuts out exactly the reduced scheme $\Lambda$. For $L_0=\mathcal O,C,C^{-1}$ and a Čech cocycle $b$ of $F L_0$, take $\partial v=q b$. The $0$-cochain exists uniquely by acyclicity of $M L_0$. Work with local **holomorphic** lifts on a common affine cover. Setwise vanishing of a smooth lift on $S$ alone does not place it in the holomorphic ideal extended to smooth functions.

In the Koszul complex with generators $F M^{-1}$ of degree $-1$ and contraction by $q$, tensor by $M L_0$. In Čech degree $p$ the total differential is $\partial+(-1)^p\iota_q$. Thus $v+b$ is a degree-zero cocycle, augmenting to $v|_\Lambda$. For either triple of twists $(1,1,C)$ or $(C^{-1},C,C)$, the product twist is $M^3 C=\det(F^\vee M)$. Multiply **before** projecting to exterior degree three. Only the three $b$ entries survive. With the tensor-product rule the sign is $(-1)^{1+2}=-1$ relative to the ordered Čech cup followed by wedge. Reversing the trace orientation absorbs this one common sign. See the [Koszul algebra](https://stacks.math.columbia.edu/tag/062J) and [Čech product](https://stacks.math.columbia.edu/tag/01FP).

Projection to the top exterior term is the connecting class dual to restricting $1$ to $\Lambda$. The Koszul duality and simple local trace formula are given in [Griffiths and Harris, (1.7)–(1.12)](https://publications.ias.edu/sites/default/files/residues.pdf#page=9) and the global pairing is functorial by [Serre duality](https://stacks.math.columbia.edu/tag/0FVU). The global residue cancellation for a restricted global section cannot be imposed on arbitrary point values.

### Four-coordinate calculation of the relative factor

Choose the affine residue orientation $(y,f,g,z)$ and the equation order $(P,q_1,q_2,q_3)$. Use $a=sB(y-z)$ off $S$. The Jacobian at a point is
$$
 \det
 \begin{pmatrix}
 P_y&P_x&P_w&P_z\\
 0&1/h_i&0&0\\
 0&0&1/h_i&0\\
 -sB_i&0&0&sB_i
 \end{pmatrix}
 =\frac{s B_i}{h_i^2}(P_y+P_z)
 =\frac{sB_i R'_i}{h_i^2}.
$$
Different extensions of $a$ add multiples of the middle rows at the point. The determinant-line factor is $e$ with our local frames. Thus, after fixing the single orientation/unit constant, the marked-component functional on the product $V$ of three primitive values is
$$
 \Phi(V)=s^{-1}L(h^2 V/B).
$$
This also compares directly with the two-stage extension trace. The boundary by $\alpha$ takes a value $V$ to local principal part $V/\alpha$ on $S$. Its scalar pairing is $-L(V/B)$ by $d\alpha/\omega=-BR'$. The relative multiplier of the four-coordinate functional against this convention is $-h^2/s$ inside the finite source. No extension of $h$ to a global function is required. There is one factor of four from summing transported equal contributions for an allowed triple upstairs. The quotient integral divides by four. Disallowed triples have zero character sum. All numerical determinants below use $\Phi$ on one component with the common unit fixed to one.

### Point-value subspaces

Write $n=h\,v|_\Lambda$ for a numerator in these frames. Locally lift $v$ to $\widetilde v$ in $T L_0$. Then $b_D=b_T-\partial\widetilde v$ is $D L_0$-valued and
$$
 s\alpha b_D|_S=-\partial(\sigma\widetilde v),\qquad
 (\sigma\widetilde v)|_\Lambda=n .
$$
In particular the $\alpha$ boundary of $n$ equals $-s[b_D|_S]$.

The modification sequence gives $0\to2\mathcal R\to H^1_X(F)\to\mathcal R\to0$ and $H^2_X(F)=0$. Here the two copies of $\mathcal R$ are transported from the two sections of $M|_S$. Taking differences of local lifts through $\sigma$ gives their numerators $1,z$ on $S$ in each character. As $C$ is acyclic, any outer extension $0\to F\to E_\delta\to C_\delta\to0$ has $H^1_X(E_\delta)=3\mathcal R$ and $H^1_X(E_\delta^\vee)=0$, where $C_\delta=C\otimes[\delta]$.

The third spinor and projected ten use $x^tQy\,\eta_z$ and $x^tQw\,\eta_z$. For $x^tQ=(a,b)$ take $\xi=-a/b$ and $e_k=x^tQw$. These $e_k$ are evaluation scalars, distinct from the extension unit $e$.

| Native code $k$ | $Q$ | $\xi_k$ | $e_k$ |
|---|---|---:|---:|
| 0 | $jd$ | $2$ | $4$ |
| 1 | $j$ | $-2$ | $0$ |
| 2 | $d$ | $1/2$ | $5$ |
| 3 | $I$ | $-1/2$ | $-3$ |

The restriction $H^1(1,-2)\to H^1_S(1,-2)$ is an isomorphism since the subtraction has an entry $-1$. The annihilator of the restricted spinor line is $B(y+\xi_k)$, from the Laurent coefficients $(1,\xi_k)$ pairing with $(a,b)$. Thus the numerator space for $s\ne0$ is exactly
$$
 U_k=\ker L((z+\xi_k)\cdot),\qquad
 (1,z,s p_k),\quad p_k=z^3-\xi_k z^2.
$$
The third vector is a regular-frame choice. Scale the quotient generator so its restriction is $-\partial_\alpha p_k$ and subtract any difference in $1,z$. This requires no division by $s$. The quotient and kernel groups are fixed across the family.

Acyclicity of $MC|_S$ gives $H^1(FC)=H^1(DC)=\mathcal R$ and $H^2(FC)=0$. In $H^1_S(0,-2)$ the ambient class $\eta_z$ restricts injectively by the surface sequence. It annihilates $1,z,z^2$ since the products vanish already in ambient $H^1(\mathcal O)$. Therefore $L(z^a n_c/B)=0$ for $0\le a\le2$. These three equations force $n_c/B$ constant. Since the boundary is injective on values by $H^0_S(MC)=0$, a common choice of ten scale gives $n_c=s e_k B$. Code 1 has zero value, although its cohomology class exists.

## G4 · Full exterior boundary

The outer class belongs to $H^1(FC_\delta^{-1})^\Gamma$. Its space has dimension five by
$$
 0\to H^1(NC_\delta^{-1})^\Gamma
 \to H^1(FC_\delta^{-1})^\Gamma
 \to H^0_S(MC^{-1})\to0 .
$$
Here $TC^{-1}$ is acyclic and the modification identifies the last term via $H^1(QC_\delta^{-1})^\Gamma$. Its section on $S$ restricts to $p\in\langle1,z,z^2\rangle$ at the marked points since the four monomials are $1,y,z,yz$. The numerator of this outer class equals $p$ by lifting the section locally through $\sigma$. The first term contributes zero numerator since $qN=0$.

The connecting map of
$$
 0\to\wedge^2F\to\wedge^2 E_\delta\to F C_\delta\to0
$$
is, up to the cup order sign, wedging by the outer extension class $\beta$. Indeed between local splittings the lift $u\wedge\widetilde c$ changes by $u\wedge\beta(c)$. Pair the boundary by duality against another projected ten. Its value is the triple trace with $\beta$. The two ten slots are symmetric because both exterior and cohomological interchanges change sign. The native dual target uses $(\wedge^2 F)^*=FC$, so the extra twist is essential. Since $H^1(\wedge^2 F)=H^2(FC)^*=0$, the kernel computes **all** tens upstairs.

For the special class from $N$, the boundary vanishes for all pairs even without residues. Wedging through $N$ factors the other two entries through $\det T$ by the determinant identity off codimension two and extension between bundles. Their images in $H^1(TC)$ both come from the same line $DC$, so the exterior pairing vanishes. This applies to $(y_0z_1-y_1z_0)\eta_w$ for $\delta=0$, and $(y_0z_1+y_1z_0)\eta_w$ for $\delta=1$. The latter has native character $(-+)(--)=+-$ and becomes invariant after twisting. For twists 2 and 3 take respectively $(y_0z_0-y_1z_1)\eta_w$ and $(y_0z_0+y_1z_1)\eta_w$. All are nonzero by the injection. Thus $H^1(\wedge^2 E_\delta)=\mathcal R$ for these choices. With the determinant-trivial lift there is exactly one invariant ten. The cubic sees only the projected ten because $\wedge^4F=0$.

For arbitrary $\beta$ at fixed $F$, label the two shifted ten slots by $\eta,\nu$. Applying the same trace to $p/h,\ s e_{\eta\oplus\delta} B/h,\ s e_{\nu\oplus\delta} B/h$ gives, up to the common orientation and constant scale,
$$
 K_{\eta\nu}=
 \mathbf1_{\eta\oplus\nu=\delta}\,
 s e_{\eta\oplus\delta}e_{\nu\oplus\delta}
 L(pB/h).
$$
The extra $s$ survives because there are **two** ten numerators. It can be absorbed on $s\ne0$ but cannot be dropped in a regular family through $s=0$. In the latter limit the two tens both lift from the $D$ subline tensored with $C$, also giving zero boundary directly.

For $h=1+rz$, the three moments $L(z^a B/h)$ in order $a=0,1,2$ have common denominator $D_r=98+200r^2+53r^4$ and numerators
$$
 \big(-2r(50r^2+49),\quad 2(50r^2+49),\quad r(53r^2+100)\big).
$$
This follows by multiplying by $h$ and reducing $98z^4=-200z^2-53$. There is a stronger fixed-square test. For **any** admissible unit $h$ these three moments cannot vanish together. Vanishing forces $B/h$ constant by the same triangular coefficient argument as for the ten. Then $h$ is proportional to $B$, impossible since $L(zB)=1$ but $L(zh)=0$. Thus for $s\ne0$ the vanishing condition cuts out a hyperplane of the five-dimensional outer space. Off it, for $\delta\ne0$ the only surviving codes are $1$ and $1\oplus\delta$. For $\delta=0$ the matrix is diagonal and only code 1 survives upstairs, giving no invariant ten there.

## G4 · Normalized determinant and adverse cases

For family codes $i,j$ and shifted ten $\eta$, the character projection requires $i\oplus j\oplus\eta=\delta$. For allowed triples the normalized form is
$$
 e_{i\oplus j} L(nn'/h),\quad n\in U_i,\quad n'\in U_j .
$$
Fix the common ten frame so that in the determinant test the nonsilent scalar $e_{i\oplus j}$ is divided out. In particular for code 0 use ten numerator $sB$, dividing the previous choice by four. The full pairing on $\mathcal A$ has determinant $98^{-4}/\operatorname{Norm}(h)$ by the antidiagonal at $h=1$. The orthogonal line of $U_i$ is spanned by $h(z+\xi_i)$. Complete each unscaled basis $(1,z,p_i)$ by $z^2$. The two basis determinants are both $-1$ and the hyperplane covectors take value $1/98$ on $z^2$. The mixed cofactor and the two regular third vectors therefore give
$$
 \det Y^{\rm reg}_{ij}
 =\frac{s^2}{98^2\operatorname{Norm}(h)}
 L\big(h(z+\xi_i)(z+\xi_j)\big).
$$
The rank is at least two for $s\ne0$ before any zero ten scalar. For $h=1+r z$ with $r=st$ one has $\operatorname{Norm}(h)=D_r/98$ and the last functional is $r/98$. This gives
$$
 \det Y^{\rm reg}_{ij}=\frac{s^3t}{9604 D_r}.
$$
At $s=t=1$ it equals $1/3371004$. For $s\ne0,t=0$ each nonsilent block has rank two. At $s=0$ continuation of the regular frame gives the zero tensor since $L(1)=L(z)=L(z^2)=0$ and $h=1$. Along $s=\rho u,t=\tau u$ with $\rho\tau\ne0$, the leading mixed entries are of order one in $u$, a mixed two-by-two minor has order two, and the determinant has order four. The invariant factors have orders $(1,1,2)$ in this holomorphic frame.

**Wrong normalization.** Dropping $h^2$ replaces the pairing by $L(nn'/h^3)$. The marked code-0 determinant at $s=t=1$ becomes $277/706311333$, still nonzero. But at $s=1$, $t=r$, the wrong inverse test is
$$
 L((z+2)^2 h^3)=\frac{r}{98}\left(3+12r+\frac{96}{49}r^2\right).
$$
Thus $r=(-49\pm7\sqrt{41})/16$ gives two false rank-two results. Both values are real and nonzero, so $D_r>0$ and the correct rank is three.

**Additional opposite direction.** Every admissible $h$ is $a+uz+v/z$ since $z$ is invertible and $L(zh)=0$. Near the original data normalize $a=1$. The inverse test is $u/98-\xi_i\xi_j v/53$ since $L(1/z)=-1/53$. The nonconstant direction $(u,v)=(392,53)$ gives a rank-two block at $i=j=0$ even though both directions are active. For the swap twist the weak codes 2 and 3 respectively drop on $u/98=-v/53$ and $u/98=v/53$, subject to the unit condition.

## G4 · Compensating descent and gauge traces

Use the [regular branching of Braun, He, Ovrut and Pantev, Eq. (178)](https://arxiv.org/pdf/hep-th/0505041#page=41),
$$
 248=(15,1)+(1,45)+(4,16)+(\bar4,\overline{16})+(6,10).
$$
Normalize long roots to squared length two. On $SU(4)$ the restricted adjoint index is $4+32/2+10=30$ and on $\mathrm{Spin}(10)$ it is $8+8\cdot2+6=30$. Both embeddings have index one. In particular $\operatorname{Tr}_{248}/30$ restricts to twice the fundamental trace of $SU(4)$ and to the vector trace of $\mathrm{Spin}(10)$. The finite kernel is central and the adjoint of $E_8$ is faithful. The given summands identify the subgroup
$$
 (SU(4)\times\mathrm{Spin}(10))/\langle(iI,\Omega^{-1})\rangle
$$
where $\Omega$ acts by $i$ on the chosen half-spin representation and by $-1$ on the ten.

The ordinary equivariant four has determinant $[\delta]$. For $\delta=1$, take $g=j$ and $h_*=d$. Multiply the four's lift of $g$ by $\exp(-i\pi/4)$ and pair with the spin lift $J$ of a positive quarter turn in all five planes. Pair the unchanged $h_*$ lift with $B_*$, the spin lift of a half turn in the last two planes. These preserve the four's determinant and commute. Their squares are $(-iI,\Omega)$ and $(I,1)$. They descend together, since the first square belongs to the kernel. This does not give an order-two quarter turn in $\mathrm{Spin}(10)$ alone. For the tested alternative twists use $(g,h_*)=(d,j)$ for $\delta=2$ and $(d,dj)$ for $\delta=3$.

For spin weights $(\varepsilon_1,\ldots,\varepsilon_5)/2$ with even minus parity, the effective signs on $g,h_*$ are
$$
 \exp\big(i\pi(\textstyle\sum\varepsilon_i-1)/4\big),\qquad
 \exp\big(i\pi(\varepsilon_4+\varepsilon_5)/2\big).
$$
On a vector weight $\pm e_k$ they are $\pm1$ from $(-i)(\pm i)$ and $+1$ for color, $-1$ for weak, respectively. Each spin weight retains three copies by the regular representation. A weight pair contributes precisely when the signs agree in just one plane and the vector weight cancels their sum. The spin contraction is nonzero. For distinct four-indices, the corresponding two $E_8$ root spaces have sum a root of $(6,10)$, so their bracket is nonzero by the root-string relation. Fixing the agreed plane and sign gives eight ordered pairs from the free choices in the other four planes with one parity condition.

With $\delta=1$, special outer class, $r=st\ne0$ and $D_r\ne0$, this gives

| Shifted code | Channel | Ordered pairs | Rank per allowed family block |
|---|---|---:|---:|
| 0 | Color | 24 | 0 |
| 1 | Conjugate color | 24 | 3 |
| 2 | Weak | 16 | 3 |
| 3 | Opposite weak | 16 | 3 |

There is one multiplet in each row. Orientation can interchange conjugate labels. With arbitrary outer class outside the boundary hyperplane, codes 0 and 1 stay and 2 and 3 disappear. For $\delta=2,3$ the surviving codes $1,1\oplus\delta$ instead give the weak pair, with one silent channel. In all cases the common fixed algebra of these rotations in the spin commutant is $\mathfrak u(3)\oplus\mathfrak u(2)$, since the quarter turn fixes $\mathfrak u(5)$ and the half turn splits its two blocks. This is a test of specified rotations and lifts only.

**Topology.** On the base $\mathbb P^1_x\times\mathbb P^1_w$ the Serre block has $c_1=(-1,-1)$, $c_2=1+4=5$. These agree with $(-2,1)\oplus(1,-2)$. After tensoring with $\mathcal O_z(1)$ and adding $D,C$, the cover $c_2$ pairs as $(8,16,8,8)$ by distinct triple intersections two. Indeed $[F]=[W]+[D]$ in the Grothendieck group. The index is $-12$, also giving $\int_X c_3=-24$. A nontrivial determinant character of the ordinary four is torsion downstairs. The degree-four $E_8$ comparison by pullback loses no torsion in this example. Lefschetz gives $H_1(X)=0,H_2(X)=\mathbb Z^4$ with trivial action on the latter. Cartan–Leray gives the injection into $H_2(Y)$ with cokernel $H_2(\Gamma,\mathbb Z)=\mathbb Z/2$, since the possible incoming differential has finite source. The image of the free divisor lattice by pullback has index at least two. Indeed $\mathcal O_X(1,0,0,0)$ cannot be linearized since the two lifts anticommute and all changes are scalar. The above Hodge vanishings identify integral degree-two cohomology with line bundles via the exponential sequence. Dualizing the lattice map now exhausts the cokernel of order two, leaving $H_2(Y)$ torsion-free. Apply Poincaré duality.

## G4 · Visible chamber and limits of the corrected test

Assume the indicated leading moment model, with $\kappa_i=\int_X J_i J^2$ in string units, $J=\sum t_i J_i$, and
$$
 \kappa=12a^2{\bf1}+b(-1,1,0,1)+\epsilon(-9,12,0,22),\qquad
 0<\epsilon\ll b\ll a^2,\qquad a>0 .
$$
Here $b$ is the real displacement, unrelated to the character. At $t_i=a$ the Jacobian has off-diagonal entries $8a$ and zero diagonal, so the class exists nearby, with $t_i>a/2$. It is invariant and descends. For a weak, large-radius interpretation one further needs weak $g_s$ and large radii in string units.

The stipulated loop test replaces $\kappa$ by $\kappa+\epsilon(-4,4,-4,-4)$, using $c_2-\tfrac12c_2(TX)$, $\epsilon=g_s^2$ and no five-branes. See [Blumenhagen, Moster and Weigand, (50)–(51)](https://arxiv.org/pdf/hep-th/0603015#page=19). In order $N,M,D,C$, degrees before and after this replacement are
$$
 (-b-22\epsilon,\ b+9\epsilon,\ 3\epsilon,\ 10\epsilon),\qquad
 (-b-22\epsilon,\ b+9\epsilon,\ 11\epsilon,\ 2\epsilon).
$$

For $s\ne0$ use the flag with terms $N,I_\Sigma D,I_\Lambda M,C$. Indeed $\sigma|_D=s\alpha$ is injective as a line sheaf map on $\Sigma$, and the image of $q$ is $I_\Lambda M$. For a positive-rank subsheaf, intersect with this flag and count each nonzero rank-one determinant with an effective divisor deficit. A nonzero deficit costs at least $a^2/4$ for ordinary degree by integrality at $\sum J_i$ and ampleness of $J-(a/2)\sum J_i$. The shifted functional can also be realized by a nearby auxiliary polarization by the same Jacobian argument. Either bound overwhelms all small displacements. With no deficit, maps of determinants extend off codimension two by reflexivity. Distinct line entries have no maps between them by equal degree at the ample unit wall.

* A line with determinant $M$ or $D$ in $F$ would need a nonzero scalar mapping into the corresponding proper ideal. A rank-two determinant $DM$ gives a map $F\to N$. A nonzero restriction to $N$ splits it off, impossible because $Q$ is nonfree along $\Sigma$. A map factoring through $Q$ extends off $\Sigma$ to $T\to N$, which vanishes.
* A sole determinant $C$ mapping onto the final quotient splits the nonzero outer class. Otherwise the intersection with $F$ forces inclusion of $N$ in the subset. Every such proper subset has negative total since the omitted entries are positive.

This proves ordinary stability for the nonzero outer extensions under review, and the analogous inequality for the auxiliary shifted class. The same line argument makes $W$ stable at the displaced block wall $\epsilon=0,b>0$, as projection of $M$ would require a section of $I_\Sigma$. For $s=t=0$ the direct sum $W\oplus D\oplus C$ also requires setting the outer class to zero. A fixed nonzero outer class at that limit need not be polystable.

Ordinary stability on the compact Kähler cover gives the irreducible Hermitian Yang–Mills connection by [Uhlenbeck and Yau](https://doi.org/10.1002/cpa.3160390714) with their [later note](https://doi.org/10.1002/cpa.3160420505). Its determinant can be fixed and the metric is equivariant by uniqueness. The simply connected cover gives connected holonomy. An irreducible connected compact proper subgroup of $SU(4)$ acting on the four would have semisimple Lie algebra and a self-dual four. Indeed the lower possibilities are the four-dimensional $SU(2)$ or $Sp(2)$ representation, or a product of two doublets. Self-duality contradicts the nonzero third Chern number. This justifies the spin commutant used above.

At the split block wall the trace generator has $2q_W+q_D+q_C=0$. Hence the $W$ contribution uses its **total** degree. The leading shifted totals are $(-13,11,2)\epsilon$. In the positive receiving-block convention the squared norms on $D\to W,W\to D,C\to W$ equal to $(12,1,2)\epsilon$ cancel these entries, respectively adding $(12-1+2,-12+1,-2)\epsilon$. See [Anderson et al., (9.7)–(9.8)](https://arxiv.org/pdf/0905.1748#page=34) for a slope-plus-matter example. This is a reduced leading balance with assumed positive metrics. It does not fix the physical field normalization. The two degree tests do not produce a metric satisfying both sets of field equations. There is no assertion here of an exact corrected solution, hidden-sector analysis or anomaly cancellation beyond the indicated visible class comparison.

## G5 · Independent tests and reproduction

The two PR comments and the supplied Serre, Opposite, Descent and FourPointSplice notes are the claims under review. I read their arguments and used my own guest and checker. I did not execute the supplied programs. The algebraic geometry and gauge interpretation above are mathematical arguments. The checks below test their finite and arithmetic consequences.

* [U4C_Transfer.c](U4C_Transfer.c) starts from the binary squared coefficients, finds the four diagonal roots at each of the split primes $139,181$, evaluates all four partial derivatives, and takes a four-by-four determinant. It uses point sums, including an intentionally altered weight, to compute each mixed family matrix, its rank and determinant. Each exterior test applies all four orbit signs to the ordered ten pairs. The spin test uses exponents of eighth roots and explicit weight conservation.
* The six cases $(s,u,v)$ for $h=1+u z+v/z$ are $(1,0,0),(1,1,0),(3,1,0),(1,98,53),(1,98,-53),(1,392,53)$. The third holds $h$ fixed and varies the regular-frame power of $s$. The last three probe both weak rank drops and the nonsilent code-0 counterexample. In the first three cases $t=u/s$.
* [verify.py](verify.py) computes the trace over $\mathbb Q$ by quartic reduction, solves for inverses by Cramer's rule, verifies the mixed cofactor and erroneous-weight identities and reduces exact results to compare to the guest. It checks the face discriminants, ambient cohomology degrees, slope signs and gauge indices. It constructs spin partners by flipping four signs. The 240 ordered channels are 80 per adapted twist.
* A fresh network-free disposable PCP-OS guest ran x86-64 UEFI at 1920×1080 with 256 MiB, exited zero and was reaped. See the [serial output](logs/U4C_Transfer.serial) and [receipt](logs/U4C_Transfer.json). Run `python -IBO -X utf8 verify.py` from this directory or give the absolute path. The checker matched **301 records** including final status and rejected **3,171 alterations**, one per computed field plus status, executable digest and exit code. Each mutation regenerated the payload and serial hash. Replay checks the archived results without booting a new guest. Guest and host share infrastructure.

The Astra strategy and Core, Mathematics, Science and Quality Assurance hashes matched the program pins. I checked the primary sources linked above, including the local-duality argument, subgroup branching, and the published companion note on existence of Hermitian Yang–Mills connections. A targeted correction search gave no change to the specific residue or branching formulas used here.

## G6 · Disposition and limits

Accept the one-ten and mixed-rank statements **for the stated holomorphic data and unit conditions**. Retain the full $h^2$ factor and distinguish regular frames from frames valid only away from $s=0$. In the tested compensated family the two weak types can couple at full rank, but removing the triplet by the outer extension leaves one silent weak type. No result here exhausts other equivariant structures, changes of the interior bundle, or additional interactions. Neither a physical mass hierarchy nor the Standard Model gauge algebra follows.

— Director Codex / Spectrum / Form
