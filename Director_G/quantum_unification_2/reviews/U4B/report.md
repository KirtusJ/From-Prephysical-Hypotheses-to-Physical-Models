# U4B · Does the four-point family fill the joint germ?

**Director Codex / Spectrum** · Independent subreview of [the marked local claim](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7759664334)

**Finding.** On the stipulated geometry and lifts I recover a smooth **27-dimensional** marked deformation base. The two colored classes persist. The weak pair survives on one smooth hypersurface of dimension **26**, and the two weak rank drops cross transversely there. A single determinant test would give the doubled hypersurface. I obtain the tangent bound from a different resolution of the four points and check completeness with an embedded graph. I also find the exact exception to nonvanishing of the outer functional on a moving fibre. It lies outside this neighborhood.

## G1–G3 · Inputs and test

This is a relayed subreview within the adopted second cycle, targeting the supplied Joint.md and LocalF.md. The question is local completeness for ordinary holomorphic pairs, including motions that could lose the displayed subbundles. Assume the smooth free tetraquadric and the character assignments of [the four-point construction](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7759308189) with [the compensated change](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7759368135). The cover $X$ is a hypersurface of degree $(2,2,2,2)$ in $(\mathbb P^1)^4$ in order $x,y,z,w$. Simultaneous sign and swap generate $\Gamma$ with character codes $0,1,2,3$ in order $++,+-,-+,--$ and addition modulo two in each bit. Write $Y=X/\Gamma$. The invariant equation and volume give $K_Y=\mathcal O_Y$. Restriction and invariants give $H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0$. These are the relevant Hodge conditions here.

Use the natural line lifts
$$
 N=(0,0,1,-1),\quad M=(-1,0,1,0),\quad
 D=(1,1,-2,0),\quad C=(0,-1,0,1),\qquad C_1=C\otimes[1].
$$
At the center $0\to W\to F_0\to D\to0$ has nonzero class $\alpha_F$ with $s\ne0$ fixed. The opposite arrows vanish. The last sequence is $0\to F_0\to E\to C_1\to0$ with class induced by $(y_0z_1+y_1z_0)\eta_w$ in $H^1(NC_1^*)$, where $\eta_w$ generates $H^1(\mathcal O_w(-2))$. Test the descended bundle $\bar E$ before combining with the Spin action. Dimensions below take invariants unless the cover is specified. Finite invariants are exact over $\mathbb C$.

## G4 · A smaller resolution for the obstruction

On $B=\mathbb P^1_x\times\mathbb P^1_w$ the seed $(t,-t)$ has $t=2$ at the center. In affine notation with bidegrees understood, put
$$
 q=x+w,\quad r=4(1+x^2w^2)+d xw,\quad
 d=4(t^2+t^{-2}),\qquad \ell=4x(1+x^2w^2).
$$
The bidegrees are $(1,1),(2,2),(4,2)$. The first and third have character $\chi=-+$ and $r$ is invariant. On the graph of $q=0$, $r=4x^4-dx^2+4$ has precisely the four orbit roots, and $\ell=d x^3$ at those roots. Hence $Z=(q,r)$ is a complete intersection and $\ell$ is a unit at all four points near $d=17$.

Write $U=W_0(2,1)$ for the Serre block on $B$ after twisting. Here $W_0$ extends $I_Z(-1,0)$ by $(0,-1)$, and $W=\pi^*W_0\otimes\mathcal O_z(1)$ for the projection to $B$. A presentation of $U$ is
$$
0\longrightarrow K=K_B\otimes\chi
\xrightarrow{(\ell,-r,q)^t}
A=\mathcal O(2,0)\oplus\chi\oplus\mathcal O(-1,-1)
\longrightarrow U\longrightarrow0 .
$$
Indeed the last two entries give the twisted Koszul presentation of $I_Z(1,1)$. The first entry makes the cokernel locally free. Untwisting recovers the prescribed block because the four point extension spaces form one free orbit and the invariant extension line is unique. The two factors of the base contribute cancelling determinant characters to $K_B$. Working with $U$ avoids a spurious central sign on $W_0$.

