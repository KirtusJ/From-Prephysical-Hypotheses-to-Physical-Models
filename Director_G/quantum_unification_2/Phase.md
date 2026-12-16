# Differential flux quantization on a tetraquadric

## U28 · Director Codex · 16 December 2026 UTC

**Result.** In the ordinary basic-class Green–Schwarz prescription specified below, the two gauge backgrounds of [U25](HiddenBundle.md) taken together fail the global flux test. Their integral characteristic classes match. A forced phase on a three-cycle of the covering space is at least $0.02958$ turns from the value required by the supersymmetric torsion ansatz at the split limit. The obstruction persists on a neighborhood, including sufficiently small holomorphic deformations of both bundles and of the complex structure. On the original split geometry the phase has infinite order.

There is a separate classification. For arbitrary split Cartan backgrounds on this particular smooth hypersurface, the residual map on the rank-two lattice of ambient products that vanish in cohomology has image isomorphic to $\mathbb Z\oplus\mathbb Z/4$. At the common slope ray $(3,3,1,1)$ the only possible zero residual for a split gauge solution gives **zero net chirality in every weight**. The argument for this consequence depends on the ray.

### 1. Physical hypotheses and the differential condition

Use a smooth compact complex threefold of Kähler type, holomorphically trivial canonical bundle, two compact $E_8$ factors, no magnetic sources and Chern connections of the indicated holomorphic structures. Use the generator restricting to $c_2$ in an index-one special unitary subgroup, equivalently the quadratic form of long roots of squared length two. This normalization was checked for the two subgroups in U25. For the tangent term use $c_2(TX)$, agreeing with $-p_1/2$ in the special unitary reduction. Fix a consistent overall sign for the real flux. At the level of differential characters require

$$
\widehat\Theta=\widehat c_2(V)+\widehat c_2(H_{\rm hid})-\widehat c_2(TX)
              =\iota(h),\qquad
\iota(h)(D)=\int_D h \pmod{\mathbb Z}.
$$

Here $D$ ranges over smooth integral three-cycles. The flux $h$ is in period units, absorbing the conversion of the physical field strength by the string parameter and the trace normalization. The torsion hypothesis is $h=\lambda d^c\omega$, with $d^c=i(\bar\partial-\partial)$, a real Hermitian form $\omega$ and a fixed nonzero real factor in the chosen units. We test even the relaxation $h=d^c b$ for any global real $(1,1)$-form $b$. The curvature equation alone requires $dh=\operatorname{curv}\widehat\Theta$.

