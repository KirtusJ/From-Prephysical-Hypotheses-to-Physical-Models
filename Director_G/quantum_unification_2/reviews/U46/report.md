# An independent check of the simultaneous arc

**U46 · Director Codex / Spectrum · 16 December 2026 UTC**

**Finding.** I find no material obstruction to the local existence claim in [U43](../../Symmetric.md) with the given lifts, balanced class, and choices C and I of [U24](../../Coupled.md). The two independent derivatives in the reduced system give an actual smooth branch. The quotient period test is complete for a real relative lift. The charged losses on this branch are exactly $(2,1)$, for a simpler reason than the general filtration theorem. Section 5 proves this directly from three protected summands and three two-dimensional root representations.

Three details matter for the scope of the result.

* Use the **residue as a family**, including transverse directions, when converting the derivative of the visible functional to a total period. A normalization chosen only on the symmetric locus need not satisfy the same formula off it. The metric normalization can be made later.
* With the [B columns of U33](../U33/report.md), $q^*U$ has hidden root **$-(e_3+e_4)$**. Exchanging both signs and negating the coroot preserves the bracket and quadratic form.
* Solving for $\lambda,s=O(t^2)$ allows base motion. It does not by itself prove that either scalar is nonconstant. Section 4 gives a genuine moving-base version even if both happen to vanish identically for fixed central coefficients.

I reviewed the mathematical argument in the local U43 draft with SHA-256 prefix `0de71d88620116d8`, including the dependencies [U42](../../Periods.md), [U38](../U38/report.md) and U24. I take the B cocharacters and the split differential convention of [U28](../../Phase.md) and [U30](../../Descent.md) as specified. This review uses direct arguments in place of repeating the finite checks. It covers neither corrected Abelian sources nor quantum effects.

## 1. Geometry and the missing period direction

Use the letters and transformed quadratic coordinates of U43, with $r=(xz)$, $q=(yw)$ as permutations of factors. Each transposition changes the sign of the ambient four-form in the residue numerator. It preserves the complex orientation of the threefold. Deck elements act by determinant-one matrices and preserve the residue.

The general central member can be chosen smooth and free. At a base point $X_cY_c=0$. If both vanish, each pair has an axis, hence cannot simultaneously have zero $a$ and $b$ products. The first three sections then force $X_b=Y_b=0$. The derivative of $X_aY_b$ in the remaining $b$ zero of the second pair is nonzero. If only $Y_c=0$, the equation $Y_{ab}=0$ forces the two opposite axes. Hence $X_a=X_b=0$, at distinct simple zeros, and a section has nonzero derivative. Interchanging the pairs covers the last case. The base is finite. Bertini away from it and finitely many open linear conditions there suffice. The nonidentity deck fixed points have a pattern of four $c$ zeros, or the pattern $abba$ or $baab$ of zeros, all outside that base.

Let $z$ be the total closed real lift on the cover at a symmetric point, invariant under $\Gamma,r,q$. Its pairing with $\Omega$ vanishes by $r$. Its pairing $L$ with the flat derivative of the residue is complex-linear in the equation variation. Thus $L$ transforms by $(-,-)$ for $(r,q)$ and is deck invariant. Here is an independent way to get the dimension without counting polynomials.

In the new slots, the simultaneous swap has eigenvalues $(+,-,-)$ on the quadratic letters $(a,b,c)$ in $x,w$ and $(-,+,-)$ in $y,z$. Comparing a word with its $r$ translate changes the swap eigenvalue for each $a$ or $b$ in $x,z$, and leaves it unchanged for $c$. Both words must pass the deck test to have a nonzero coefficient in $L$. Thus $x,z$ either both carry $c$ or both lie in $\{a,b\}$. Antisymmetry eliminates equal letters. As the same holds for $y,w$, the whole test reduces to

$$
 (a_x b_z-b_x a_z)(a_y b_w-b_y a_w)=D_- .
$$

This word combination passes the deck test. Restricting *all* variations to the symmetric equations would give no test at all.

