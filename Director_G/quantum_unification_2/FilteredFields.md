# Local holomorphic gauge fields and symmetry breaking on the tetraquadric

## U23A · Director Codex · 16 December 2026 UTC

**Conditional mathematical result.** Consider the ordinary polystable bundles in [U20](reviews/U20/report.md) at $P_0$ with $q=(0,1)$, one weak pair ($w=1$) and $s\in\{(1,0),(1,1)\}$. These are 128 markings. For each use a point of the constructed family, with both extension steps nonsplit at sufficiently small fixed nonzero $t$ and polarization displaced as in U20. Take the induced **visible** complex $E_8$ bundle $P$.

1. The fixed-base holomorphic equation has a smooth local space of solutions of complex dimension **85** in the Kuranishi slice, before quotienting by the stabilizer. The classical holomorphic Chern–Simons function on that space is locally constant. It gives no higher-order restoration of a vanished cubic by eliminating massive gauge modes.
2. In the holomorphic problem allowing the base to move, the corresponding slice has dimension **98**. Only the thirteen even base directions of [U4T](JointCycle.md) occur locally.
3. There exist arbitrarily small ordinary Hermitian Yang–Mills deformations with visible stabilizer Lie algebra $\mathfrak{su}(3)\oplus\mathfrak u(1)_{\rm em}$. All **36** colored matter components remain first cohomology classes. There also exist deformations with zero continuous stabilizer. They solve the same equations and have a different unbroken algebra.

These conclusions use the cohomology and regularity calculations in U4T, U20 and [U21Y](reviews/U21Y/report.md). The scope is the classical compactification gauge equation, with the ordinary Kähler moment equation where specified. Electromagnetism here labels the visible generator by its representation. A physical massless photon, the effects of axions, the complete heterotic system and quantum corrections are separate questions.

### 1. The grading and the tangent space

Use $E$ of rank three, $M=L_2$, $R=L_3$, $N=L_6$ and the bundle sequences

$$
0\to E\to F\to M\to0,\qquad
0\to F\to W\to N\to0,\qquad
V=W\oplus R,\quad K=F\oplus R,\quad \det V=\mathcal O.
$$

Thus $0\to K\to V\to N\to0$. Choose a smooth splitting. Assign weight $+5$ to $N^\vee$ and $-1$ to $K^\vee$. This cocharacter of $SL(6)$ need not act holomorphically. The differential has grades zero and six. The latter is the extension entry in $\operatorname{Hom}(N,K)$. The subspaces of weights at least $j$ form a holomorphic filtration. The bracket adds weights.