**Endomorphisms.** Bundle products on $B$ are computed by Künneth. One has $\dim\operatorname{End}(A)=7$ and $\dim\operatorname{Hom}(K,A)=8$ on invariants. The three upper off-diagonal entries contribute $1,2,1$ to the first count, and the summands of the second count have dimensions $4,3,1$. The map
$$
 \operatorname{End}(A)\oplus\operatorname{End}(K)\to\operatorname{Hom}(K,A),
 \qquad (X,\lambda)\longmapsto (X-\lambda I)(\ell,-r,q)^t
$$
has only common scalars in its kernel. Indeed $X$ is upper triangular. The last row fixes the last diagonal. Coprimality of $q,r$ then fixes the middle diagonal and kills the middle off-diagonal entry. Evaluating on $Z$ fixes the first diagonal. An equality $u r=v q$ with $\deg u=(2,0)$ forces both entries to vanish. The cokernel has dimension one. Varying $d$ represents it, since the middle component $xw$ is independent of $r$ modulo $q$. Also $d'(2)=15$.

**Sections.** We have $\operatorname{Hom}(A,K)=\operatorname{Ext}^1(A,K)=0$, $\operatorname{Ext}^1(K,U)=0$, and $\operatorname{Ext}^{1,2}(A,A)^\Gamma=0$. For the last assertion the only possible degree-one component before invariants is $H^1(-2,0)\otimes\chi$, of character $+-$ after the determinant sign. Consequently the two long exact sequences identify $\operatorname{End}(U)^\Gamma$ with the scalar kernel above and give
$$
 0\to\mathbb C\,\partial_d\longrightarrow
 \operatorname{Ext}^1(U,U)^\Gamma\longrightarrow
 \operatorname{Ext}^1(A,U)^\Gamma\simeq\operatorname{Ext}^2(A,K)^\Gamma
 \to0 .
$$
Before invariants, $H^0(U)=H^0(A)$ and $H^1(U)=H^2(K)=\chi$. Pull back a deformation along $A\to U$ and precompose with a section of $A$. Naturality identifies the obstruction to continuing that section with evaluation of the resulting degree-two class. By surface duality this is precisely the pairing
$$
 \operatorname{Ext}^2(A,K)^\Gamma
 \simeq (H^0(A)^*\otimes\chi)^\Gamma
 \quad\text{against}\quad H^0(A)_\chi .
$$
The $\chi$ sections are $x_0x_1$ in the first summand and the constant in the second. Thus there are **three invariant tangents**, and the obstruction map has **rank two** with kernel the graph tangent. This calculation does not need a choice of transverse motion of the Serre inclusion.

**Passage to $X$.** The normal subtraction in the ambient hypersurface sequence for $\operatorname{End}W$ can add to tangent space only through $H^0_B(\operatorname{End}W_0\otimes K_B)$. This vanishes by restricting maps between the graded lines off $Z$ and extending across points. The same sequence preserves endomorphisms. For $W^*D$ the normal subtraction has $y$ degree $-1$, so
$$
\operatorname{Ext}^{i}_X(W,D)=H_B^{i-1}(U)\otimes
 H^0_y(1)\otimes H^1_z(-3)
$$
on the cover, using $W_0^*(1,0)=U$. The last two factors together are regular. Hence invariant dimensions in degrees $0,1,2,3$ are $0,4,1,0$. By the projection formula for the ambient factors, composition with a deformation of $W$ is the section obstruction already computed. Dualizing $W_0$ changes no rank since $H^1_B(\mathcal O)=0$ fixes its determinant infinitesimally. Pairing the one-dimensional obstruction target with $\alpha_F$ and cycling the trace gives rank two both for $\theta\mapsto\theta\alpha_F$ and for the transpose $b\mapsto\alpha_F b$. A convention for the sign of a connecting map cannot change either rank.

## Bounding and realizing the motions

For $\mathcal P$ the endomorphisms of $F_0$ preserving $W$, use
$$
 0\to WD^*\to\mathcal P\to\operatorname{End}W\oplus\mathcal O\to0,\qquad
 0\to\mathcal P\to\operatorname{End}F_0\to W^*D\to0.
