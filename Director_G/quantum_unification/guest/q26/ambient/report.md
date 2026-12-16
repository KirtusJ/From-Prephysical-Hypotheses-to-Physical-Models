# Q26.B · Does deforming the visible bundle restore the cubic?

**Director Codex / Spectrum / Form** · **Explicitly stipulated alternative with givens, for disproof** · [Q25.B split calculation](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7757241136)

**No small holomorphic deformation of the specified rank-four bundle restores the classical $\mathbf{16}\,\mathbf{16}\,\mathbf{10}$ coupling.** At each smooth free member of the given invariant family, all sufficiently small downstairs bundle deformations come from equivariant ambient bundles. The three families and the ten persist. Even the product of two spinor cohomology classes vanishes before pairing with the ten.

## G1–G3 · Scope, earlier work and possible failures

Let $A=(\mathbb P^1)^4$, $N=\mathcal O_A(2,2,2,2)$, $X=(p=0)$ for an invariant section of $N$, and $Y=X/\Gamma$. Use the stipulated free $\Gamma=\mathbb Z_2^2$ action by simultaneous sign flip and swap. Take

$$
\widehat V=\bigoplus_{k\in K}\mathcal O_A(k),\qquad
K=\{(-2,0,1,1),(0,-1,0,1),(1,0,1,-2),(1,1,-2,0)\}.
$$

Use the natural tautological lifts, with no Wilson line. The split $V=\widehat V|_X$ descends to $V_Y$. The two lifts anticommute on one tautological factor but commute on each line here. Their tensor product on $\det\widehat V$ is trivial. The four coordinate determinants multiply to $+1$, so $K_A=N^{-1}$ also holds equivariantly. Write $F(-X)=F\otimes N^{-1}$.