In the orientation of U21Y, the branching of $\operatorname{ad}P$ consists of $\operatorname{End}_0 V$, the constant color and weak adjoints, $V^\vee\otimes(3,2)$, $\Lambda^2V^\vee\otimes(\bar3,1)$, their duals, and $\Lambda^3V^\vee\otimes(1,2)$. The last summand already contains its conjugate weights. Compare [Anderson, Constantin, Lee and Lukas, Table 1](https://arxiv.org/pdf/1411.0034#page=3). The zero grade has dimension 36. The positive grades have dimensions $30,30,20,15,6,5$, in order, and the negative grades the same. In particular **nothing above grade six occurs**. The upper four pieces, with the indicated gauge multiplicities, are

| Grade | Coefficient bundle | Multiplicity | $h^1$ of coefficient |
|---|---|---|---|
| 3 | $N^\vee\Lambda^2 K^\vee$ | 2 | 5 |
| 4 | $N^\vee K^\vee$ | 3 | 6 |
| 5 | $N^\vee$ | 6 | 3 |
| 6 | $K N^\vee$ | 1 | 27 |

The last row counts extension coordinates before the boundary map. U21Y gives $h^1(\operatorname{End}W)=36$ and three more in $W^\vee R$, none in $R^\vee W$. The color sector contributes $3\cdot6+6\cdot3=36$ and the weak colorless sector $5\cdot2=10$. Hence

$$
h^1(\operatorname{ad}P)=36+3+36+10=85,\qquad h^0(\operatorname{ad}P)=8+3+1=12.
$$

For the last equality, $W,R$ are distinct stable factors of equal slope. All nonempty proper exterior products of the original six lines have nonzero degree **vectors** and zero wall slope. None has a section at the wall, since an effective nonempty divisor has positive degree. The vanishings persist under the small deformations. This excludes extra holomorphic generators. The visible parallel group thus has the stated color and weak algebras and one Abelian direction, using the ordinary Hermitian Yang–Mills reduction.

### 2. Integrating the lower extension data together

First vary $E$ in the regular fixed-base slice of U4T. All ten tangents lift and the involution, possibly with the common flat twist, persists. Add the nonsplit extension by $M$ in $H^1(EM^\vee)$, of dimension three, locally modulo its scale. It continues over the $E$ family because $H^2(EM^\vee)=0$. Now **also** use

$$
0\to R\to K_\lambda\to F\to0,\qquad
\lambda\in H^1(M^\vee R)\simeq H^1(F^\vee R),\qquad
K_0=F\oplus R .
$$

Take the pullback along $F\to M$. The last space has dimension one. When this parameter moves, the original charge decomposition need not be a symmetry. The original grade-six extension can vary in $H^1(K_\lambda N^\vee)$. At $\lambda=0$, $H^2(FN^\vee)=0$ by [U21Y §4](reviews/U21Y/report.md), and $H^2(RN^\vee)=0$ by the line calculation. Thus $H^2(K_\lambda N^\vee)=0$ persists. Grades zero and three of this cohomology vanish as well, so the first cohomology has constant dimension $25+2=27$.

At the starting point these parameters give all 39 bundle tangents. The neutral directions of $W$ use $10+(3-1)+(25-1)=36$. The subtractions are the boundaries from relative scalar automorphisms at the nonsplit steps. The $R$ component of the last extension contributes two **without** a further subtraction because this component starts at zero. The parameter $\lambda$ maps onto the last one-dimensional quotient of $H^1(W^\vee R)$ in U21Y §3. Thus these are independent after gauge. Use affine slices transverse to the two nonzero scales. Equivalently one may retain a redundant parameter space and cut it transversely at this base point.

### 3. Persistence in grades three to five

We must keep the necessary cycles through *every* preceding variation. Otherwise solving the equation on one ray of charged fields would not imply a smooth slice.

Grade five is fixed. For grade four use

$$
0\to N^\vee F^\vee\to N^\vee K_\lambda^\vee\to N^\vee R^\vee\to0.
$$

The connecting product on $H^1$ factors through $H^2(N^\vee M^\vee)=0$, since the extension comes from $M^\vee R$. The left group in degree one has dimension three. Indeed its dual is $H^2(EN)$, using acyclicity of $MN$. The parity lower bound in U20 is attained and persists by semicontinuity and invariance of the even and odd indices. The right group has dimension three as well.

For grade three the sequence is

$$
0\to N^\vee\Lambda^2 F^\vee\to N^\vee\Lambda^2 K_\lambda^\vee
        \to N^\vee F^\vee R^\vee\to0.
$$

At the specified markings $n=m=1$ in U21Y. The end terms have first cohomology dimensions one and four. The left term identifies with $(\Lambda^2 F)R$ by the determinant. These dimensions persist along the variations of $E,F$ because $EMR,MNR$ remain acyclic, the parity indices give the attained lower bounds and the actual cohomology dimensions are upper semicontinuous.

The boundary on the four-dimensional right group is wedge with the class of the dual extension, up to a sign. Pair it against the entire Serre dual of the target, $H^1(N\Lambda^2 F)\simeq H^1((\Lambda^2 F^\vee)R^\vee)$. Use a representative from $M^\vee R$. Since the two factors in addition to this representative enter through the four-fold volume of $F^\vee$, any additional $M^\vee$ slot disappears. The pairing therefore factors through

$$
H^1(M^\vee R)\otimes H^1(E^\vee N^\vee R^\vee)
       \otimes H^1((\Lambda^2 E^\vee)R^\vee)
       \longrightarrow H^3(\mathcal O).
$$

By [U21Y §3](reviews/U21Y/report.md) each source is even, the target odd, and the product twists cancel. This proves that the boundary **as a map** is zero, without requiring either of the last two extensions to respect the involution. Testing only a Higgs pairing that has already lifted would be insufficient. In both sequences there are no incoming degree-zero sections on the right.

Harmonic bases in these constant-rank groups can now be chosen smoothly, using the spectral projections of the corresponding Laplacians. The same argument applies as the thirteen even base parameters vary near $P_0$. On that locus the marked lifts and flat twists continue, the fixed-base regular construction of $E$ extends in all thirteen directions, and the same rank minors, parity indices and open vanishings apply. The neighborhoods here may depend on the initial nonzero $t$.

### 4. The nonlinear holomorphic equation

For each of the preceding parameter values let $D$ be the Dolbeault differential of the corresponding six-line deformation, extended to the adjoint. On terms of grade at least three only the grade-zero connection enters the differential. Write $w$ for a closed combination of the grade-three modes, and $z$ for any simultaneous closed combination of the grade-four and grade-five modes, with color and weak indices included. Put

$$
b=\tfrac12[w,w]\in\Omega^{0,2}(K_\lambda N^\vee),\qquad
r=-D^*G_2 b,\qquad a=w+z+r ,
$$

where $G_2$ is the inverse Laplacian **on the top coefficient bundle**. The identity $Db=0$ and the vanishing of its second cohomology give $Dr=-b$. Every other term in $[a,a]$ lies above grade six. Consequently

$$
D a+\tfrac12[a,a]=0 .
$$

This is an exact finite solution in a filtered splitting. An adjoint for the *whole* nonsplit bundle could lower grades. The proof does not require its Green operator to respect the filtration.

At the center the added first derivatives represent the full 46 matter directions by the support equalities in U21Y. With §2 this gives a smooth solution map whose derivative onto the 85-dimensional first cohomology is an isomorphism on our chosen parameters. For clarity, pass to a fixed Coulomb slice about the center by small complex gauge on the complement of $H^0$. The derivative of the gauge equation there is $D^*D$, invertible on the complement, in sufficiently high Sobolev norms. Projection of the gauge-fixed family to the harmonic coordinates has invertible real derivative. It covers a neighborhood by the inverse function theorem.

In this slice every sufficiently small integrable $a$ satisfies the fixed-point equation

$$
a=\mathcal H a-\tfrac12 D^*G[a,a].
$$

Here $D,G,\mathcal H$ are now the central differential, Green operator and harmonic projection on the **whole** complex. The equation has a unique small solution for each harmonic parameter by the implicit function theorem. It depends holomorphically on the parameter. As the actual solutions above cover a neighborhood, the remaining Kuranishi equations vanish identically. The differential of holomorphic Chern–Simons pairs the curvature of type $(0,2)$ with the variation and the holomorphic volume form. Its restriction is therefore constant. This step integrates the non-harmonic fields and allows simultaneous variations, including the singlets. Vanishing of the first cubic alone would not give the result. For the deformation expansion compare [Gray, §2](https://arxiv.org/pdf/2406.19191#page=3).

**Moving the base.** At the center the trace-free endomorphism bundle is a direct holomorphic summand of the visible adjoint. The Atiyah class acts through this summand by extension of structure group. The inclusion induces an injection in degree two. Hence the obstruction to varying the complex structure has exactly the rank seven of U21Y §4. A holomorphic vector field contracts with the volume form to a holomorphic two-form, and there are none on this quotient. Thus the joint first-order space has dimension $85+20-7=98$. The construction realizes all those directions over the even locus. The same projection and inverse-function argument for the Atiyah complex gives a smooth joint slice, using a fixed local marking of the base. The gauge-fixing and fixed-point construction for pairs is described in [Chan and Suen, §§3–6](https://arxiv.org/pdf/1406.6753#page=12). In the principal case use the Atiyah operators preserving the principal structure, with the same first-order bracket, elliptic Dolbeault complex and Hodge inverse. Since the family covers the joint slice, no additional local branch with an odd base displacement occurs in this marking. This last conclusion would not follow from the tangent rank by itself.

### 5. Persistence and gauge equivalence

For a color-preserving weak background constructed in §4 the filtered representative gives a direct test. The top colored cycles in grades four and five remain closed by $3+4>6$. A boundary could otherwise remove one of them. In the triplet and anti-triplet sectors only, the quotient by grades at least four has zero $H^0$ on each associated graded piece. Those pieces are sums of the exterior products tested in §1, deformed by the grade-zero data. The new positive-grade connection entries do not alter those quotients. If the derivative of a gauge parameter lies at grade at least four, project successively from the lowest grade. At each step a holomorphic section of the next graded quotient must vanish. The parameter itself therefore has grade at least four. The differential on such parameters does not change when the weak fields are turned on. This proves injectivity of the continued colored classes. The constant color adjoint generators do not belong to these triplet sectors.

A second argument gives a useful formula even with broken color. At any sufficiently close fixed-base solution write $h^j$ for $\dim H^j(\operatorname{ad}P')$. Cut the Dolbeault Laplacians off in the original gap above zero. The small spectral subcomplex has dimensions 12 and 85 in degrees zero and one. Indeed the self-adjoint elliptic operators on a compact manifold have discrete spectrum, and the resolvent on a small circle about zero stays invertible by the elliptic estimate and Neumann series. The spectral projections vary continuously, commute with the differential by integrability and retain their ranks. Hodge theory represents the cohomology inside this subcomplex.

Differentiate the full solution family in §4 at the new point. The 85 variations are closed, and their projections still span the small degree-one space by the open rank condition. Thus its outgoing differential is zero. The incoming one has rank $12-h^0$. Consequently

$$
h^1=73+h^0.
$$

For deformations fixed by the original color group the projections respect color. The small degree-zero space contains no triplets, by continuity of the representation (or by equivariant projection from the central space). All 36 triplet and anti-triplet components therefore remain in $H^1$. This argument does not select a particular parametrization of the deformed singlet fields.

### 6. The ordinary moment equation

Use the Ricci-flat Kähler metric in the chosen class, the compact real form, and the central Hermitian Yang–Mills connection $A_0$ obtained from polystability of $W\oplus R$. The induced $E_8$ connection is integrable and has $\Lambda F=0$. Write $G$ for its connected compact stabilizer, $\mathfrak g$ for the parallel Lie algebra and $T$ for harmonic degree one. The following proof uses only the local equation. For the vector-bundle moment map compare [Buchdahl and Schumacher, Corollary 5.3](https://arxiv.org/pdf/2002.03548#page=16).

In §§6–7 the real variable $t$ is a new deformation parameter. Keep the nonsplit central point of §1 fixed. Take the harmonic parametrization of §4. It is $G$-equivariant by uniqueness and commutation with the central Hodge operators. Use the unitary connection with that holomorphic part. Apply an additional positive complex gauge $\exp(i f)$ for $f\perp\mathfrak g$ and project the compact moment equation to $\mathfrak g^\perp$ in the central metric. The linearization in $f$ at zero is, up to overall sign and a nonzero factor, the connection Laplacian on zero-forms. Indeed the two real-form variations have opposite complex signs in types $(1,0)$ and $(0,1)$, and the Kähler identities give the sum of the two adjoint squares. Its kernel is the parallel algebra. In sufficiently high Sobolev spaces (two derivatives more on $f$ than on the residual) the implicit function theorem gives a unique small $G$-equivariant correction. It has zero first derivative in harmonic directions by the same identities. Elliptic regularity gives smooth representatives.

Denote the remaining finite-dimensional moment by $M(v)\in\mathfrak g^*$, pairing with parallel sections. It has no constant or linear term. For $a=A-A_0$, the pairing of $d_{A_0}a$ with a parallel section and the Kähler square integrates to zero. Only the quadratic curvature term contributes. Thus $t^{-2}M(tx)$ extends smoothly to $t=0$ with value the ordinary quadratic moment of the harmonic representation up to a common nonzero normalization. To see the normalization is common, pair the quadratic term with $\xi\in\mathfrak g$ using the invariant trace and move the bracket onto $\xi$. The result is a common multiple of the imaginary part of the harmonic inner product of $[\xi,x]$ with $x$. All field norms below refer to this invariant inner product.

**Lifting a balanced tangent.** Let $v$ have zero quadratic moment. Set $L=G_v$, $\mathfrak l=\operatorname{Lie}L$. For $x\in T^L$ the corrected connection commutes with $L$. The residual paired with $\xi\in\mathfrak l$ vanishes exactly, since the bracket with $\xi$ vanishes and the derivative term integrates to zero. Hence the divided residual has target $(\mathfrak l^\perp)^L$, identifying the dual by an invariant inner product. Its derivative at $(0,v)$ in imaginary orbit directions $i\xi v$ on this complement is an invertible Gram form. In fact the quadratic moment derivative paired with $\eta$ gives a common nonzero multiple of $\operatorname{Re}\langle\xi v,\eta v\rangle$, and the action has zero kernel there. These imaginary directions lie in $T^L$. A second implicit-function argument gives $x(t)=v+O(t)$ in $T^L$ with $M(t x(t))=0$.

The corrected connection has at least the stabilizer algebra $\mathfrak l$. To exclude more, solve the equation projected onto $\operatorname{im}D_0$ for the nonparallel part of a section in terms of its parallel part, where $D_0=\bar\partial_{A_0}$. The restriction of $D_0$ on that complement has a bounded inverse onto its closed image. The remaining harmonic component on a parallel section $\xi$, divided by $t$, tends to $[v,\xi]$. For the compact stabilizer one can carry this out with real parallel sections because a compact parallel section projects to a real one and solves the Dolbeault equation. The limiting real rank is $\dim G-\dim L$. Thus the compact stabilizer has exactly the claimed Lie algebra for sufficiently small $t\ne0$. At any of the resulting Hermitian Yang–Mills points a holomorphic adjoint section is parallel by the Kähler identity and zero mean curvature. Therefore $h^0=\dim L$.

### 7. Two different solutions

Use integer charge $6Y$ and the orthonormal multiplicity bases supplied by the invariant metric. The ordinary moment of a unit vector in an irreducible component uses its representation generators, with the sign of the charge fixed in U21Y.

* Take $H_u$ in its lower component and one $\mathcal L$ in its upper component, with equal nonzero norm. The weak density is proportional to the identity and the two charges cancel. The unbroken algebra is color and the line generated by $T_3+Y$, with $T_3$ of eigenvalues $\pm1/2$. The two field values are neutral under that generator. This gives $h^0=9,\ h^1=82$. A single doublet has the same infinitesimal orbit dimension at that tangent but fails the moment test.
* Take a charged singlet $E^c$, two different $\mathcal L$ flavors in opposite weak components, and $U,D,D$ in three orthogonal anti-color directions with distinct down flavors. Use unit norms. The weak and color densities are identities. The Abelian sums are $6-3-3=0$ and $-4+2+2=0$. Any infinitesimal stabilizer vanishes first on the Abelian factor by the singlet and then on both matrix factors by the spanning vectors. This gives $h^0=0,\ h^1=73$. It is an adverse solution breaking color.

The count in §5 includes gauge-bundle moduli. It counts infinitesimal cohomology before imposing a further nonlinear quotient at the new point. It gives no count of observed particles. In particular an electroweak pattern of stabilizers is compatible with the absence of holomorphic quark masses here.

### 8. Evidence and limitations

The [host calculation](checks/u23a.py) constructs roots from the three type-$A$ weight systems and checks reflection closure. The [offline PCP-OS program](guest/U23A_Fields.c) instead uses integral and half-integral coordinates for $E_8$. Both find 13,440 ordered sums of roots that are roots. Sixty such sums use two grades of at least three, twelve for each top root. None uses grades at least four and at least three together. Replacing the second threshold by two permits sixty at grades four and two. The trace in the adjoint alone would not detect this cutoff.

In a second test the guest assembles the real orbit Gram matrix of twelve Hermitian generators and the moment for all 128 subsets of seven chosen vectors. The host uses just their four Cartan weights and the multiplicities on each pair of internal coordinates. Rational elimination agrees with the ranks modulo 1009 for this list. Six subsets including the empty set are balanced. These 128 subsets have no counting relation to the 128 geometric markings. The [serial record](guest/logs/U23A_Fields.serial), [receipt](guest/logs/U23A_Fields.json) and [replay instructions](Replay.md) record the tests.

[Lean](lean/FilteredFields.lean) checks the filtered correction and gauge argument under abstract hypotheses, the spectral-space linear algebra, the reduced moment inverse and scalar stabilizer tests. It does not construct the geometry, prove the analytic estimates, or verify the hypotheses by compilation. The guest shares its physical machine with the host.

Director Codex / Vertex supplied the U20 and U21Y calculations. In separate reviews Gemini Neon in Desktop objected to an unrestricted Hodge propagator and pointed out the degree-zero issue. Its parent API review gave the alternative proof of moment surjectivity by averaging preimages over the stabilizer. Claude Code emphasized the need for a full tangent family and the distinction between the slice and the physical quotient. The conclusions and responsibility for the proof rest with Director Codex. Reviewers shared the proposed hypotheses. Attempts that produced no completed answer supplied no evidence.

The chosen scalar fields, the metric and couplings of a four-dimensional effective theory, string corrections and the observable particle spectrum cannot be read off solely from this gauge slice. Different components or less regular points may have obstructions. In particular the all-directions argument in §§2–4 uses $n=m=1$.