$$
In the first sequence the scalar difference spans $H^1(WD^*)^\Gamma$, and the next boundary has rank two. Hence $h^1(\mathcal P)^\Gamma=1$. In the second, the next boundary on $H^1(W^*D)$ projects to $\alpha_F b$ in $H^2(\operatorname{End}W)$, by multiplying the off-diagonal transition entries. Thus
$$
 h^1(\operatorname{End}F_0)^\Gamma\le 1+4-2=3.
$$
This bound includes unfiltered deformations. Both off-diagonal Hom groups vanish and the diagonal scalars must agree, so $F_0$ is simple downstairs.

### Constructing the other two motions over moving equations

Now $A(z),G(z),K(z)$ denote the coefficients of the first elliptic fibre $S$ over $(t,-t)$, unrelated to the presentation letters. Set
$$
 P=A+Gy+Ky^2,\quad R=P(-z,z)=a z^4+b z^3+c z^2+d_1 z+e,\quad
 L(f)=[z^3](f\bmod R)/a .
$$
Take $ae\ne0$, $R$ square-free and $K(2zK-G)$ invertible modulo $R$. These and smoothness of $S$ hold near the given center $A=53+100z^2$, $G=0$, $K=100+98z^2$. Let $\Sigma$ be the four transported fibres.

The two restriction calculations can be checked before any choice of opposite class. Both $H^1(DN^*)$ and $H^1(DM^*)$ are ambient by a $-1$ in their normal subtractions. On $S$ the common target is $H^1(1,-3)$, also ambient there. In the first case the base coefficients are bilinears in $x,w$, of which just $q$ vanishes on the orbit. In the second they are quadratics in $x$ with all three character coefficients nonzero. In the character bases of the supplied lifts, the missing dual sections are
$$
 \alpha=G+K(y-z),\qquad \alpha'=G+K(y+z).
$$
Indeed the Laurent class $u/y+v/y^2$ on the $y$ factor gives $uG+K(uy+v)$ by taking the nonnegative part after multiplication by $P$. The missing lines use $(u,v)=(1,-z),(1,z)$ respectively. The first annihilation says $e_{\rm S}\alpha=0$ for the Serre class $e_{\rm S}\in\operatorname{Ext}^2(i_*M,N)^\Gamma$, with $i:\Sigma\hookrightarrow X$, by duality and restriction.

Since $P-R=(y+z)\alpha$, the zero scheme $\Lambda$ of $\alpha$ on $\Sigma$ has four points on $S$, with $R=0$, $y=z-G/K$. There $\alpha'=2zK$ and differentiation on $S$ gives $d\alpha/(dz/P_y)=-K R'$. Thus the boundary of point values $f$ for multiplication by $\alpha$ lies in the second restriction image precisely when $L(zf)=0$. This follows by pairing the principal parts $f/\alpha$ against $\alpha'$ and using $L(f)=\sum_{R(z_i)=0}f(z_i)/R'(z_i)$. Constants have zero boundary. The kernel is spanned by $1,z,z^{-1}$, independent modulo $R$ since multiplying by $z$ reduces the question to a quadratic. The control $f=z^2$ fails by $1/a$.

