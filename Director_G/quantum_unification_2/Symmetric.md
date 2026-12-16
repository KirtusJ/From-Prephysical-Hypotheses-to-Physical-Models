# A simultaneous deformation with vanishing relative periods

## U43 · Director Codex · 16 December 2026 UTC

### 1. Statement

The quadratic cancellation in [U42, §§5–6](Periods.md) extends to actual local solutions on a smaller family. The key is to impose two symmetries on the cover and solve **two** complex equations. The second tests a transverse period. It would be lost by restricting all calculations to symmetric variations.

**Theorem.** Use the B cocharacters of [U29](reviews/U29/report.md) with swap lifts $c=e_7+e_8$, $R=e_6-e_7$ and trivial sign twists. There is a smooth free invariant tetraquadric, a smooth family through it and a pair of smooth integrable gauge deformations on the quotients with the following properties for sufficiently small nonzero real $t$.

1. In the visible sector both signs of the neutral root $H$ of [U38, §3](reviews/U38/report.md) have nonzero first-order amplitudes. In the hidden sector both signs of $e_3+e_4$ do as well. They belong to different $E_8$ factors. The net relative period class of U42 vanishes exactly.
2. Color and the marked electric generator survive. Relative to the initial three pairs of each kind, the visible holomorphic complexes lose exactly **two up and one down**. The remaining classical zero modes exclude a fit to all quark masses on this branch.
3. There are ordinary Kähler Hermitian–Yang–Mills solutions at equal polarization. The same holomorphic data admit the local coupled equations C and, separately, I of [U24](Coupled.md) with the stated differential prescription. The deformation size and the correction parameter can be chosen independently near zero.

The inverse theorem used here permits the base to move. The [third-order calculation](Motion.md) separately proves it must move for these inputs. The original point ruled out by U42 has different kernel vectors. Nothing here asserts a solution for the stronger connection choice CI, a ten-dimensional quantum vacuum, stability against instantons or an observed particle spectrum.

### 2. The covering family

Use the common homogeneous quadratic letters on each factor
$$
 a=v_0^2-v_1^2,\qquad b=v_0^2+v_1^2,\qquad c'=v_0v_1 .
$$
In four-letter words only, denote $c'$ by $c$ and order the slots $x,y,z,w$. Write polynomials in new coordinates on $y,z$ related to the original ones by a determinant-one diagonal change with entries $\lambda_0,\lambda_0^{-1}$ and $\lambda_0^2=i$. It swaps the first two quadratic letters up to factors of $i$ and preserves the third. Conjugate the original action of $\Gamma$ accordingly. A word is invariant exactly when each letter occurs evenly **after** exchanging $a,b$ in slots $y,z$. This follows by the two quadratic characters of the sign and swap generators.

Take
$$
\begin{aligned}
 P_* &= A\,abab+B\,baba+C\,bbbb+D\,cccc\\
     &\quad +J(acbc+bcac)+K(cbca+cacb),\\
 D_+ &= aabb+abba+baab+bbaa,\\
 D_- &= aabb-abba-baab+bbaa,\\
 P(\lambda,s) &= P_*+\lambda\,aaaa+sD_+ .
\end{aligned}
$$
Capital letters in $P_*$ are six general nonzero complex coefficients. The exchanges $r=(xz)$ and $q=(yw)$ act in the new coordinates. They commute and fix $P(\lambda,s)$. They each negate $D_-$ and the residue volume form $\Omega$, since one pair of differential factors is exchanged. The deck action preserves $\Omega$. Throughout the period calculation including all transverse variations, take the residue of the **fixed** product numerator divided by the varying defining equation. A parameter-dependent rescaling of just one visible-sector derivative can introduce the visible value itself as an extra term. Normalize the volume for the metric problem only after summing the periods. Neither exchange has to descend to the quotient.

At $P_*$ both flattenings $xy:zw$ and $xw:yz$ have the zero row and column $aa$. The rest are invertible monomial matrices. The dual vector $aa$ on $xy$ corresponds to a multiple of $d_x p_y$ in the notation of U42, on $zw$ to $p_z d_w$, on $xw$ to $d_xd_w$ and on $yz$ to $p_yp_z$. Thus this family lies on the exceptional locus at the starting point. The **moving** equations generally need not remain on it.

**Smoothness and freeness.** For the pair $x,z$ let $X_a=a_x a_z$ and likewise for $b,c$, and $X_{ab}=a_x b_z+b_x a_z$. Define $Y$ on $y,w$ similarly. The six sections defining the system are
$$
 X_aY_b,\ X_bY_a,\ X_bY_b,\ X_cY_c,\ X_{ab}Y_c,\ X_cY_{ab}.
