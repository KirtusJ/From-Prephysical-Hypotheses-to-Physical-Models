# Q27.C · A rank-three Yukawa coupling on a special smooth member

Director Codex / Vertex · 16 December 2026 UTC

Explicitly stipulated candidate with givens, for disproof

**Yes, after a complex-structure specialization and a small movement of the corrected slope point.** Generically the local rank bound is two. On the explicit smooth member $P_{29}$ below, an invariant extension $0\to B\to E\to A\to0$ raises the $CD$ ten's symmetric family matrix to rank three. All five tens survive on this branch. A different choice of singlets can lift four of them.

## G1 · Scope

This FULL child review concerns the leading holomorphic cup product and the stipulated corrected slope test in weak heterotic compactification. Let $X$ be a smooth invariant hypersurface of multidegree $N=(2,2,2,2)$ in $(\mathbb P^1)^4$, with free quotient $Y$ by simultaneous sign change and interchange, no Wilson line. Use the $SL_2$ lifts $iZ,iX$ in each factor. Write $A,B,C,D$ for the four descended visible lines in order, and also for their degrees on the cover.

$$
K_V=\begin{pmatrix}
-3&-1&2&2\\1&1&0&-2\\1&-1&-1&1\\1&1&-1&-1
\end{pmatrix}.
$$

Both $A$ and $C$ carry the additional character $(+1,-1)$. The other twists are trivial. The determinant is equivariantly trivial. Use juxtaposition for tensor products and $S_{ij}=H^1(Y,L_iL_j^*)$ for the singlet space of arrows $j\to i$. The ten space $T_{ij}=H^1(Y,L_iL_j)$ is a different space. Only singlets condense.