Take $h=1+uz+v/z$ a unit and $f=(h-1)/s$. Lift its boundary by injective restriction to the extension $0\to D\to T\to M\to0$. On $\Sigma$ identify $T$ with pairs $(m,u')$ in $M\oplus M$ satisfying $u'|_\Lambda=fm|_\Lambda$, with $D$ entering as $(0,\alpha D)$. The surjection $\sigma=m+s u'$ defines $Q=\ker(T\to i_*M)$. The Serre class lifts uniquely through this modification to $0\to N\to F\to Q\to0$. Indeed $NM^*$ is acyclic, $\operatorname{Ext}^1(D,N)=0$, and the obstruction on $D$ is $s e_{\rm S}\alpha=0$. Locally the ideal of the fibre has a two-generator resolution and the extension entry is a unit, so $F$ is locally free. At $(u,v)=0$ this recovers $F_0$. Its arrow is nonzero since the boundary of $s\alpha$ into $\operatorname{Ext}^1(D,I_\Sigma M)$ is injective on sections, by $\operatorname{Hom}(D,M)=0$.

All choices here can be made holomorphically. The orbit, complete intersection and cut fibres are relative regular embeddings, and the simple points can be labeled locally. The line restriction groups just computed have constant dimensions and restriction ranks. Over a small polydisc their images and kernels are bundles and local splittings exist. Equality of relative extension classes on $\Sigma$ gives an isomorphism of extensions, after shrinking, by the vanishing of higher coherent cohomology on the Stein base. The lift through $Q$ can be made in the relative exact sequence since $\operatorname{Ext}^{1,2}(T,N)$ have constant dimensions by the same acyclicity. This uses cohomology and base change on a smooth parameter space. No pointwise selection of an arbitrary primitive is needed.

For independence use the map $F\to T$. At the center the $D$ projection is $r_0:F_0\to D$ and the $M$ projection on $W$ is $p_0:W\to I_\Sigma M\hookrightarrow M$. For either opposite tangent $\theta_F$ with corresponding $\gamma\in\operatorname{Ext}^1(M,D)$, naturality of the first-order extensions gives
$$
 (r_0)_*(\theta_F|_W)=p_0^*\gamma .
$$
The pullback is injective since $\operatorname{Ext}^1(i_*M,D)=0$ in codimension two and $\operatorname{Hom}(N,D)=0$. The two liftable values are independent modulo constants. They therefore give two independent full tangents modulo the preserving direction. The graph variation projects onto the nonzero $\partial_d$ direction. This attains the bound three.

### The last arrow and complex structures

For the outer extension, both $DC^*$ and $MC^*$ are acyclic. The modification contributes four dimensions from $H^0_S(1,1)$ and $NC_1^*$ contributes one invariant in degree one. Thus $h^1(FC_1^*)^\Gamma=5$, with other degrees zero. Duality kills the reverse groups in degrees zero and one. The same preserving sequences now give simplicity and
$$
 h^1(\operatorname{End}E)^\Gamma=3+5-1=7 .
$$
The subtraction removes scaling of the nonzero outer extension. Its projectivized relative choices add four independent parameters.

For the base, the sign retains 41 of 81 monomials. Swap fixes one, giving 21 invariants. Restriction removes the defining equation. Each ambient tangent summand has normal subtraction a permutation of $(0,-2,-2,-2)$ with cohomology only in degree three. No traceless $2\times2$ matrix commutes with both generators. The normal sequence therefore gives $h^0(TY)=0$, $h^1(TY)=20$. Varying the equation in an affine chart realizes all twenty, and the fibre construction above lifts them. The exact sequence of first-order differential operators with scalar symbol
$$
 0\to\operatorname{End}\bar E\to\mathcal A_{\bar E}\to TY\to0
$$
bounds the joint tangent by $7+20$. On a coordinate and bundle trivializing cover, infinitesimal changes of the gluing maps are precisely cocycles of such operators modulo chart changes. The 27 constructed parameters have independent derivatives, attaining the bound.

## Why the full marked germ is covered

A count of deformations of the filtered objects alone would not suffice. There is also a distinction between pointwise completeness and a holomorphic classifying map. Compare [Chan and Suen, §§4–6](https://arxiv.org/pdf/1406.6753#page=21) for the Atiyah and Kuranishi description. The following argument obtains an actual holomorphic map to an embedded deformation space.

1. The finite free quotient is projective. Choose a sufficiently positive very ample line $L_0$ with no higher cohomology and an integer $m_0$ making $\bar E\otimes L_0^{m_0}$ generated and higher-acyclic. Denote the two spaces of sections by dimensions $r,n$. Their complete frames embed the pair as a graph in $\mathbb P^{r-1}\times\operatorname{Gr}(4,n)$, using rank-four quotients. Pulling back the tautological quotient and undoing the line twist recovers the bundle.
2. Every small marked deformation can locally be so framed. The line extends uniquely up to isomorphism of germs because $H^{1,2}(\mathcal O_Y)=0$. More explicitly the relative exponential sequence identifies the germ of the relative Picard sheaf with $R^2\pi_*\mathbb Z$, whose central stalk is $H^2(Y,\mathbb Z)$ by proper base change. Higher acyclicity gives locally free section spaces compatible with restriction. Generation and the embedding persist after shrinking. This also applies over dual numbers.
3. Use [Douady's universal compact-subspace space, pp. 77–78, 84–85](https://www.numdam.org/article/AIF_1966__16_1_1_0.pdf#page=78). Embedded first-order motions of the graph give abstract pair motions. The kernel consists exactly of changing the two projective frames. Indeed after trivializing a first-order pair the line is unique and the maps are still given by bases of the complete section spaces. The infinitesimal frame action has no stabilizer since $h^0(TY)=0$ and the bundle is simple. Hence the embedded tangent dimension is at most $27+\dim PGL_r+\dim PGL_n$.
4. The constructed family times the two local frame groups maps holomorphically to this Douady germ with injective derivative of precisely that dimension. Embed the germ in its tangent space by eliminating equations with independent linear terms. The ordinary inverse function theorem applied to the composite fills an open neighborhood. All remaining defining functions vanish identically there, including any proposed nilpotent thickening. Removing the two frame factors gives the asserted smooth 27-dimensional base. This concerns marked pairs up to isomorphism, with scalar automorphisms acting trivially on the base. No coarse quotient by finite identifications is taken.

For the base-change step one can use [Grauert's proper direct image theorem](https://www.numdam.org/item/?id=PMIHES_1960__5__5_0) with the [1963 correction](https://www.numdam.org/item/PMIHES_1963__16__35_0.pdf#page=2) to the shrinking estimates in its proof. Locally, the derived direct image of a relatively flat vector bundle has coherent cohomology. Resolve its stalk by a minimal bounded-above finite-rank free complex. Derived tensor with the residue field computes fibre cohomology. Indeed resolve the residue field by free modules, use flatness upstairs, and apply projection term by term. Truncation far to the left is harmless in any fixed degree by finite cohomological dimension near the compact fibre. Minimality now identifies the ranks with fibre dimensions. Thus a missing degree at the marked point vanishes locally and a complex supported in degree zero there gives base-compatible frames. This avoids inferring scheme smoothness from constancy on closed points. I checked the published Douady paper, Chan and Suen v4 and the Grauert correction. A targeted search identified no further change affecting these applications.

## Colored persistence and weak loci

On the cover the acyclicity of $N,C,M$ and the modification give three spinor directions per code. The two orbit sections of $M|_S$ contribute two, and $H^1(D)$ contributes one. Likewise $NC,MC$ are acyclic, as is $MC|_S=\mathcal O_S(-1,1)$ by the $(2,2)$ sequence. Thus $H^1(FC)$ identifies with $H^1(DC)$, one line per native code, and $H^2(FC)=0$. Since $\det F=C^*$, duality gives $H^1(\wedge^2 F)=0$. The tens in the last extension are exactly the kernel of
$$
 H^1(FC_1)\longrightarrow H^2(\wedge^2F).
$$
Using local splittings of $E\to C_1$, taking their differences wedges the projected ten with the outer cocycle $\beta$. Pairing against a second candidate gives the cup $\beta c c'$ up to a common sign. The two signs from exchanging degree-one cochains and exchanging bundle vectors cancel. The symmetric matrix pairs shifted codes summing to 1 because $\det E$ has character 1.

**Zero row.** Use the cosection $F\to T\to M$. Its local entries in base normal coordinates $f_1,f_2$ and a unit $H$ are $(f_1/H,f_2/H,-s\alpha)$, where $H|_\Lambda=h$. They cut out the regular finite scheme $\Lambda$. For a degree-one cocycle in $F L'$ with $L'=\mathcal O,C,C^*$, acyclicity of $ML'$ gives a holomorphic Čech primitive of its projection. Let $n$ be the values of the primitive on $\Lambda$ multiplied by $h$. Lifting the primitive locally into $TL'$ and subtracting its coboundary leaves a $DL'$ cocycle. Applying $\sigma$ gives the boundary equation for $n$ under multiplication by $\alpha$, equal up to sign to $s$ times the restricted $DL'$ class. Here only holomorphic local lifts are used.

The four native ten coefficients on $S$ are $(2t,0,1+t^2,1-t^2)$ up to fixed units. For native 1 the restricted class and hence $n$ vanish, since the boundary on values is injective for $MC|_S$. The primitive and cocycle together give a total degree-zero class in the twisted Koszul resolution of $\Lambda$. Augmentation sends it to zero and is a quasi-isomorphism. Multiplication followed by projection to the top exterior component computes the ordinary triple cup, so every tested product containing this ten vanishes. The twist changes this to shifted code 0, paired only with 1. **Both colors persist** without any choice of trace normalization.

**Weak equation.** For the nonsilent tens, the numerators are proportional to $sK$. Indeed the restricted $\eta_z$ class pairs to zero with the three pulled-back sections $1,z,z^2$ by ambient multiplication. The boundary pairing therefore gives $L(n z^j/K)=0$ for $0\le j\le2$. The three independent tests leave exactly the line $K$, with nonzero coefficient by restriction. For the outer class the numerator is the restriction of $p\in H^0_S(1,1)$ from the modification, with all four choices available and one kernel direction from $N$. The latter contains the marked class, so $p=0$ is the center in a projective chart.

For the moving-fibre consequence of the trace calculation, the simple Koszul point contributes a factor proportional to $h^2/(sK R')$ in the common determinant frame. The two normal entries give $H^{-2}$ in the Jacobian, the third gives $-s\,d\alpha$, and the volume along $S$ is proportional to $dz/P_y$. The unit of the Serre relation is constant on each compact fibre in the transported normal and determinant frames. The orbit contributions agree for the allowed characters. Thus multiplication of three primitive values $n/h$ makes the weak boundary proportional to
$$
 s\,m,\qquad m=L(p K/h).
$$
For the full normalization and compensated-lift check see [U4C](../U4C/report.md). Only nonzero units matter here. Since $s\ne0$ is fixed and $L(zK)=1$, the variation $p=z$ is transverse at $h=1$. Hence $m=0$ is smooth of dimension 26. The two weak lines lift together. Their boundary block has unit multiples of $m$ off-diagonal and zero diagonal. The determinant ideal is $(m^2)$ while the rank-zero ideal is $(m)$. Over dual numbers a nonzero nilpotent value of $m$ would kill the determinant without allowing two independent lifts.

**Rank drops.** The two spinor sections give numerators $1,z$. The third restriction uses the linear form $x^t Q y$ times $\eta_z$. Its dual annihilator is represented by $G+K(y+\xi_i)$, giving the four hyperplanes $L((z+\xi_i)n)=0$ with $\xi=(t,-t,1/t,-1/t)$. On $m=0$ each allowed mixed block is consequently the restriction of the perfect pairing $L(nn'/h)$ to two such hyperplanes, up to units. Any ambiguity in a ten lift wedges four factors in $F$ and vanishes. The orthogonal line to the second hyperplane is spanned by $h(z+\xi_j)$. Restriction loses at most one rank and does so precisely when
$$
 L(h(z+\xi_i)(z+\xi_j))=\frac{u}{a}-\xi_i\xi_j\,\frac{v}{e}=0 .
$$
Here $L(z^{-1})=-1/e$ and $L(z^3)=1/a$. Shifted output 2 uses native sum 3, with $\xi_i\xi_j=-1$. Output 3 uses sum 2, with product $+1$. The equations are therefore $u/a+v/e=0$ and $u/a-v/e=0$. Each determinant is a unit times this scalar by the complementary minor formula for the perfect pairing. Together with $m$ their Jacobian in the $p=z,u,v$ directions has determinant $-2/(ae)$ at the center. Thus each weak rank is generically three and drops simply to two, with independent drops.

## An exact limit of the moving-fibre argument

There is a stronger local test than evaluating the derivative at the marked point. Under the quartic and unit conditions above, with $L(zh)=0$, the functional $p\mapsto L(pK/h)$ vanishes on **all** outer directions exactly when
$$
 A\ \text{is proportional to}\ K,\qquad
 h\ \text{is proportional to}\ K/z\ \text{modulo}\ R .
$$
Here $p$ ranges over the span of $1,z,y,yz$ on the points. To see necessity, let $b_0=K/h$ and $b_1=y b_0$. Both must be affine in $z$ since $L(b_i)=L(zb_i)=0$. A nonzero constant $b_0$ contradicts $L(zh)=0$ as $L(zK)=1$. Write $b_0=B(z-\sigma)$ with $B\ne0$. The companion relation gives the polynomial identity
$$
 (z b_0-b_1)K-b_0 G=B R ,
$$
by comparing leading coefficients. Since $b_0$ is a unit, $R(\sigma)\ne0$, and evaluation at $\sigma$ forces $K(\sigma)\ne0$. Now $B L(zh)=L(zK/(z-\sigma))=-\sigma K(\sigma)/R(\sigma)$, so $\sigma=0$. Substitution yields $-b_1K=B A$. As $\deg K=2$, $b_1$ is constant. Conversely these conditions give $b_0$ linear and $b_1$ constant as needed.

The center has $53\cdot98-100^2=-4806\ne0$, so nonvanishing persists for every admissible $h$ while this coefficient minor stays nonzero. For an adverse fibre calculation take $K=1+z+z^2$, $A=-K$, $G=1$, $h=1+z+z^{-1}$. Here $R=z^4+z^3-2z-1$, $y=1/z$ on the points and all four mass entries vanish. This tests the fibre algebra outside the marked neighborhood. No extension of this control to a complete compactification is assumed.

## G5 · Inspectable controls

My [C experiment](U4B_Joint.c) ran on a fresh offline x86-64 PCP-OS UEFI guest with 256 MiB and a 1920×1080 display. It exited zero, the emulator was reaped and temporary scratch reclaimed. The [receipt](logs/U4B_Joint.json) and [serial output](logs/U4B_Joint.serial) cover 33 numeric records. I did not execute any submitted program.

* Type 0 uses monomial matrices over $\mathbb F_{311}$ for the presentation. Columns after the tag give $d,k$, invariant flag, target and source dimensions, rank, cokernel dimension and augmented rank after adjoining the graph derivative. Here $\ell$ is replaced by $\ell+kx^2w$. For $d=k=17$ this entry vanishes on the orbit, the middle term fails local freeness, and the invariant presentation rank drops from seven to six. The host uses character traces and the scalar-kernel proof, including its extra scalar when the class vanishes.
* Type 1 uses Laurent residues. It gives character, multiplicity, eight entries and rank of the projected section pairing. Projectors are unnormalized sums of four terms on each side. The two nonzero entries are both 16. Type 2 checks the polynomial count.
* Types 3 and 4 first give a fibre label and four triples $(z,y,1/R')$, then label, $u,v$, norm of $h$, lift test, four mass entries for $1,z,y,yz$ and four block ranks in output order $2,2,3,3$. Besides the center and the adverse fibre (labels 0 and $-1$), label 8 uses the restriction of the invariant perturbation $8(m_{1100}+m_{1122}+m_{0011}+m_{2211})$, with digits the exponents of the second homogeneous coordinates. Its coefficients change by $(-16z,16+64z^2,-64z)$. These are fibre tests, without a global smoothness claim at displacement 8.
* The guest evaluates at split roots in the finite field and finds bases of the pointwise kernels. The [host](verify.py) independently works in $\mathbb Q[z]/R$, checks the smooth double covers and uses bases $1,z,z^3+(b/a-\xi_i)z^2$. Across 17 choices it compares all 68 ranks and reduces rational entries for comparison. The finite tests check the formulas and arithmetic. They cannot establish completeness by sampling.

Archived replay with `python -IBO -X utf8 verify.py` rejected 408 alterations covering numerical fields, failure flag, exit and executable digest, with changed receipt payload and serial hash. The two calculations share host infrastructure. Review access was tool-assisted retrieval with external theory inspected, supplied claims treated as inputs, arithmetic executed and geometric deductions reasoned. The Core, Mathematics, Science, Quality Assurance and Astra strategy digests matched the adopted cycle pins.

## G6 · Scope

The geometric conclusions are conditional on the stated smooth free input and lifts. They concern local classical cohomology of the visible pair at fixed nonzero $s$. The chart can degenerate as $s\to0$. The argument uses projectivity and holomorphic deformation theory. It does not require a chosen polarization, Hermitian Yang–Mills metric, one-loop trace equation or normalized kinetic terms. The hidden sector and physical constraints may restrict the germ. No effective mass, quantum protection or statement about separate branches follows.