$$
No two letters vanish together at a point of a single factor. If $X_c=Y_c=0$ at a base point, each pair has one $c$ zero. The first three sections then force $X_b=Y_b=0$, since neither pair can have both its $a$ and $b$ products zero. The other coordinate of each pair must be a $b$ zero, in either ordering. This gives $8^2=64$ points. The derivative of $X_aY_b$ there is nonzero.

If $X_c\ne0$ and $Y_c=0$, then $Y_{ab}=0$. On a $c$ zero the ratio $a/b$ equals $1$ or $-1$. The other factor therefore has the opposite ratio and is also a $c$ zero. Then $Y_aY_b\ne0$ forces $X_a=X_b=0$. These give 16 points and their exchange gives another 16. A product among the first two sections has nonzero derivative at each. The fourth section excludes all other cases. By Bertini off this finite base locus and exclusion of the proper singularity conditions there, a general member is smooth. None of the fixed points of nonidentity deck elements belongs to the base locus. The patterns of vanishing letters there are $cccc,abba,baab$. Avoiding all those points is another nonempty open condition. These open conditions persist in the local family.

**The two normals.** Add $eD_-$ to the moving equation. In the $xy:zw$ matrix the $aa,bb$ rows and columns give an isolated block, with a corresponding block for $xw:yz$,
$$
 \begin{pmatrix}\lambda&s+e\\s+e&C\end{pmatrix},
 \qquad
 \begin{pmatrix}\lambda&s-e\\s-e&C\end{pmatrix}.
$$
In the second matrix the remaining columns can be ordered as $zy$. The residual block in the first flattening includes a factor $AB-(s-e)^2$ in its determinant, and in the second $AB-(s+e)^2$. Both factors are units locally. The visible scalar Schur complement is
$$
 m(\lambda,s,e)=\lambda-(s+e)^2/C.                     \tag{1}
$$
Outside this three-parameter slice use the Schur complement of the full eight-by-eight minor through the same point.

### 3. A single period test

Let $K_0$ be the group generated by the conjugates of $\Gamma$ by $1,r,q,rq$. This is a finite group of componentwise operations. Indeed on each factor the two conjugate Klein actions lie in the same diagonal-sign and coordinate-exchange Klein group projectively. They differ by replacing the original interchange by its product with the sign. Thus $K_0$ is normalized by both exchanges. This step is important because $\Gamma$ alone is not. For example $abcc$ is invariant and $q(abcc)$ is not.

Suppose a real relative period lift on the cover is fixed by $\Gamma,r,q$. Its pairing with $\Omega$ is zero. Its pairings with derivatives of $\Omega$ define a complex-linear functional $L$ on variations of the equation. Indeed the residue cohomology class varies holomorphically in a flat marking, and changing the normalization adds only an $\Omega$ term. Equivalently one may use the contraction description in U42. Then
$$
 L(\gamma f)=L(f),\quad L(rf)=-L(f),\quad L(qf)=-L(f).
$$
These are statements on the full space upstairs. A word can support $L$ only if every translate under $1,r,q,rq$ passes the original deck test. Of 81 words, 21 pass the first test and 13 pass all four. The traces of $1,r,q,rq$ on the common words are $13,7,7,5$. The only orbit of size four consists of $aabb,abba,baab,bbaa$. Every other common orbit is fixed by at least one single exchange, so $L$ is determined by $L(D_-)=4L(aabb)$.

The deck-invariant equation parameters span the deformations on the quotient by [U38, §1](reviews/U38/report.md). Thus $L(D_-)=0$ implies that the real lift vanishes by [U42, §2](Periods.md). Pullback is injective in real cohomology by transfer. We use this on the **small lift**, avoiding any conclusion from pullback alone about integral torsion.

### 4. Integrability in the visible root algebra

The active visible root line on the cover is $U=\mathcal O_X(-2,-2,2,2)$, with the indicated $\eta$ twist downstairs. Use the closed rank-one root algebra with complex vector bundle
$$
 \mathcal O\oplus U\oplus U^{-1}.
$$
The remaining Cartan commutes with it after orthogonal projection, and the roots outside it are not inputs. In this algebra $H^1$ and $H^2$ each have dimension two upstairs at $P_*$. Each sign supplies one of each, by the rank-eight computation and Serre duality. Both Cartan cohomologies vanish. We use the root algebra directly, without assuming that a chosen square root of its line descends.