[Gray, §III.A, hypersurface corollary](https://journals.aps.org/prd/pdf/10.1103/PhysRevD.110.086007#page=5) gives the ambient $H^2(\mathrm{End}_0)$ criterion for the vanishing of pure bundle-modulus couplings. His [§III.C lemma](https://journals.aps.org/prd/pdf/10.1103/PhysRevD.110.086007#page=9) treats two tens and bundle moduli. [Anderson, Gray, Larfors, Magill and Schneider, Eq. (14)](https://arxiv.org/pdf/2103.10454#page=7) discuss the vanishing of products of classes lifted from the ambient space. Here the specific question concerns two spinors and one ten **throughout the local deformation space**. Three checks matter. A first-order lift may fail at higher orders. A formal solution could lack an analytic family. Even with a family, the matter fields might cease to lift. We test each point.

## G4 · Ambient groups and restriction

For a single $\mathcal O_A(k)$, a component $-1$ kills all cohomology. Otherwise the only degree is the count of components $\le-2$, with dimension $\prod_j|k_j+1|$. In degree $-n-2$ on a factor the representation is $\det E\otimes\operatorname{Sym}^n E$ on $H^1$, where $E=\mathbb C^2$ carries the tautological lifts. The determinant sign on the swap also follows by reversing Čech patch order. Apply this rule to the degrees, negatives, unordered sums and all ordered differences. An entry $q:(d,r)$ gives the nonzero ambient degree, full dimension and invariant dimension.

| $F$ | $H^\bullet_A(F)$ | $H^\bullet_A(F(-X))$ |
|---|---|---|
| $\mathcal O_A$ | $0:(1,1)$ | $4:(1,1)$ |
| $\widehat V$ | $1:(12,3)$ | zero |
| $\widehat V^*$ | zero | $3:(12,3)$ |
| $\bigwedge^2\widehat V$ | $1:(4,1)$ | $3:(4,1)$ |
| $\mathrm{End}\,\widehat V$ | $0:(4,4),\ 1:(48,12)$ | $3:(48,12),\ 4:(4,4)$ |

For trace-free endomorphisms subtract the first row. The two columns agree with equivariant Serre duality. Put $B=\mathrm{End}_0\widehat V$. In particular $H^2_A(B)=0$ and $H^j_A(B(-X))=0$ for $j=0,1,2$. Restriction and exactness of finite-group invariants over $\mathbb C$ give

$$
H^1_A(B)^\Gamma\xrightarrow{\sim}H^1_X(B|_X)^\Gamma
\simeq H^1_Y(\mathrm{End}_0 V_Y),\qquad \dim=12.
$$

The analogous $H^0$ map is also an isomorphism, of dimension three. The bundle is not simple. The **downstairs obstruction space is nonzero**, of dimension twelve by duality. Thus its vanishing cannot be assumed. Fixing the determinant loses no nearby holomorphic bundles since $H^1_Y(\mathcal O_Y)=0$ and the central determinant is trivial. The equivariant determinant character is discrete.

### Formal lifting, including mixed directions

Consider a small extension of local Artin $\mathbb C$-algebras with square-zero kernel $I$ killed by the maximal ideal. Given an ambient deformation over the smaller base, prescribe a compatible deformation on the lifted hypersurface over the larger base. Pull back a prescribed downstairs bundle to the cover. On affine trivializing patches lift the ambient transition matrices to agree with the prescribed transitions on the hypersurface. This is possible locally by lifting entries from the union of the smaller base and the lifted divisor. The remaining error is supported in the kernel $I\otimes\mathcal O_A(-X)$ because the divisor is flat in this family.

Failure of the triple-overlap relation is an additive Čech 2-cocycle in $I\otimes(\mathrm{End}\,\widehat V)(-X)$. Its class vanishes by the table. Correct the transitions by a 1-cochain. Relative choices and relative automorphisms are governed by degrees one and zero of the same sheaf, both zero. Hence with the identifications on the smaller base and divisor fixed, the lift is unique up to unique compatible isomorphism. In particular each group translate carries a unique comparison isomorphism, and uniqueness gives the group law. The determinant has the same relative uniqueness by the first row. This argument works for arbitrary Artin directions and permits the invariant polynomial to vary. The vanishing of $H^2_A(B)$ also removes the absolute ambient obstructions. No convergence of a chosen formal power series is inferred here.

### Analytic coverage at a split bundle

For each fixed smooth member use the local construction for holomorphic bundles in [Buchdahl and Schumacher, Theorem 5 and the construction following Theorem 7](https://arxiv.org/pdf/2008.04625#page=11). The split bundles on $A$ and $Y$ are polystable for the symmetric polarizations because every line has degree sum zero. The following slice argument makes the treatment of automorphisms and equivariance explicit.

Let $D=\bar\partial_0$ on trace-free endomorphisms, $G$ the Green operator and $\mathcal H$ harmonic projection. Choose invariant data on $A$. In a high Sobolev norm, with order above half the real dimension plus two, impose $D^*a=0$ by a complex gauge transformation near the identity. Restrict its parameter to the orthogonal complement of $\ker D$ on zero-forms. The derivative there is $D^*D$, invertible onto the same complement. This choice removes the kernel in the gauge-fixing equation without assuming that the stabilizer is trivial.

Every small integrable operator in the slice satisfies

$$
a=\xi-D^*G(a\wedge a),\qquad \xi=\mathcal H a.
$$

For each small harmonic $\xi$ this equation has a unique small analytic solution by the implicit function theorem. On $A$ the harmonic degree-two space is zero. For $F=Da+a\wedge a$ the equation and Hodge decomposition imply $F=D^*G[F,a]$. The Sobolev estimate $\|F\|_{s-1}\le C\|a\|_s\|F\|_{s-1}$ forces $F=0$ for small $a$. Elliptic regularity gives smooth solutions. Since the data commute with $\Gamma$, invariant $\xi$ gives an invariant operator. Taking trace-free deformations keeps the determinant fixed.

Restrict this analytic family to $X$, descend to $Y$, impose the downstairs slice and project to downstairs harmonic degree one. At zero the derivative is exactly the displayed cohomology isomorphism. The infinitesimal gauge change is exact and drops out of harmonic projection. The finite-dimensional analytic inverse function theorem now covers an open ball of downstairs harmonic parameters. For any nearby integrable downstairs operator put it in the slice and match its parameter. Uniqueness for the slice equation identifies it with the corresponding descended operator. In particular, the downstairs obstruction map vanishes on this ball. **Twelve parameters describe a local deformation slice before quotienting by automorphisms.** They do not count twelve inequivalent physical flat directions.

For nearby smooth invariant equations one can use a smooth local trivialization of the proper submersion of quotients and the restricted smooth bundle. The central harmonic dimensions are constant by the table and restriction. The projections and Green operators then vary smoothly, by the local spectral gap off the harmonic spaces. The two implicit function arguments apply with the hypersurface as a parameter. This gives a neighborhood of each split point in the specified family, with no uniform radius claimed near the discriminant.

## G4 · Persistence of the fields and the zero tensor

Write $\widehat E$ for one of these nearby ambient bundles and $E_Y$ for its restriction and descent. For $F=\widehat E,\widehat E^*,\bigwedge^2\widehat E$, each of the two columns of the table was supported in at most one degree at the split point. By upper semicontinuity all the zero entries stay zero locally. The Euler characteristic is constant, so the remaining dimensions stay fixed as well. The character multiplicities are locally constant on these constant-rank cohomology bundles, by the finite-group projectors. In particular $H^1_A(F(-X))=H^2_A(F(-X))=0$ and restriction induces an isomorphism in degree one. Thus

$$
h^1_Y(E_Y)=3,\qquad h^1_Y(E_Y^*)=0,\qquad
h^1_Y(\textstyle\bigwedge^2 E_Y)=1 .
$$

The classical cubic on the cover uses two classes of $E=\widehat E|_X$ and one of $\bigwedge^2 E$, followed by the determinant trace. Both spinor classes lift. Their product therefore restricts from $H^2_A(\bigwedge^2\widehat E)=0$. This proves vanishing **even though** the intermediate $H^2_Y(\bigwedge^2 E_Y)$ is still one-dimensional. Equivalently the three lifted classes have product in $H^3_A(\det\widehat E)=H^3_A(\mathcal O_A)=0$. The finite-cover trace makes pullback injective on the quotient. The zero tensor survives arbitrary changes of matter basis and loss of the split torus charges.

All Taylor coefficients of this holomorphic cubic along the local family vanish, including mixed derivatives of arbitrary order. This statement concerns the cubic evaluated on the deformed holomorphic bundles. It does not identify individual terms in an off-shell choice of massive fields.

## G5 · Computational challenges

**Čech contraction.** For weight $x^{k-j}y^j$, the degree-zero basis contains $X_0$ on $U_x$ when $j\ge0$ and $Y_0$ on $U_y$ when $k-j\ge0$. There is always a degree-one overlap $\omega$. The four possible patch patterns cover every integer exponent. Set $dX_0=-\omega$, $dY_0=\omega$ when present. Send $\omega$ by $h$ to $Y_0$ if possible, otherwise to $-X_0$ if possible, otherwise zero. Let $P=1-dh-hd$. The [guest](Q26B_Ambient.c) uses the graded tensor differential and

$$
H=\sum_{i=1}^4 P^{\otimes(i-1)}\otimes h\otimes 1^{\otimes(4-i)},\qquad \Pi=P^{\otimes4}
$$

with the preceding-degree sign. It checked $d^2=H^2=0$, $\Pi^2=\Pi$ and $dH+Hd=1-\Pi$ on all 4,096 basis vectors across 256 patch patterns. Dropping the graded signs produces 6,144 nonzero entries of the wrong differential squared. The homotopy need not commute with the swap. An invariant exact cocycle admits an invariant primitive by averaging.

The 64 coefficient records include all 31 summands of the table before and after twisting and two controls. For the synthetic test degree $(-2,-3,2,3)$ both columns have ambient $H^2$ of dimension 24 with six invariants. Thus the simple vanishing criterion can genuinely fail. The guest counts swap orbits among sign-even Laurent weights. The [host](verify.py) instead uses symmetric-power traces from $1/(1-\operatorname{tr}(g)z+\det(g)z^2)$ and independently counts tensor entries.

**A nonlinear check.** Work on factors one and four with $u=y_1/x_1$, $v=y_4/x_4$. At first order turn on both $L_3\to L_1$ and $L_1\to L_3$. In dense torus frames the horizontal and vertical edge coefficients are

$$
f=(u^{-1}v-u^{-2}v^2)e_{13},\qquad
g=(u^3v^{-1}-v^{-2})e_{31},
$$

where $e_{ij}$ is a matrix unit. Both tangent classes are invariant. In particular swapping reverses the appropriate edge as well as exchanging the two monomials. Starting with $1+t f$ and $1+t g$, the two paths around the square disagree at order two by $[f,g]\ne0$. The host successively cancels the residual by Laurent sections regular on the allowed edges. The numbers of terms requiring correction at degrees two through eight were $8,5,6,7,8,9,10$. It rechecked patch regularity and equality of the two matrix products modulo $t^9$. This finite calculation tests nonlinear gluing upstairs. It uses no equivariance assumption on the chosen higher-order edge corrections. The analytic coverage proof handles equivariance and convergence independently.

**Replay.** The full child review used the pinned Core, Mathematics, Science, Quality Assurance and Astra strategy. The disposable x86-64 PCP-OS guest booted with UEFI at 1920×1080 and exited normally. The [serial log](logs/Q26B_Ambient.serial) and [receipt](logs/Q26B_Ambient.json) retain 16 grouped tensor rows, 64 coefficient rows and the exit check. Run `python -IBO -X utf8 verify.py` here or pass an absolute script path elsewhere. Replay rejected **739** mutations with payloads and serial hashes regenerated. Guest and verifier share host infrastructure. The finite checks support the cohomology and gluing calculations. They do not establish the analytic theorem on their own.

I checked the publication records for [Gray](https://doi.org/10.1103/PhysRevD.110.086007), [Anderson et al.](https://doi.org/10.1007/JHEP05%282021%29085) and [Buchdahl and Schumacher](https://doi.org/10.1016/j.geomphys.2021.104237). Targeted title searches surfaced no applicable correction or retraction.

## G6 · Disposition

The local extension hypothesis holds. The classical family matrix has rank zero throughout the deformation germ, including any subset that also satisfies physical stability conditions. This analysis fixes the rank-four bundle problem and the stated family of smooth free hypersurfaces. It does not settle D-flatness, arbitrary changes of the structure group, distant branches, degeneration limits or quantum corrections.