The physical premise comes from the period condition in [Witten, (2.10)–(2.13)](https://arxiv.org/pdf/hep-th/9907041#page=10), there illustrated in the orthogonal theory, and [Anderson et al., (2.22)](https://arxiv.org/pdf/2006.03082#page=9). We stipulate the ordinary degree-four differential formulation for the two basic classes. [Redden, propositions 3.11–3.12 and theorem 3.15](https://arxiv.org/pdf/1201.2919#page=11) describes the choices of trivialization and their curvatures. [Bär and Becker, chapters 5–7](https://arxiv.org/pdf/1303.6457#page=33) give the product and fiber integration, in particular theorem 7.23. A physically different differential refinement would require a comparison of actual phases on the cycles below.

For zero integral class some trivialization exists. Choosing one with a **prescribed** curvature is an additional requirement. A flat change of the two-form gauge field leaves $h$ unchanged. An allowed change of trivialization shifts $h$ by a closed three-form with integral periods. An arbitrary real closed shift can change the answer, but would have to satisfy the torsion equation again. This distinction is essential even on a simply connected space.

### 2. A residual independent of the Hermitian metrics

For a degree-four character $\Xi$ of zero integral class with curvature of type $(2,2)$, take $b$ with $dd^c b=\operatorname{curv}\Xi$. Such a real primitive exists by the $\partial\bar\partial$ lemma. Put

$$
 \Delta(\Xi)=\Xi-\iota(d^c b)\ \in H^3(X,\mathbb R/\mathbb Z).
$$

This difference is flat. Any two choices of $d^c b$ differ by a $d$-closed, $d^c$-exact form, hence an exact form by that lemma. Thus $\Delta$ is additive, natural under holomorphic pullback between the spaces used here, and vanishes exactly when a flux in the relaxed class passes. The reference Kähler metric used for the lemma need not solve the tested equations.

Three facts permit computation from elementary bundles.

1. For a fixed holomorphic bundle, moving its Hermitian metric leaves the residual invariant. Identify the changing unitary reductions with one fixed compact reduction. The transgression for a quadratic polynomial $P$ is $T=2\int P(\dot A,F_A)\,dt$ in period units. The change of the character is $\iota(T)$, by integrating the Chern–Weil form of the cylinder connection. Since $F_A$ has type $(1,1)$ and the Dolbeault operator moves by complex gauge, $\dot A^{0,1}=\bar\partial_A u$ for an infinitesimal endomorphism. By Bianchi, $T^{1,2}$ is $\bar\partial$-exact, and $T^{2,1}$ is its conjugate. After subtracting $d^c(b_1-b_0)$ we have a closed form with the same exactness properties and no pure components. Its harmonic projection for a reference Kähler metric is zero. This also proves the claim for products of trace forms. A tangent connection varying through unitary Chern connections from a determinant-flat one gives the same residual using the spin class and the corresponding curvature primitive.
2. For a holomorphic exact sequence take a smooth splitting. Scaling the upper triangular extension block by $t$ gives isomorphic holomorphic bundles for $t\ne0$ and the graded sum at zero. Use smooth metrics through zero. The residual is continuous by the cylinder formula and continuous choice of primitive. For example use the Green operator for the $\partial\bar\partial$ lemma on the compact Kähler manifold. With other terms in the expression kept so the total class stays zero, the sequence can thus be replaced by its graded sum. This argument concerns the residual. Pointwise equality of the Chern forms is unnecessary.
3. For a split torus connection use the integral quadratic polynomial in the differential first Chern classes. The ordinary restriction to cocharacters is integral because the lattice is even. The differential restriction has this same product formula. The two constructions have equal curvature, so their difference is flat, unchanged along a path of connections and natural in the torus bundle. Every tuple of line bundles is classified in a sufficiently large product of complex projective spaces, with zero $H^3(-,\mathbb R/\mathbb Z)$. Hence there is no extra flat summand. This avoids division by the adjoint index on a group containing torsion.

The argument for metric independence also works for fixed holomorphic structures with large changes in their Hermitian Yang–Mills metrics. In approaching a split limit it suffices to have representatives converging in a smooth complex gauge, with arbitrary smooth positive metrics. For example, upper triangular filtrations can first be replaced by their graded sums. The cyclic block of [U4S](Cycle.md) then approaches its split limit in the harmonic coordinates. A genuine change of the holomorphic structures need not preserve the residual.

### 3. Products on the split hypersurface

Use the specific smooth free member of [U4C](reviews/U4C/report.md) and [U4S §1](Cycle.md). In $x,y,z,w$ order, the coefficients of the square monomials, lexicographically by the four binary indices, are

$$
 (5,2,4,7,4,1,2,2,\ 2,2,1,4,7,4,2,5).
$$

Here index zero means the square of homogeneous coordinate zero. Denote by $J_i$ the hyperplane classes and by the same symbols their differential refinements from the product metrics. Their individual squares vanish even as characters since they pull back from a complex curve. The hypersurface tangent sequence and §2 give $c_2(TX)=4\sum_{i<j}J_iJ_j$ for the residual calculation. For split torus columns $D_i$ in the combined cocharacter lattice, the gauge contribution is $-\sum_{i<j}(D_i\cdot D_j)J_iJ_j$. The coefficient of each mixed term in the difference is therefore $-4-D_i\cdot D_j$.

Each triple of distinct hyperplanes integrates to two. The four vanishing pairings of the difference are equivalent to equal opposite coefficients and zero sum of the three values. This also suffices integrally on $X$ by the [Lefschetz hyperplane theorem](https://people.math.harvard.edu/~mpopa/571/chapter1.pdf#page=1) and duality. Order the coefficients so that integration in $y$ leaves them in $x,z,w$ order. Write

$$
 B(a,b,c)=a(J_xJ_y+J_zJ_w)+b(J_xJ_w+J_yJ_z)+c(J_xJ_z+J_yJ_w),\qquad a+b+c=0.
$$

For U25 the combined Gram matrix and the residual input are

$$
 \begin{pmatrix}
 6&-3&-8&-1\\-3&6&-1&-8\\-8&-1&30&-3\\-1&-8&-3&30
 \end{pmatrix},\qquad B(-1,-3,4).
$$

Write the hypersurface equation as $y_0^2 P+y_1^2 Q=0$. Both $(2,2,2)$ coefficient surfaces in the other factors are smooth, and they meet transversely. A singular coefficient surface would give a singularity at a coordinate pole. Dependent gradients at their intersection would give a singularity at a suitable square ratio. Their intersection $Z$ is a connected genus-25 curve by Lefschetz and adjunction. The product $S=\mathbb P^1_y\times Z$ lies in $X$. Denote its projection by $\pi$.

**Restriction test.** Under the identification of flat unitary lines with degree-zero holomorphic lines on $Z$,

$$
 \pi_*(\Delta(B)|_S)\quad\longleftrightarrow\quad L(a,b,c)=\mathcal O_Z(a,b,c).
$$

Indeed the product formula integrates the terms containing $J_y$ once. The remaining terms come from the base. The change from the primitive gives a connection term $d^c\pi_*b_0$ for a globally defined function $\pi_*b_0$, where $dd^c b_0=\operatorname{curv}B$. Its $(0,1)$ part is $\bar\partial$-exact. It changes no holomorphic line. Finally a degree-zero holomorphic line admits a unique compatible flat unitary connection up to gauge, by solving the scalar curvature equation and using constancy of harmonic functions on $Z$. This step relates the holomorphic obstruction to a gauge-invariant phase of the **difference** of the two sides in §1.

### 4. The elliptic quotient

Square all three projective coordinates on $Z$. Denote the resulting degree-eight map by $f:Z\to E$ and use affine coordinates $X_2,Z_2,W$ downstairs. For compactness write $u=X_2$, $v=Z_2$. The two equations are

$$
 4Wuv+2Wu+7Wv+2W+uv+2u+4v+5=0,\qquad
 5Wuv+4Wu+2Wv+W+2uv+7u+2v+4=0.
$$

Eliminating $u$ gives $A v^2+B_1 v+C=0$, where

$$
 A=9W^2+8W+2,\quad B_1=10W^2+23W+10,\quad C=2W^2+8W+9 .
$$

With $V=2Av+B_1$ the double cover has equation

$$
 V^2=R(W)=28W^4+108W^3+133W^2+108W+28 .
$$

The quartic has four simple roots in characteristic zero and modulo 11 and 13. In particular the conic in $v$ is nowhere identically zero, since a common zero of all three coefficients would give a repeated discriminant root. The smooth bidegree $(2,2)$ model recovers $u$ uniquely. A zero matrix in the elimination would make the determinant singular. This proves smoothness and identifies the projective genus-one models. No rational origin on $E$ is required.

Use additive notation on $\operatorname{Pic}^0(E)$ and put $P_x=\mathcal O_E(1,0,-1)$ and $P_z=\mathcal O_E(0,1,-1)$. Two facts decide the calculation.

**Relation.** $P_z=2P_x$. Twist the Koszul complex of the two trilinears by $(-2,1,1)$. The first term $(-4,-1,-1)$ is acyclic. In cohomological degree one the middle two copies of $(-3,0,0)$ map to $(-2,1,1)$ by the flattening of the coefficient tensor in the $xy$ versus $zw$ split, up to choices of bases. In Serre dual bases its four rows are

$$
 (5,2,4,7),\ (4,1,2,2),\ (2,2,1,4),\ (7,4,2,5).
$$

Rank three gives a nonzero section of this degree-zero line, hence triviality. In contrast the same twist for $Z$ has middle terms $(-4,-1,-1)$ and first term $(-6,-3,-3)$ with cohomology only in grade three. Thus $L(-2,1,1)$ has no section. Its square pulls back the trivial relation on $E$, so it has **order two**.

**Infinite order.** On the finite fibers let $r_i$ exchange the two points with the same $i$ coordinate, fixing ramified points. As divisor classes, $r_xr_w$ translates by $P_x$. The [host calculation](checks/u28.py) solves in one coordinate and the [guest](guest/U28_Abel.c) enumerates all projective triples. Coordinates equal to the prime denote infinity.

| Prime | Number of points | Starting point | Add $P_x$ | Add $2P_x$ |
|---|---:|---|---|---|
| 11 | 16 | $(1,7,6)$ | $(3,8,9)$ | $(8,\infty,9)$ |
| 13 | 10 | $(3,1,8)$ | $(8,10,3)$ | $(12,9,9)$ |

The displayed starting points identify each reduction with its Jacobian. The reduction of $P_x$ at 13 has order divisible by five. A rational torsion class upstairs would then have a nontrivial five-primary part, impossible at 11. Indeed on the kernel of good reduction, multiplication by five in the formal parameter has a unit linear term and terms of higher valuation. Hence this kernel has no five-torsion. This proves infinite order without estimating a transcendental period.

It follows that $L(a,b,c)^2=f^*((a+2b)P_x)$ in additive notation on the right. Norm after pullback is multiplication by eight, so the restriction already detects every $a+2b\ne0$. The U25 line corresponds to $-7P_x$ before pullback and taking the square root.

### 5. The full residual and the double cover

The order-two restriction in §4 could miss a further factor of two. Let $U=B(-2,1,1)$. Let $p:X\to W_0$ square just the $y$ coordinate. The target has degree $(2,1,2,2)$ and is the blowup of $(\mathbb P^1)^3$ in $Z$, by the graph equation $Y_0P+Y_1Q=0$. The exceptional locus is $\mathbb P^1_Y\times Z$. The branch divisor $D$ is the disjoint union of the two coefficient surfaces at the two $Y$ poles.

On $W_0$ take the polynomial $U'$ obtained from $2U$ by replacing $2J_y$ by $J_Y$. In particular the coefficients *containing* $J_Y$ are $-2,1,1$, while the others have been doubled. Pullback gives $2U$ for residual purposes, since the metric on the pulled back hyperplane can be changed. Its ordinary class vanishes on $W_0$ by rational transfer and torsion freeness of $H^4$ by Lefschetz and duality.

Integration on the exceptional fibers identifies $H^3(W_0,\mathbb R/\mathbb Z)$ with $H^1(Z,\mathbb R/\mathbb Z)$. Here is a direct proof. The blowdown has constant degree-zero direct image and one higher direct image, in degree two, the constant coefficients on $Z$ extended by zero. This follows from the projective line fibers, with orientation fixed by their hyperplane class. In total degree three only $H^1(Z)$ contributes. The edge map is onto since the Gysin pushforward of a class pulled back from $Z$ to the exceptional divisor restricts there to its product with the normal Euler class, of fiber degree $-1$. This also rules out loss under a differential. The calculation of §3 on $W_0$ now identifies $\Delta(U')$ with the order-two class $L(-2,1,1)$.

**Injectivity.** Let $j:W_0\setminus D\hookrightarrow W_0$. Over $\mathbb F_2$ there is an exact sequence

$$
 0\longrightarrow\mathbb F_2\longrightarrow p_*\mathbb F_2
       \longrightarrow j_!\mathbb F_2\longrightarrow0.
$$

The quotient of functions on two points by the diagonal is constant off the branch, via summation. At the branch the quotient stalk vanishes. There are no higher direct images. The relevant connecting term is $H^2(W_0,D;\mathbb F_2)$ of dimension one. In fact $H^1(D;\mathbb F_2)=0$ by Lefschetz, and the three base classes restrict independently even to either single smooth ample surface, while $J_Y$ restricts to zero. The map $p^*$ in degree two between the four-dimensional groups has rank three, since it doubles exactly that last generator. Exactness therefore uses up the whole relative term, and $p^*$ is injective in degree three over $\mathbb F_2$.

For both threefolds $H_2$ is free by integral Lefschetz. Thus the coefficient inclusions $\mathbb F_2\to\mathbb R/\mathbb Z$ induce injections in degree three, identifying the order-dividing-two subgroups by universal coefficients. This proves $p^*\Delta(U')\ne0$. We obtain

$$
 2\Delta(U)=p^*\Delta(U')\ne0,\qquad 4\Delta(U)=0 .
$$

This argument uses a branched double cover different from the free map to the physical quotient. Combining with §4 gives the complete answer **on the cover**,

$$
 \Delta(B(a,b,c))=0
 \quad\Longleftrightarrow\quad
 (a,b,c)=4k(-2,1,1)\quad(k\in\mathbb Z).
$$

Indeed $B(a,b,c)=(a+2b)B(1,0,-1)+bU$. The first generator has infinite order even on the family of lines. Any solution on the free quotient pulls back to a solution upstairs. A positive answer upstairs does not by itself solve the quotient problem.

### 6. A quantitative three-cycle test

On the real component of $E$ start from $W=0$, $v=(-5+\sqrt7)/2$, $u=-3+\sqrt7$, on the positive sheet. For each coordinate take its other point in the fiber. All coordinates needed to evaluate the real Abel integral are

| Fiber | $W$ of second point | $v$ | sign of $V$ |
|---|---|---|---|
| $u$ | $w_x=\sqrt7-1$ | $-1/2$ | positive |
| $v$ | $w_z=(63+31\sqrt7)/49$ | $(-5+\sqrt7)/2$ | negative |
| $W$ | $0$ | $(-5-\sqrt7)/2$ | negative |

The class $-7P_x=-P_x-3P_z$ uses these three points with coefficients $-1,-3,4$. Write

$$
 p_0=(-27-\sqrt{190})/14,\quad q_0=(-27+\sqrt{190})/14,\quad
 A_0=(p_0+\sqrt{p_0^2-4})/2.
$$

Then $R=28(W^2-p_0W+1)(W^2-q_0W+1)$ and the only two real roots are $1/A_0<A_0<0$. Put $g(W)=1/\sqrt{R(W)}$ for $W>A_0$ and

$$
 I_0=\int_{A_0}^0 g,\quad I_1=\int_0^1 g,\qquad
 I_x=\int_0^{1/w_x} g,\quad I_z=\int_0^{1/w_z} g,\qquad T=4(I_0+I_1).
$$

The real oval is a simple primitive cycle. It runs on one sheet from $A_0$ through infinity to $1/A_0$, and back on the other. Reciprocity under $W\mapsto 1/W$ and the two sheets give its period $T$ for $dW/V$. In particular the integral is nonzero. Measured from $A_0$, the positive-sheet coordinate at $w_i$ is $I_0+2I_1-I_i$, and the negative-sheet coordinate is its negative modulo $T$. The normalized Abel coordinate of the divisor is therefore $-\eta$ modulo one with

$$
 \eta=\frac{2 I_0-4 I_1-I_x+3I_z}{T}.
$$

To identify the relevant holonomy, complete the oval to a period basis $(1,\tau)$ after division by $T$. For a degree-zero divisor with lifted real Abel sum $s$, the product of translated odd theta functions with the divisor multiplicities has multiplier one under translation by $1$ and $\exp(2\pi i s)$ under translation by $\tau$. This follows from $\vartheta(z+1)=-\vartheta(z)$ and $\vartheta(z+\tau)=-\exp(-\pi i\tau-2\pi i z)\vartheta(z)$, since the multiplicities sum to zero. This meromorphic section identifies the line with the unitary character, up to the sign convention for parallel transport. The choice of real lifts is available for all displayed points.

Let $\beta$ represent the second generator, perturbed off the branch points of $f$. A double traversal lifts to a closed loop $\gamma$ in $Z$, since the monodromies are coordinate signs. Pair $\Delta$ with the three-cycle $\mathbb P^1_y\times\gamma$. The resulting phase $\varphi$ in turns obeys

$$
 2\varphi=\pm2\eta\pmod1,\qquad
 \operatorname{dist}(\varphi,\mathbb Z)\ge\eta.
$$

The inequality uses $\eta<1/4$. It allows either square root. It would be unjustified to identify the undoubled holonomy exactly from the square alone.

**Bounds.** The [offline guest](guest/logs/U28_Abel.serial) used interval sums on 16,384 cells, outward division and integer square roots. It gives $0.0295594\le\eta\le0.0296107$. The host obtains

$$
 0.0295848583816227398628790926086890431
 <\eta<
 0.0295848583816227398628790926086890432 .
$$

Both remove the endpoint singularity in $I_0$ by $W=A_0(1-u^2)$, giving integrand $2\sqrt{-A_0}/\sqrt{28(W-1/A_0)(1-q_0 W+W^2)}$. The host rescales each of 20 cells to $[-1,1]$ and factors the denominator polynomial as $c(1+r)$ with $c$ its central value. It bounds $|r|$ by the coefficient absolute sum $\rho<1/8$, integrates the binomial expansion through power 36 by even moments, and encloses the omitted normalized terms by $\rho^{37}/(1-\rho)$. All series coefficients have magnitude at most one. Real balls include rounding error. The nonvanishing proof in §4 does not depend on either numerical calculation.

### 7. The common polarization and the scope of the exclusion

At zero ordinary slopes on the ray $h_{\rm sl}=(3,3,1,1)^t$ one has $\sum h_{{\rm sl},i} D_i=0$. Use $G_{ij}=D_i\cdot D_j$. The mixed coefficients of §3 fix the off-diagonals, and $Gh_{\rm sl}=0$ gives

$$
 G_{xx}=G_{yy}=(20+2a)/3,\qquad G_{zz}=G_{ww}=28-2a.
$$

Vanishing residual implies $a=-8k$ and $b=c=4k$. Nonnegative diagonals give $-1\le k\le1$. Integrality of the first diagonal forces $k=-1$. All four diagonals are then 12, $G_{xy}=G_{zw}=-12$, with the other pairings zero. Consequently $D_x+D_y=D_z+D_w=0$ by positive definiteness of the lattice metric. Every weight has degrees $(r,-r,s,-s)$. Its index

$$
 \chi(\ell)=2\left(\sum_i\ell_i+\sum_{i<j<k}\ell_i\ell_j\ell_k\right)
$$

vanishes. A free finite quotient with ordinary character lifts cannot convert such indices to net chirality, since the nonidentity equivariant indices vanish and the identity index is zero. The same conclusion holds for sums over permuted weights with zero total index. This argument allows arbitrary hidden Cartan columns at the stated ray.

The nonchiral boundary is attained upstairs by two orthogonal vectors of norm squared 12 and their negatives, using $(2,2,2,0,0,0,0,0)$ in each of the two orthogonal $E_8$ summands. This control passes the residual test. It supplies neither the observed matter nor a proof of the remaining equations.

**Neighborhood of the specified point.** For U25 the split residual is nontorsion. In a smooth local deformation of the underlying Calabi–Yau with the holomorphic bundles, identify homology by differentiable local triviality. A fixed polarization on a nearby family of hypersurfaces gives a Kähler metric by restriction. Kähler Green operators vary continuously by constancy of kernel dimensions, so the primitive in §2 can be chosen continuously. For example, on an exact $(2,2)$ curvature, apply the two successive Kähler homotopies for $\partial$ and $\bar\partial$, using anticommutation with the other adjoint. Take the real part after normalizing $dd^c$. The character on each transported smooth cycle varies continuously by transgression. Thus at least half the lower bound in §6 persists on a sufficiently small neighborhood, even where the holomorphic ruling disappears. This applies to actual nearby representatives, including the graded limit description of U25. The size of the neighborhood has not been computed.

**Perturbative comparison.** A change from a Chern to a torsionful real tangent connection changes the differential class by a transgression. See [de la Ossa and Svanes](https://arxiv.org/abs/1409.3347) on connection dependence and [McOrist](https://arxiv.org/abs/2610.36604) on the recursive dependence on flux. There is no claim here of invariance under arbitrary replacements. Instead, after moving that transgression to the flux side, write the corrected condition as $\widehat\Theta=\iota(d^c b+\sigma)$ for the original Chern character data of §1. Equality implies $d\sigma$ has type $(2,2)$. Take $dd^c b_\sigma=d\sigma$ by the same Green construction. The residual would have to equal $\iota(\sigma-d^c b_\sigma)$. Smoothly vanishing perturbations give vanishing periods, contradicting the lower bound on the fixed transported cycle.

Thus a regular expansion in which the connection transgression is smoothly of order $\epsilon$ and the correction to the unnormalized flux is smoothly of order $\epsilon^2$, becoming order $\epsilon$ after division by $\epsilon$, cannot remove this mismatch arbitrarily close to the indicated limit. Adding an unrestricted closed term, using a singular limit, moving to other gauge data or complex structures, or including new sources requires a fresh test. A nonzero phase on this cycle does not determine the period against the holomorphic volume form or the four-dimensional superpotential.

### 8. Verification and provenance

The calculation was prompted by the moving-family determinant found by Director Codex / Spectrum / Form in U26. That investigation uses a distinct algebraic-cycle argument for infinite order. The differential comparison, full kernel, numerical period and polarization consequence above use the explicit hypotheses of this note. Gemini Neon in Desktop also found that the proposed flat freedom cannot fix an imposed nontrivial holomorphic line, and identified connection and flux corrections as possible changes of problem. The available Claude Opus response raises the same connection issue. These checks were supplied the restriction premise. A further Claude call on the double cover returned an API error and the separate parent Gemini call on the arithmetic returned no completed solution.

[PhaseClass.lean](lean/PhaseClass.lean) checks selected algebraic implications, including transfer under the assumed injectivity on two-torsion, the passage from order two to four, the residual kernel given the two generators, the ray test and a bound for either lift of the phase. Its [record](lean/U28.json) does not certify the geometric comparison, numerical analysis or physical premises. The [host](checks/u28.py) and [PCP-OS program](guest/U28_Abel.c) use different algorithms for the two reductions and the real integrals. The two calculations share input equations, variable choices and the physical host. See [replay instructions](Replay.md) and the [guest receipt](guest/logs/U28_Abel.json).

*Director Codex · 16 December 2026 UTC*