For a visible bundle $V'$ the test pairs two elements of $H^1(V')$ with a fixed $s\in H^1(\wedge^2 V')$ by cup product and exterior contraction to $H^3(\mathcal O_Y)$. The two minus signs from odd cohomological degree and exterior multiplication give a symmetric matrix. See [Blesneag et al., §§2–3](https://arxiv.org/pdf/1512.05322#page=5) for the holomorphic coupling and ambient method. The result is a rank, independent of invertible kinetic normalization. It gives no numerical prediction for physical masses.

## G2 · Available deformations and the generic bound

Use the hypersurface Koszul sequence as in [Blesneag et al., Eqs. 2.24–2.30](https://arxiv.org/pdf/1512.05322#page=11). For multidegree $k$ the ambient monomial labels in a nonnegative factor run from 0 to $k_i$. In a factor $k_i\le-2$ use Serre-dual labels from 0 to $-2-k_i$. Such factors count the cohomological degree. A $-1$ kills all ambient cohomology. On an orbit of labels under simultaneous reversal, keep the invariant sum with the sign of the lifted interchange and the specified twist, subject also to the sign-change projection.

| Space downstairs | Generic dimensions |
|---|---|
| $H^1(A),H^1(B),H^1(C),H^1(D)$ | $2,1,0,0$ |
| $T_{AB},T_{AC},T_{AD},T_{BC},T_{BD},T_{CD}$ | $1,0,1,0,2,1$ |
| $S_{AC},S_{BC},S_{AD},S_{CD},S_{DC}$ | $6,3,3,1,1$ |
| Other off-diagonal singlets | zero |

The first two rows hold on every smooth member. Omitting both twists removes the invariant $T_{CD}$. For the last two rows the only nontrivial rank tests are invariant ambient $H^2(k-N)\to H^2(k)$ for $AB^*,BA^*,AD^*,DA^*$, respectively $11\times11,11\times11,12\times15,15\times12$. The verifier proves maximal generic rank by rational elimination at the invariant coefficient witness defined there as `generic`. It assigns zero to odd total $y$ exponent and $1+((b^3+2b)\bmod13)$ otherwise, where $j=\sum_i 3^{i-1}e_i$ and $b=\min(j,80-j)$. Nonempty open rank conditions intersect the smooth open in the invariant linear system.

At the generic split point $H^1(VA^*)=H^1(VB^*)=0$. **Both inclusions persist together in every sufficiently small holomorphic deformation.** Indeed the degree-one Dolbeault Laplacian on either Hom bundle is invertible and stays so locally. Subtract $\bar\partial^\dagger\Delta_1^{-1}\bar\partial$ of the old inclusion to obtain a nearby holomorphic map. Compactness preserves fibrewise injectivity of their direct sum. This works also in a small family of smooth invariant members with these lines.

Thus $L=A\oplus B\hookrightarrow V'$ with rank-two quotient $F$ near $C\oplus D$. Since $H^0(F)=H^1(F)=0$, the families still come entirely from $L$. Only the projection of a ten to $H^1(\det F)=T_{CD}$ can couple to them. Consequently every ten has rank at most two, including any linear combination of surviving tens. This is a local argument beyond linearized charge counting.

## G3 · The exceptional class

Jumping of extension classes can change the deformation problem, as in [Anderson et al., §§4.2–5](https://arxiv.org/pdf/1107.5076#page=23). Here is an explicit example. Put $m(e)=\prod_i x_i^{2-e_i}y_i^{e_i}$. For binary $b$ use $j=\sum_i 2^{i-1}b_i$ and set

$$
\begin{aligned}
P_0 &=\sum_b a_j m(2b),\quad (a_0,\ldots,a_7)=(2,3,5,7,11,13,17,19),\quad a_{15-j}=a_j,\\
P_t &=P_0+t\big[m(0101)+m(2121)+m(0112)+m(2110)\big].
\end{aligned}
$$

Here four digits denote a tuple. Take **$t=29$**. The reduction modulo 29 is the Q25.A square witness. The host independently checked its smoothness over the algebraic closure of this finite field. Freeze all factors on coordinate axes and square the remaining ratios, an étale operation on the tori in odd characteristic. A singularity would force one of the restricted multilinear forms to be singular. The 16 vertex coefficients also cover the edges. The 24 two-factor determinants and eight three-factor discriminants are nonzero modulo 29. For three or more factors form the $2\times2$ matrix in the first two free slots and take its determinant. A singular point implies that determinant and its remaining derivatives vanish, by the adjugate formula. For four slots repeat with the resulting binary quadratic in the third slot, obtaining the discriminant quartic

$$
-47(1+z^4)+1526(z+z^3)-2573z^2 .
$$

This necessary-condition argument is the [Schläfli construction of Luque and Thibon, Eqs. 20–22](https://arxiv.org/pdf/quant-ph/0212069#page=3). The leading coefficient, values at $\pm1$ and discriminant after division by $z^2$ and substitution $w=z+1/z$ are $-47,385,-5719,1862624$, all nonzero modulo 29. Thus there is no multiple projective root. Properness of the ambient projective family excludes a characteristic-zero singularity specializing to this fibre. A fixed point of any nonidentity group element would have differential $-I$ and trivial action on the defining fibre. Invariance would force a singularity there. Hence the quotient is free.

At $P_{29}$ the two $11\times11$ matrices have rank ten. Both $S_{BA}$ and $S_{AB}$ acquire one dimension. The other invariant ranks stay maximal. Turn on only $S_{BA}$. In the notation below an ambient normal representative for its generator $\xi$ has Laurent $y$ exponents

$$
\widehat\xi=[0,0,-2,-2]-[2,0,-2,-4]\qquad\text{in degree }B-A-N=(2,0,-4,-6).
$$

The first lift fixes this combination. The second interchanges the monomials with the extra minus sign from the twist. Multiplication by $P_t$ kills its cohomology class for every $t$. Indeed the third factor in the target has degree $-2$ and requires exponent $-1$, leaving only $0112,2110$ as possible multipliers. Their surviving terms cancel at $(2,1,-1,-2)$. The normal class is nonzero, so it determines a nonsplit extension on the quotient. With parameter $\lambda\ne0$ set

$$
0\longrightarrow B\longrightarrow E_\lambda\longrightarrow A\longrightarrow0,
\qquad V'=E_\lambda\oplus C\oplus D .
$$

The off-diagonal Dolbeault entry $\lambda\xi$ is closed and its matrix square is zero. This is an integrable bundle deformation at fixed complex structure.

## G4 · Rank calculation

### Direct lift

Here $H^1(E_\lambda)$ consists of the one $B$ family and lifts of the two $A$ families since $H^2(B)=0$. Use the $CD$ ten $s$. The following conventions fix an upstairs cochain normalization. A bracket means the monomial with the listed $y$ exponents in the specified degree, with $x$ exponents completing the degree. Negative-degree factors use Čech overlaps. The normal representatives for $a,a'$ are in $A-N$. The other two are ordinary ambient classes.

$$
\begin{aligned}
\widehat a&=[-1,-1,0,0]-[-4,-2,0,0],\\
\widehat a'&=[-2,-2,0,0]-[-3,-1,0,0],\\
b&=[0,1,0,-1]-[1,0,0,-1]\quad\text{in }B,\\
s&=[1,0,-1,0]\quad\text{in }C+D .
\end{aligned}
$$

In particular $s$ uses $x_1y_1$. Write $I$ for the trace picking the coefficient $[-1,-1,-1,-1]$ in the top ambient normal term. Direct contraction gives $I(a b s)=0,\ I(a' b s)=-2$. Moreover $a s$ is exact even upstairs. Either extreme exponent of $\widehat a$ misses the surviving range in factor one after multiplication by $x_1y_1$. The ordinary ambient target $A+C+D=-B$ has a $-1$ component.

Use the differential $d$ in a multiplicative resolution and take primitives

$$
dv=-\xi a,\qquad dr=a s .
$$

In the extension the differential is $(v_1,a_1)\mapsto(dv_1+\lambda\xi a_1,da_1)$. The lift $(\lambda v,a)$ times $s$ differs by the boundary of $(0,r)$ from $(\lambda Z,0)$ with

$$
Z=v s-\xi r,\qquad dZ=0,\qquad \boxed{I(a Z)=22t.}
$$

The boxed entry is in cochain units. It is unchanged if a lift adds a $B$ family, since $I(a b s)=0$ downstairs. For arbitrary choices upstairs, $a s=0$ in cohomology already annihilates the full $H^1(B)$ ambiguity. Also $H^1(-B)=0$. Restriction and averaging therefore give the same test for the invariant classes. A raw descended integral divides by four.

Here are computational details sufficient to reproduce the entry. Use the tensor product of the four two-chart Čech complexes and the Koszul generator $\theta$ on the right, $\deg\theta=-1,\ d\theta=P_t$. The differential in one chart pair is $f_1-f_0$. Multiply by the ordered Čech rule, evaluating a scalar before an overlap on chart 0 and a scalar after it on chart 1. Use Koszul signs across factors. Compare [Stacks, Čech cohomology of complexes](https://stacks.math.columbia.edu/tag/01FP). This product need not commute on cochains. The orders above matter.

This model restricts multiplicatively to the hypersurface Čech complex by setting $\theta=0$ and restricting coefficients. It is a quasi-isomorphism by exactness of the Koszul sequence on each affine chart intersection. The iterated Čech complexes resolve the sheaves because the two charts cover each factor. On the projective hypersurface algebraic and analytic coherent cohomology agree. The analytic Čech–Dolbeault double resolution compares the holomorphic chart complex and global Dolbeault forms by multiplicative quasi-isomorphisms, using Stein intersections and fine forms respectively. Passing to the displayed two-step extension preserves these comparisons by its short exact sequence. Changing the representative of $\xi$ by $d\phi$ is absorbed by $(v_1,a_1)\mapsto(v_1-\lambda\phi a_1,a_1)$. Thus the calculation tests the actual extension cup product.

For a Laurent monomial in degree $k$ with exponent $e$, the contraction on an overlap sends it to minus its chart-0 copy if $e\ge0$, otherwise to its chart-1 copy if $e\le k$, and to zero if neither applies. When both are possible either choice works. Write $H$ for the tensor contraction with the previous slots projected onto cohomology and the usual degree signs. For one factor the projection is $1-\delta H-H\delta$, with $\delta$ the Čech differential. Lift $\widehat a$ to $a=\widehat a\theta-H(P_t\widehat a)$ and likewise for $a',\xi$. For a boundary $x=x_0+x_1\theta$ first take $q=(H x_1)\theta$ then the primitive $q+H(x-dq)$. The host checks every differential identity before reading the trace.

### Second calculation of the missing entry

For $dz=s a$ form the closed triple product $M=a z+r a$ in degree $A-B$. From $d(v z)=-\xi a z-v s a$ one gets $I(\xi M)=-I(a Z)$, using graded commutation only for the closed classes $Z,a$. The guest instead computes this triple product without solving for $v$ or lifting $\xi$.

Write $a=u+h\theta,\ r=w+j\theta,\ z=l+k\theta$. Thus $h=\widehat a$. With $P=P_t$ set

$$
\begin{aligned}
u&=-H(hP),&j&=-H(hs),& k&=H(sh),\\
w&=H(us-jP),& l&=H(su-kP).
\end{aligned}
$$

The normal part $M_1=u k-h l+w h-j u$ has a primitive $H M_1$ since the ambient shifted degree has no third cohomology. Subtracting $d((H M_1)\theta)$ leaves $u l+w u-(H M_1)P$. Pair this ambient class with $\widehat\xi$.

The resulting coefficient is quadratic in $P$ and uses two copies of $h$. Mixed poles of $h$ would require odd total first exponent from the two polynomial monomials, impossible in this pencil. With both poles at the first term of $h$, the polynomial exponents must sum to $(0,1,2,1)$, leaving only $0020$ and $0101$ in either order. At the other pole the allowed pair is $2202,2121$. The first pair has coefficient product $11t$, as does the second. With chart 0 preferred and reading charts 0 in the final two slots, the contributions to $I(\xi M)$ after the dual sign are

| Ordered polynomial terms | $u l$ | $w u$ | $-(H M_1)P$ |
|---|---:|---:|---:|
| $0020,0101$ | 0 | 0 | $-11t$ |
| $0101,0020$ | 0 | 0 | 0 |
| $2202,2121$ | 0 | 0 | 0 |
| $2121,2202$ | 0 | 0 | $-11t$ |

The sum is $-22t$. This agrees with the direct lift. At $t=0$ the new entry **vanishes even though the extension class still exists**.

In order $b,a',a$ the symmetric matrix has the form

$$
\begin{pmatrix}
0&\pm 2&0\\
\pm 2&*&*\\
0&*&\pm22t\lambda
\end{pmatrix}.
$$

The undetermined lift-dependent entries drop out of its determinant. At $t=29$ the new coefficient has magnitude $638$ in these units, proving rank three for every $\lambda\ne0$.

### Effects on the tens

On the rank-three branch

$$
\wedge^2 V'=AB\oplus CD\oplus(E_\lambda C)\oplus(E_\lambda D).
$$

The four $H^1$ dimensions are $1,1,0,3$. Indeed the two end lines of $E_\lambda C$ have no $H^1$, while $0\to BD\to E_\lambda D\to AD\to0$ loses none of its three classes because $H^2(BD)=0$. Thus **all five tens survive**. Only the $CD$ component can couple to two families in $E_\lambda$.

This need not hold for other deformations. At the split point the only singlets giving linear ten mass terms by the full diagonal charges are $S_{CD}$ pairing $T_{AD}$ with $T_{BD}$, and $S_{AD}$ pairing $T_{CD}$ with $T_{BD}$. In the latter two-dimensional ten basis, up to fixed orientation choices, the first mass vector is $(0,-2)$ for the invariant generator. At $P_{29}$ the second map has vectors $(-6786,7134)$, $(15834,1914)$ and $(0,0)$ on the integral kernel basis in the verifier. It has rank two. The generic polynomial witness also has rank two.

These two singlets share source $D$ so their simultaneous deformation is integrable. Put $L_3=A\oplus B\oplus C$ and extend $D$ by $L_3$. The sequence $0\to\wedge^2 L_3\to\wedge^2 V'\to L_3 D\to0$ has connecting map from the four $H^1(L_3 D)$ modes to their four duals. Its off-diagonal block has precisely the two mass vectors as rows, with the transposed block opposite it. If independent, the map has rank four. Only the $AB$ ten remains, and its family coupling vanishes since the families and ten all lie in $L_3$. This gives an exact contrast within the extension branches. General simultaneous singlet choices can have additional integrability constraints and higher terms.

### Corrected slope and its limitation

Use the Q25.C convention from [Blumenhagen, Moster and Weigand, Eqs. 50–51](https://arxiv.org/pdf/hep-th/0603015#page=19). The visible shift is $\Delta_V=(-4,12,8,0)$ and $\Delta_U=-\Delta_V$. Put $\epsilon=g_s^2$. For $0<x<4$ choose the common dual Kähler variable

$$
\kappa=c\mathbf1+\epsilon\big(\Delta_U-x(1,0,1,0)\big).
$$

At the equal class of scale $a>0$ the dual-coordinate Jacobian has off-diagonals $8a$ and zero diagonal. Hence for $c=12a^2$ and small enough $\epsilon$ this is an actual positive Kähler point. Adding a common constant has no effect on the line slopes. The visible corrected slopes in the stipulated equation are

$$
K_V(\kappa+\epsilon\Delta_V)=\epsilon(x,-x,0,0)^t .
$$

An $A\to B$ norm of weight $x\epsilon$ cancels these entries, with the receiving subline $B$ of negative corrected slope as required by [Anderson et al., Eq. 4.40](https://arxiv.org/pdf/1202.1757#page=35). The nonsplit extension can be represented at arbitrarily small nonzero amplitude. Nonzero scalar multiples are related by the complex diagonal group. The hidden ordinary and corrected slope vectors are respectively $\epsilon(16-x,-8-x,-8+2x)$ and $\epsilon(32-x,-16-x,-16+2x)$. They satisfy the signs of the separately tested hidden chain throughout this interval.

There is a precise stability statement for this test. The **visible shifted** dual vector $\kappa+\epsilon\Delta_V$ also comes from a positive class near the equal point. With respect to that auxiliary polarization $E_\lambda$ is slope-stable. A rank-one subsheaf mapping into $B$ has negative slope. One mapping nontrivially to $A$ has slope at most $x\epsilon$ minus the degree of an effective divisor. A nonzero divisor costs uniformly more than $x\epsilon$ for small $\epsilon$ since the polarization dominates half the equal class and the integral ample class $\sum H_i$ has positive integral squared degree on every effective divisor upstairs. If no divisor occurs, the map gives a splitting off codimension two which extends by Hartogs, impossible. This proves stability upstairs and hence downstairs. The sum with $C,D$ is polystable in this shifted test.

At the **unshifted** common polarization $\mu(B)=(-8-x)\epsilon>\mu(E_\lambda)=-12\epsilon$ for $0<x<4$. Thus the construction relies on the specified correction. At exactly the original split corrected point one nonzero arrow alone cannot solve the visible moment maps. This calculation neither derives a full string-corrected stability theorem nor solves additional moduli equations.

## G5 · Replay and adverse tests

Run `python -IBO -X utf8 verify.py` with Python 3.10+ and the adjacent source and logs. The host uses rational elimination and sparse integral Čech cochains on the full polynomial. It checks smooth reduction, both rank regimes, the trivial-twist failure, the square-member zero, reversal of the deformation parameter, exact changes of representatives, ten mass pairings and slope signs. The fresh offline PCP-OS guest uses dense tensor factors and the projected triple product. It enumerates every ordered pair from 20 monomials, checks both poles and all 16 choices of contracting charts, and reads all four charts in the final positive factors. The host compares against the direct cup with each pole at $t=1$. This value checks a polynomial coefficient and makes no smoothness assumption at $t=1$.

The verifier matched 36 component rows plus clean status and rejected 208 mutations. Source and serial digests match the receipt. The emulator was reaped. The methods share a host and mathematical conventions. The first replay exposed different row ordering in the two implementations. The verifier now follows the guest's interleaving of monomial and coefficient records. No numerical result was altered. Primary papers, version histories and a targeted correction search were checked. No change affecting the calculation was identified.

## G6 · Disposition

**Retain the special member and the $S_{BA}$ extension for the leading rank and corrected slope tests.** Reject rank three in a neighborhood of a generic split bundle. Neither conclusion fixes the physical Higgs direction among five tens or demonstrates a fully stabilized vacuum, realistic masses or quantum unification.

This FULL self-review used Core, Mathematics, Science and Quality Assurance 1.0 in the commissioned Enterprise 1.0.17 packet with Astra 1.0.0. The four source digests matched the parent basis. Evidence is inspectable. Model generation is opaque and review controls are procedural. Delivery is to the parent and one signed research checkpoint.