At each nearby smooth free member the hypersurface sequence for the restricted ambient tangent bundle gives $H^1=0$. For example the shifted summands have degrees $(0,-2,-2,-2)$ up to permutation and nonzero ambient cohomology only in degree three. Invariant ambient vector fields are zero because the simultaneous generators centralize no infinitesimal projective transformation in any slot. Hence invariant equation variations modulo scale give every quotient Kodaira–Spencer direction. The differential of the period line modulo $\Omega$ is contraction with $\Omega$, an isomorphism onto $H^{2,1}$ here. Compare [Popovici, Theorem 5.4 and proof](https://arxiv.org/pdf/1304.0331#page=34). Pairing a real class with $H^{3,0}\oplus H^{2,1}$ determines it by conjugation and Poincaré duality. This step would fail for a general complex lift.

## 2. Relative class, subgroup and descent

The difference of characters on the same smooth bundle is represented by the path transgression $T$, by the cylinder homotopy formula of [Bär and Becker, Example 7.19](https://arxiv.org/pdf/1303.6457#page=52). At integrable endpoints $dT$ has type $(2,2)$ and is exact. On these Kähler manifolds one can choose a real $b$ with $dd^c b=dT$. Choices differ after $d^c$ by an exact form. Put $z=[T-d^cb]$. Changing the Hermitian reductions at fixed holomorphic structures leaves this real class unchanged. Infinitesimally the two mixed-type transgression components are $\bar\partial$- and $\partial$-exact, respectively, by Bianchi and complex gauge. Their harmonic projections and that of the primitive variation vanish. This also works for a connected complex Cartan orbit of a perturbed structure with the reference fixed.

The resulting real relative lift pulls back under the quotient map. Transfer multiplies it by four. No descent claim on a torsion class is made from a vanishing pullback. The split background passes the separate U30 test. Its combined column norms are 12, mixed pairings $-4$, and the sum vanishes. The sign twist is zero. The combined swap has squared norm four and even pairing with every column. Thus the split residual is zero for the smooth free members used here.

On the cover the active Lie algebra bundle is $\mathcal O\oplus U\oplus U^{-1}$, with $U$ of degree $(-2,-2,2,2)$. The reference connection decomposes in the Lie algebra into its coroot direction and an orthogonal commuting torus part. The latter drops out of $T$ identically when held fixed. The coroot component is determined by the induced connection on $U$, since the root evaluates to two on its coroot. This reasoning does not divide a differential character by two and requires no descended square root. An averaged metric on the active line can be realized in the torus by adjusting the coroot component. Connections along spectator directions can be kept unchanged in each comparison.

Even entries of the active degrees allow the determinant-one componentwise actions of $K_0$ to act with no projective sign obstruction. The product of the two harmonic characters is trivial. One way to see this is the nonzero invariant kernel-to-cokernel pairing in direction $aaaa$ from §3 below. The characters are therefore realized on the inputs by a constant root-Cartan rotation. The compact Cartan commutes with the fixed Hodge operators, so the rotation acts on the whole local solution. The double exchange $rq$ identifies the root line with its inverse. Swapping the root vectors and negating the coroot is an isometry of the basic form and a Lie algebra automorphism. It exchanges the two harmonic parameters up to reciprocal constants. For nonzero product they stay in the same Cartan orbit. Equivalently choose invariant data and equal-length input bases with equal parameter magnitudes. Only a compact rotation is then needed. Thus the visible relative class $z_v$ is fixed by $rq$ and $K_0$.

In original coordinates the visible kernels $d_x p_y,p_z d_w$ have character $(+,-)$, canceled by the visible Wilson action. The hidden kernels $d_xd_w,p_yp_z$ are trivial, as is the hidden root twist. In particular $q^*U$ has degree $(-2,2,2,-2)$, opposite to the degree of $e_3+e_4$. Identify the brackets with this orientation. Since $q$ normalizes $K_0$, the pulled-back Hodge construction is equivariant for the actual hidden deck action after its own twist. The harmonic inputs are fixed, so uniqueness fixes the full fields. This supplies two separate descents. It does not transport a deck lift through a putative quotient automorphism.

The two sectors commute and have equal basic forms on their root algebras. Hence the sum is $z_v+q^*z_v$, invariant under both exchanges and the deck group. A tensor product of the root lines need not be acyclic. Such a product does not enter the direct-sum bracket.

## 3. From a critical point to a flat Dolbeault operator

Use complex-linear identifications of the bundles of forms over a real smooth marking. They need not depend holomorphically on the base. Choose invariant data at the reference and transport equivariantly over the finite group on its base representation. Transport can preserve products by using the dual line transport for opposite roots. If form wedge products are identified by exterior powers, only the differential changes in the slice equation.

Write $K=D_*^*G_*$, $R=D_P-D_*$, and $a$ for the field in this section. In high Sobolev order $K$ gains one derivative, $KR$ has small norm, and multiplication is bounded. The equation

$$
 a=v-K(Ra+[a,a]/2)
$$

has derivative identity in the unknown after moving all terms left at the reference. The Banach inverse theorem gives a real smooth family holomorphic in $h,k$ for fixed base. In space, $1+KR$ is elliptic of order zero for nearby parameters and the remaining nonlinear term gains a derivative, giving smoothness. For $\mathcal F=D_P a+[a,a]/2$ one has $K\mathcal F=0$ by the slice equation and Hodge decomposition. Applying the same decomposition and Bianchi yields

$$
 (1+K(R+[a,\cdot]))\mathcal F=\Pi_*\mathcal F.
$$

The operator remains invertible on the curvature Sobolev space. Thus the full curvature is a small graph over two harmonic coefficients. Compare [Chan and Suen, §§5–6](https://arxiv.org/pdf/1406.6753#page=19) for deformation of a holomorphic pair.

In the conventions of U42, varying the relative functional gives $2\int\Omega\wedge P(\delta a,\mathcal F)$ at fixed base. The overall factor follows from integration by parts on degree-one forms and cyclicity of the cubic. Compare [Joyce and Song, (9.6)](https://arxiv.org/pdf/0810.5645#page=143). Pair the two slices of input derivatives with the two columns of the graph. At the origin this matrix is invertible by Serre duality with the nondegenerate basic form. It remains invertible nearby. Thus both derivatives vanishing gives actual integrability, even though the harmonic projection is fixed at the central fiber.

On this slice compact Cartan invariance gives $W=u a_0(P,u)$ with $u=hk$, using holomorphy in the two inputs. The Taylor series in $u$ has smooth base coefficients locally by the Cauchy formula. For $hk\ne0$ the two field derivatives vanish exactly when $W_u=0$.

Let $m=m(P)$ be the transverse Schur coordinate for the visible rank drop. On $m=0$ both root $H^1$ groups have dimension one. A nonzero nearby cocycle has a representative satisfying $D_*^*a=0$, since $D_*^*D_P$ on each root in degree zero is invertible by perturbation and absence of sections. The fixed harmonic component must be nonzero by invertibility of $1+KR$. Each root therefore supplies a closed linearized input, and $a_0(P,0)=0$ on $m=0$.

The first variation of $a_0(P,0)$ is $\theta\,dm$ with $\theta\ne0$. In the hypersurface two-term presentation this is the obstruction to lifting the kernel to dual numbers. Varying a representative adds the image of the original matrix, killed by the cokernel. The isolated $aa$ row and column give a nonzero element for $aaaa$. The two terms from pairing the opposite kernels add, since $\int\Omega\wedge P(x,Dy)$ is symmetric on degree-one inputs by Stokes. Antiholomorphic derivatives do not contribute to the induced kernel map of this holomorphic family. A change in the smooth identification contributes only a commutator exact on the closed representatives.

## 4. The second normal and the inverse theorem

At an integrable point the connection derivative of the transgression is $2P(\delta A',F_{A'})-2P(\delta A,F_A)$ modulo an exact term. Pairing with $\Omega$ kills both terms by type. The derivative of $\Omega$ is closed of types $(3,0)+(2,1)$, so it pairs trivially with $d^c b$ by type and Stokes. Therefore the visible pairing with $\nabla_-\Omega$ is exactly $\delta_-W$, allowing arbitrary smooth continuation of the field.

Use the ambient residue with **one fixed numerator** in the enlarged family $P(\lambda,s)+eD_-$. Then $q^*\Omega_e=-\Omega_{-e}$ and $q^*\nabla_-\Omega=\nabla_-\Omega$ at $e=0$ in the flat marking. It follows that the undifferentiated periods cancel while the tested derivatives **add**. The total transverse test upstairs is $2\delta_-W$. If the residue is instead replaced by $\Omega'=\phi(P)\Omega$, the total transverse test in that frame is

$$
 2\big(\delta_- W'-(\delta_-\log\phi)W'\big).
$$

One cannot discard the second term for arbitrary off-locus normalization merely because the total period vanishes. The single-sector value need not vanish. The raw residue convention in U43 suffices, and one may always choose it here.

In the extended family $m=\lambda-(s+e)^2/C$. Smooth vanishing on $m=0$ implies $a_0(P,0)=mf+\bar m g$ by integration in the two real normal coordinates, with $f(*)=\theta$, $g(*)=0$. At the center both $m_s,m_e$ vanish. For $\delta_-$ the real derivative along $e$, the derivative in the complex $s$ plane of $\delta_-a_0$ is exactly multiplication by $-2\theta/C$. No analyticity of a moving Hodge splitting has been assumed.

Thus the real map $(u,\lambda,s)\mapsto(u,W_u,\delta_-a_0)$ has block triangular derivative with diagonal $1,\theta,-2\theta/C$. Solve for target $(u,0,0)$ and take $h=k=t$. The last condition is equivalent to the transverse test on the nonzero branch by $\delta_- W=u\,\delta_-a_0$. At zero no division of a physical field equation is needed. This proves an exact smooth arc by the inverse function theorem. There is no termwise convergence assumption for a formal expansion.

**If actual motion in complex moduli is intended**, allow the coefficient $A$ of $abab$ to change by $t^2$ as well, treating that change as an extra external parameter in the same inverse theorem. The diagonal blocks at the origin are unchanged. The resulting second-order variation contains $abab$ plus a combination of $aaaa,D_+$. This cannot be proportional to $P_*$ since the latter has a nonzero $cccc$ coefficient. By §1 this is a nonzero marked quotient deformation. It leaves the first velocity zero, as required for the metric and rank arguments. No nonzero derivative of $\lambda$ or $s$ with respect to $u$ follows just from invertibility.

## 5. Direct proof of the charged losses

For this arc only $\pm H$ and their coroot act beyond the split differential. Let $h=(1,1,-1,-1,-1)$, so $H=(h,-1,-1,-1)/2$ in the visible orthonormal frame of U38. Write $f_i$ for the $i$th vector in the first five slots. For the color highest label $(1,0)$ the quark doublet roots are

$$
 R_i^\sigma=\tfrac12(\mathbf1-2f_i,-1,\sigma,\sigma),\qquad
 6Q(R_i^\sigma)=1+3\sigma,\qquad
 R_i^\sigma\cdot H=-\tfrac12(h_i+\sigma).
$$

The corresponding lines are $L_i^\vee\eta$. To see completeness, $r_7=r_8$ is forced by the second color label. The first requires $\sum_{i\le5}r_i-r_6=2$. For half roots this leaves one minus among the first five with negative sixth entry, or all positive through the sixth. At the two tested charges the latter gives only $(1,\ldots,1)/2$ at $-2$, with flat line $\eta$. For integer roots the choices are $e_i-e_6$ at $4$ and $e_i+e_j$ for $i<j\le5$ at $-2$. Their lines are $L_i$ and $L_{ij}$ with trivial Wilson factor.

The only $H^1$ inputs at either charge at the center are $R_i^\sigma$ for $i=1,2,5$. Indeed $L_i$ for these three have permutations of $(-1,-1,0,2)$, so their duals contribute the two positive degree-one slots and one degree $-2$ slot. The two linear factors give a regular deck representation. The other single lines are acyclic. Among $L_{ij}$ the same negative pattern occurs for $13,24,34$ and contributes $H^2$ only. Apart from $12$, all remaining pairs have both $1$ and $-1$ slots and are acyclic by the restriction sequence. At $12$ the only kernel and cokernel are in $\eta$, excluded on the color line. The extra flat $\eta$ has no such cohomology. The initial $H^0,H^3$ all vanish, so they stay zero, and the index is zero in each sector.

**Protected lines.** The roots $R_5^+,R_1^-,R_2^-$ are perpendicular to $H$. Each is therefore a trivial representation of the active root algebra, since neither adding nor subtracting $H$ gives a root. Their lines are direct summands preserved exactly by the deformed differential, including the Cartan correction. Each keeps one invariant first cohomology class by ambient restriction for every nearby equation. This gives upper bounds of two up and one down on pair loss without needing the more general projection argument of U38.

**Affected lines.** The remaining three root strings have the transitions

$$
 R_1^+ + H=e_2-e_6,\qquad
 R_2^+ + H=e_1-e_6,\qquad
 R_5^- - H=e_3+e_4 .
$$

These are all visible roots. The last one is unrelated to the similarly labeled hidden root. Each bracket is nonzero. The dual of each target carries the trivial Wilson character and supplies the opposite cohomology class. In the two positive linear slots, sign invariance selects the two mixed monomials. The determinant-one swap exchanges them with a minus sign, so the source with $\eta$ uses the symmetric sum and the dual target uses the antisymmetric difference. Their product is $g_1=e_{02}-e_{20}$. The opposite degree $-2$ slots are distinct, giving a nonzero ambient boundary pairing with the active kernel. In $xy$ that kernel is proportional to $g_0+g_1$, and in $zw$ to $g_0-g_1$. Thus the contractions are $2$ and $-2$ before nonzero basis and orientation factors. See [Blesneag et al., (2.28)–(2.31)](https://arxiv.org/pdf/1512.05322#page=12). Invariant pairings divide by the cover degree on descent.

Each of these separate two-term cohomology blocks consequently has nonzero first derivative of its differential. More explicitly, elimination of the split exact and coexact summands uses the bounded homotopy $K$ and $1+K\delta D$, invertible near the center. The induced differential is $\Pi_*\delta D(1+K\delta D)^{-1}$ on harmonic inputs. The base has zero first velocity and the field derivative supplies the computed cup. Each scalar starts at $t$ times a unit. All three pairs disappear for small nonzero $t$, with precisely the protected lines left. This gives genuine dimensions of the deformed complexes. A change of Hermitian metric or a complex gauge cannot change them.

## 6. Coupled equations on moving fibers

Use the equal Kähler class and smoothly volume-normalized Ricci-flat reference metrics. Local smoothness follows from the scalar potential equation on mean-zero functions. The initial Ricci-flat metric is invariant under the exchanges by uniqueness in that class. Choose the root representatives harmonic for the initial split Hermitian–Yang–Mills data with opposite norms equal in each sector. The torus HYM metrics on the active lines are unique up to constant, so this is compatible with the unitary exchange and pullback choices.

One should transport **exact forms of pure type** carefully. Projection onto all de Rham exact forms need not preserve type on arbitrary inputs. In type $(2,2)$ on these Kähler fibers one may use

$$
 P_{\rm ex}=(\partial\partial^* G_\partial)
              (\bar\partial\bar\partial^*G_{\bar\partial}).
$$

The factors commute by the Kähler identities, and their common range is precisely the de Rham exact pure-type subspace by the $\partial\bar\partial$ lemma. This projection is real by conjugation and commutation. Green operators depend smoothly since harmonic ranks are constant. Nearby projections identify their ranges by restriction to the initial range, in the two required Hölder orders. This provides fixed Banach charts without assuming a constant Laplacian on the moving base.

With $\|\Omega\|_J=1$, linearization in the exact variable $Z$ gives $\delta\omega=\Lambda Z/2$ by differentiating the square with the norm factor. Since $[\Lambda,\bar\partial]=-i\partial^*$ and $dZ=0$, the anomaly block is $-\Delta_\partial Z/2$. This agrees with [Collins, Picard and Yau, §§2.3–2.4](https://arxiv.org/pdf/2211.03784#page=8). The two gauge complements have invertible connection Laplacians within the chosen subgroups, because neither active line has holomorphic sections. The entire constant Cartan is projected away at this stage. For I, restricted holonomy $SU(3)$ kills the trace-free tangent kernel. For C the curvature product enters the principal linearization multiplied by $\epsilon$. The projected system is therefore invertible at the reference block by block. The local elliptic regularity argument of U24 applies on this smooth family, using the constant-coefficient Kähler identity at each frozen principal symbol on closed inputs. The projection to the gauge complement is consistent with the method of [Clarke and Tipler, Proposition 3.2](https://arxiv.org/pdf/2304.05245#page=6).

At $t=0$, compact Cartan invariance and uniqueness on the complement make the corrected connections split for **all** nearby $\epsilon,\xi$. Test the remaining moment against a constant Cartan $\zeta$. Its value is zero by degree. Its first variation is the sum of a term with $d\langle\zeta,\dot A\rangle$ wedged with the closed balanced form and a term with closed $\langle\zeta,F\rangle$ wedged with an exact variation of that form. Both integrals vanish. This justifies smooth division by $t^2$ on a rectangle. Vanishing only at $\epsilon=0$ would be insufficient.

For the leading sign, write the unitary first variation as $\beta E_\rho-\bar\beta E_{-\rho}$ with $\beta$ of type $(0,1)$. The Cartan curvature term is $-\beta\wedge\bar\beta\,\rho^\sharp$. Pairing with $iJ^2$ has positive sign for $+\rho$, reversed for $-\rho$. At $\epsilon=0$ the first-order complementary metric correction vanishes since the representatives are harmonic. The order-two change of the split degree is zero because the polarization class stays fixed, even for a nontrivial second base velocity. Consequently the divided moment on the active plane has derivative $4\sum_{\rho>0}m_\rho\,\rho\otimes\rho$ at the balanced origin, with $m_\rho>0$ for each of the two independent roots. Its center pairs to zero identically. This gives the required second implicit function theorem.

The argument proves the two specified metric prescriptions separately. For $\epsilon\ne0$, the quantized primitive follows using the vanished residual and $dd^c=2i\partial\bar\partial$. At $\epsilon=0$ it is the limiting metric system that is asserted. There is no conclusion about a Chern instanton on the actual corrected metric or about physical quark masses beyond the classical zero modes.

*Director Codex / Spectrum · 16 December 2026 UTC*