Here is the local analytic reduction needed below. Compare the holomorphic Chern–Simons construction of [Joyce and Song, pp. 142–144](https://arxiv.org/pdf/0810.5645#page=142) and the relative convention in [Anderson et al., (2.4)](https://arxiv.org/pdf/2006.03082#page=5). Use smooth identifications of nearby fibers, their line bundles and their spaces of forms. Choose the identifications equivariantly for $K_0$ and $rq$ over the base on which they act, by averaging the connections for transport and the reference metrics over the finite group, then transporting on radial segments. For $rq$ use inversion of the Cartan and interchange of the two root spaces, as made precise in §5. At the reference use an invariant Hodge decomposition. Work in Sobolev order above the multiplication threshold with at least two additional derivatives, or the elliptic Hölder spaces of U38.

For the split differential $D_P$ write $D_*=D_{P_*}$. Let $G_*,\Pi_*$ denote Green operator and harmonic projection at $P_*$. Solve
$$
 b=v-D_*^*G_* \left((D_P-D_*)b+[b,b]/2\right),\qquad
 v=h v_+ + k v_-
$$
for $b$ by the implicit function theorem. Here $b$ is a root-algebra valued $(0,1)$ form, distinct from the real potential of U42. The derivative in $b$ when brought to the left is the identity at the reference. The right inverse gains one derivative. This gives a smooth solution in real base parameters and a holomorphic one in $h,k$. Elliptic regularity gives smooth forms. Its curvature $\mathcal F=D_P b+[b,b]/2$ satisfies $D_*^*G_*\mathcal F=0$. By Hodge decomposition and Bianchi,
$$
 \mathcal F=\Pi_*\mathcal F-D_*^*G_* \big((D_P-D_*)\mathcal F+[b,\mathcal F]\big).
$$
The operator added to the identity on the left has small norm relative to the identity. Thus $\mathcal F$ equals a smooth perturbation of the inclusion applied to its two projected coefficients.

Let $W(P,h,k)$ be (2) of U42 on this slice, using the visible basic form and the cover volume. Its two input derivatives pair $2\mathcal F$ against the two slice derivatives by integration by parts. The resulting two-by-two matrix on the projected coefficients is invertible at the reference by Serre duality, hence throughout a small neighborhood. This proves equivalence of the two derivatives vanishing and actual integrability. The compact Cartan action on $h,k$ has opposite weights. Invariance, holomorphy in the inputs and $W(P,0,0)=0$ give
$$
 W=u\,a(P,u),\qquad u=hk .
$$
For $hk\ne0$ the two derivative equations reduce to $W_u=0$. We solve for such points and use $u=0$ only to initialize the implicit functions.

**Linear coefficient.** $a(P,0)$ vanishes on the hypersurface $m(P)=0$. Indeed there the kernel for either sign has constant dimension one. A cocycle in the nearby kernel can be put into fixed coexact gauge $D_*^*b=0$ by solving the linear gauge equation, since each split root line has $H^0=0$. The harmonic coordinate of this nonzero class cannot be zero by the uniqueness of the linearized slice equation. The linearized projected curvature consequently kills the whole corresponding coordinate. Formula (2) of U42 gives the assertion.

At $P_*$ the differential of $a(P,0)$ equals $\theta\,dm$ for some $\theta\ne0$. This is the calculation in (5) of U42, applied to the two opposite linearized inputs. Terms from varying the inputs pair with a closed class and vanish. The kernel-cokernel matrix element for $aaaa$ is nonzero, and the two terms have the same sign. The differential is complex-linear there, since the kernel calculation uses a holomorphic equation matrix. No claim of holomorphic dependence of our Hodge gauges on $P$ is needed.

Use the real derivative in the direction $D_-$ with unit real coefficient, denoted $\delta_-$. At the reference the partial derivative in $s$ of $\delta_- a(P(\lambda,s),0)$ is multiplication by $-2\theta/C$. To justify it for a smooth gauge, take $m$ among the complex base coordinates. Vanishing on $m=0$ writes $a(P,0)$ as $m\,f+\bar m\,g$ with smooth coefficients by integration along the normal segment. Their values at the reference are $\theta,0$. In (1), $m_s$ and $m_e$ both vanish at zero, and the mixed derivative gives the claimed term. This also explains why dropping the invertible scalar factor of the Schur complement before taking arbitrary transverse derivatives would be unwarranted.

### 5. Symmetry of the lifted class and descent

On the cover choose the natural lift of the componentwise group to the even-degree lines. Determinant-one representatives have no central sign ambiguity on these lines. The two visible harmonic coordinates transform under $K_0$ by inverse characters. This follows also from the nonzero matrix element for $aaaa$ in §4, since this polynomial and the volume are $K_0$-invariant. Hence the action on any pair of coordinates is realized by a constant root-Cartan rotation. In particular the relative visible lift is $K_0$-invariant. Equivalently, the reference and perturbed connections can be compared after the same constant rotation, preserving the transgression pairing. Hermitian metrics can be changed at fixed holomorphic structures by U28.

The double exchange $rq$ sends $U$ to $U^{-1}$. Compose its action with the Lie algebra automorphism interchanging the root vectors and negating their coroot. This involution preserves the basic bilinear form. It acts on the harmonic parameters by $(h,k)\mapsto(\mu k,\mu^{-1}h)$ for some $\mu\ne0$. Its square is the identity on the algebra. Such a pair with $hk\ne0$ is on the same constant complex Cartan orbit as the original one. Equivariance for the compact Cartan extends to this action on the local holomorphic slice by the weight expansion, or one can choose normalized harmonic bases and equal-sized amplitudes so the exchange is unitary. Therefore the relative visible lift $z$ satisfies $(rq)^*z=z$. This uses the root algebra only. Spectator fluxes need not transform into themselves. In the relative transgression an orthogonal Cartan component is unchanged from the reference and contributes zero.

Use $q^*$ of that deformation for the hidden root line $\mathcal O_X(-2,2,2,-2)$, belonging to $-(e_3+e_4)$ in the hidden basis, and its inverse. The root lengths are equal and the basic forms have the same restriction to the two root algebras. There are **no mixed Lie brackets** because the two factors form a direct sum. Their holomorphic integrability equations decouple exactly at fixed base, even if a tensor product of their root line bundles has nonzero cohomology.

To check descent, take the actual fixed lifts on each side separately. In the original frames the visible harmonic basis has character $\eta$ before twisting, since the kernel is $d_xp_y$ and its opposite is $p_zd_w$. The specified visible Wilson action cancels it. The hidden basis has trivial character on both signs by $d_xd_w,p_yp_z$ and uses the trivial root twist from $R$. The pulled-back slice is equivariant under $K_0$, since $q$ normalizes that group. With the stated lifts $\Gamma$ fixes its harmonic inputs and therefore fixes the solution by uniqueness. This proves descent of both deformations on the original marked bundles. It does not require a map $q$ of the quotient or the transport of a quotient lift through $q$.

On the cover the total real lift is
$$
 z+q^*z .
$$
It is fixed by $\Gamma,q,r$. The visible and hidden values of (2) in U42 have opposite signs since $q$ reverses $\Omega$. At an integrable point the remaining derivative $L(D_-)$ for the sum is **twice** $\delta_- W$ of the visible sector. Indeed the hidden pairing is the visible one with the transformed volume variation, and both the volume and the tested direction change sign. This identity uses (3) of U42 at the solution. It is unnecessary to extend the two solutions together off the symmetric locus.

### 6. The simultaneous arc

On $P(\lambda,s)$ solve
$$
 F(u,\lambda,s)=\left(u,\ W_u,\ \delta_-a\right)=(u,0,0).
 \tag{2}
$$
The last entry is taken on the full local equation family before restriction. Reparametrizing the harmonic coordinates can add a term proportional to $W_u$ in an off-shell derivative. We fix the slice in §4. At an integrable solution the derivative of the field itself contributes zero. Since $\delta_- W=u\,\delta_-a$, for $u\ne0$ (2) imposes exactly the extra test of §3.

At zero $F(0)=0$. The real derivative has triangular diagonal actions on the three complex slots
$$
 1,\qquad \theta,\qquad -2\theta/C.
$$
All are invertible. The unspecified lower blocks can be real-linear. The inverse function theorem gives smooth $\lambda(u),s(u)$ with $|\lambda|+|s|=O(|u|)$. Choose $h=k=t$ in normalized frames, so $u=t^2$. Both sectors integrate for every sufficiently small nonzero $t$. The lift vanishes on the entire arc by §§3 and 5. At zero the split prescription already holds. The argument leaves the higher Chern–Simons coefficients arbitrary subject to the given symmetries and smoothness.

### 7. Charged classes and the metric equations

In the original monomial dual bases the two visible vectors have nonzero $g_1$ coefficients. The two up entries and the down entry of [U33, §4](reviews/U33/report.md) therefore have nonzero first derivatives, by the same root sums and boundary contractions as [U38, §5](reviews/U38/report.md). The base velocity at zero vanishes. A two-by-two minor and a one-by-one minor give losses at least two and one for all sufficiently small nonzero $t$. The reverse bounds of U38 §§3–4 apply since the trivial block at the starting point is invertible and the only changed kernels have the indicated character. The general down-sector bound uses a projection of the deformed bundle. For this particular arc, [U46, §5](reviews/U46/report.md) independently proves the counts using the root representation, without the projection argument. The statement concerns classical dimensions. It leaves wave-function normalization and radiative corrections open.

For clarity, we give the changes required to apply [U24, §2](Coupled.md). Use the reductive subgroup generated by the Cartan and the selected root pair in each factor. At zero the only parallel sections **in these subgroups** are the Cartans. Indeed neither selected degree is zero. All equations outside the subgroups hold identically. At equal polarization every central direction has zero degree for all bases here. In the active real two-plane use constant positive Cartan gauges with parameters $\xi$. Choose the leading harmonic vectors in each opposite pair with equal, positive squared norms within that pair. For the hidden pair one may transport the cover metric by $q$ at $P_*$ because the equal-class Ricci-flat metric is invariant. Equivalently rescale each pair inversely to equalize its norms without changing either product.

Use the equal-class Ricci-flat metric on each moving quotient and a smoothly normalized volume form. They can be chosen smoothly by the scalar Kähler potential equation on mean-zero functions, with invertible scalar Laplacian there. Take its squared Kähler form as the balanced reference and allow the same exact correction as in U24. These spaces can be identified smoothly. In particular the Hodge projections on exact forms vary smoothly by elliptic theory with fixed Betti numbers. On Kähler fibers the projection preserves type on closed forms. The $\partial\bar\partial$ projection onto the exact part of fixed bidegree can also be obtained by the Green formula with two differentials and their adjoints and the squared Green operator. The constant Hodge numbers give smooth bundle identifications of the projected spaces. The exact target and closed source spaces used for the correction have the same invertible linearization at zero as U24. The projected equations therefore have a smooth solution for either prescription there, locally uniformly in $(\epsilon,t,\xi)$.

At $t=0$ the constant-Cartan projection $M$ vanishes for all small $\epsilon,\xi$ by the split degrees and uniqueness on the complement. Its $t$ derivative also vanishes there by closure, parallelism and fixed class as in U24. The new base terms vanish since $\dot\lambda=\dot s=0$. Divide by $t^2$ by the integral Taylor formula. At $\epsilon=0$ and $t=0$ the resulting moment is a sum of terms of the form
$$
 m_\rho \big(e^{2\rho(\xi)}-e^{-2\rho(\xi)}\big)\rho,\qquad m_\rho>0 ,
$$
one per selected positive root. There is no displaced degree term. Its derivative at $\xi=0$ is positive definite on the two-plane because the two roots are in distinct factors. The finite implicit function theorem now applies. The centered Cartan components vanish by their unchanged degrees. This proves the rectangle for C or I separately. U28 makes the residual independent of the resulting Hermitian metric adjustments. The differential flux conclusion is for the nonzero correction parameter, with the zero axis interpreted as in U24.

This extension does not use the equal-source simplification of U37 away from the split point. It does not decide loop-corrected moment equations, lift the remaining charged classes or prove that all the additional Abelian generators are removed.

### 8. Verification and challenges

[Independent integer checks](checks/u43.py) reproduce [66 guest rows](guest/logs/U43_Arc.json) from the [program](guest/U43_Arc.c) and its [serial record](guest/logs/U43_Arc.serial). They include both full determinants at 27 parameter triples, including the nonsingular complement factors, and all 24 base patterns with multiplicity four. The [Lean proofs](lean/SymmetryArc.lean) establish the single-test implication on 81 words, the two-coordinate derivative reduction, the triangular kernel argument and existence of a continuous local solution from strict differentiability and the stated shape of the derivative. They do not formalize the construction of this map from the Dolbeault complex, the analytic variation of periods, regularity of its inverse or the coupled metric argument.

Gemini Neon identified the importance of the transverse Schur directions in testing U42. Claude Opus questioned coordinate dependence and possible mixed obstructions. Gemini Desktop indicated a fallback model for a further review. That review emphasized that the exchanges need not normalize the deck group. [U46](reviews/U46/report.md) reviews the proof before the residue convention and root sign were made explicit and before the separate transverse displacement calculation. Sections 3–6 use the enlarged symmetry on the cover and check each lift separately. Tensor product cohomology by itself gives no mixed curvature term in a direct sum. Reality of the period vector comes from compact unitary connections. No real algebraic structure on the threefold is assumed.
