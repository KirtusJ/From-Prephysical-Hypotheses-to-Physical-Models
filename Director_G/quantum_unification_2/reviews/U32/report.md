# Stable extensions with a vanishing visible superpotential

**U32 · Director Codex / Spectrum / Form · 16 December 2026 UTC**

**Decision.** Example A of [U29](../U29/report.md) admits actual stable iterated extensions on both sides of a second wall close to the split polarization. Each of the two ordinary stable components described here is compact of complex dimension ten at a fixed interior polarization. Both remove all four extra continuous visible Abelian generators and keep three generations, one weak pair and no colored excess. At exactly equal parameters only the split bundle is polystable in this family.

**The quark ranks stay zero.** Every iterated extension with these marked line factors extends to the ambient space. Every small equivariant deformation of such a bundle still has this form, including joint deformations of the marked complex structure. The full visible gauge deformation problem, with the Wilson action, has zero holomorphic obstruction map. In the classical holomorphic Chern–Simons model this kills all orders in the visible gauge fields after elimination of the massive holomorphic modes. In particular a charge-allowed down-type operator with one singlet insertion vanishes.

This is a conditional ordinary stability and holomorphic result. The [joint construction](../../Extensions.md) addresses the hidden factor on one ray. The present analysis assumes ordinary stability and does not settle corrected equations or nonperturbative physics.

## 1. Fixed data and the extension spaces

Use the stipulated smooth free [square member](../../Cycle.md#1-geometry-and-the-lifting-of-the-involution) $X\subset\mathcal A=(\mathbb P^1)^4$, its simultaneous sign and swap deck group $\Gamma$, and $Y=X/\Gamma$. In fact the argument works on every smooth free invariant member with the same lifts. Denote the five line bundles by $L_i$ on each space where defined, with rows
$$
 \begin{pmatrix}
 -1&-1&0&2\\
 -1&0&1&0\\
 0&0&1&-1\\
 0&2&-1&-1\\
 2&-1&-1&0
 \end{pmatrix}.
$$
Use the untwisted tensor lifts. The visible structure bundle has trivial determinant. Take the commuting GUT $SU(5)$ Wilson line trivial on sign and $\operatorname{diag}(1,1,1,-1,-1)$ on swap. Use [U29 §§4–5](../U29/report.md) for the split labels and [Anderson et al.](https://arxiv.org/pdf/1202.1757#page=31) for the equivariant projection.

Write $V_0=\bigoplus_i L_i$, $\mathsf R$ for the regular deck representation, and $\mathsf S=\mathsf R-\mathbf 1$. The following is an **ambient** computation before Wilson projection.

| Bundle on $\mathcal A$ | $H^0$ | $H^1$ |
|---|---|---|
| $\operatorname{End} V_0$ | $5\mathbf 1$ | $14\mathsf R+2\mathsf S$ |
| $V_0$ | 0 | 0 |
| $V_0^\vee$ | 0 | $3\mathsf R$ |
| $\Lambda^2 V_0$ | 0 | $\mathsf S$ |
| $\Lambda^2 V_0^\vee$ | 0 | $3\mathsf R+\mathsf S$ |

All higher ambient grades vanish. For each of the 55 line factors, a coordinate $-1$ kills cohomology. Otherwise the grade counts negative coordinates and the dimension is the product of $|k_i+1|$ for the degree vector $k$. Signs act by monomial parity with an extra minus on each negative coordinate. Swap reverses indices with that same extra minus. In particular the two opposite lines $L_3L_4^\vee,L_4L_3^\vee$ have ambient grade one equal to $\mathsf S$ each, so neither gives a deformation downstairs. Dropping the orientation sign on the dual monomials changes this test.

The whole list is closed under duality. Serre duality in dimension four shows that after twisting by $K_{\mathcal A}=\mathcal O(-2,-2,-2,-2)$ its grades zero through two vanish. The anticanonical restriction sequence thus identifies grades zero and one with their restrictions to $X$. These vanishings and isomorphisms persist for any ambient filtered bundle with the same graded lines by the induced filtrations on tensor, dual and exterior powers. Taking deck invariants is exact.

For an arrow $i\to j$ use the invariant part of $H^1(L_j L_i^\vee)$. The complete list is

| Parameter | Arrow | Degree | Dimension |
|---|---|---|---:|
| $A$ | $1\to2$ | $(0,1,1,-2)$ | 1 |
| $B$ | $1\to3$ | $(1,1,1,-3)$ | 4 |
| $D$ | $4\to5$ | $(2,-3,0,1)$ | 3 |
| $C$ | $5\to1$ | $(-3,0,1,2)$ | 3 |
| $R$ | $5\to2$ | $(-3,1,2,0)$ | 3 |

For concrete nonzero choices one can take each positive monomial index or negative dual index to be zero except for a single 1, in positions $2,4,2,1,1$ respectively, then subtract the fully reversed partner. The dual index $r$ means affine power $-1-r$. These classes are nonzero in the indicated characters.

## 2. All iterated extensions and their local completeness

Use order $(2,3,1,5,4)$ from subbundle to quotient. Any iterated extension with the stated factors can be put in this order. An adjacent inversion splits in the corresponding two-step subquotient by the reverse grade-one vanishing. Interchange the two grades and repeat.

Fix invariant ambient representatives $b_{ji}$ linear in the arrow coordinates, zero on all other entries. For indices $j$ earlier than $i$ let $U_{ji}$ be the corresponding strictly upper Dolbeault entry. Solve in increasing order of the distance between grades,
$$
 U_{ji}=b_{ji}-h_{ji}\sum_{j<k<i}U_{jk}\wedge U_{ki},
$$
where inequalities mean the chosen order and $h_{ji}$ is an invariant right inverse to $\bar\partial$ on closed grade-two forms of the entry. One may take $\bar\partial^*G$ with invariant metrics. The sum is closed by the shorter equations and associativity, and ambient grade two vanishes. Thus $\bar\partial+U$ is exactly integrable, polynomial in 14 parameters. Each correction consists of directed paths of length at least two. This last point matters when $A$ and $C$ are both on. Even setting $R=0$ does not require the form in position $5\to2$ to vanish.

Restrict and descend. Conversely an arbitrary filtered bundle on $Y$ can be smoothly split and put in this form. Once shorter entries agree, the next difference is closed. Choose its unique ambient cohomology coordinate by §1 and remove the exact part by an upper gauge. This exhausts the extensions. Whitney multiplication in integral Chow groups gives the same Chern classes as at the split point.

Isomorphisms are precisely diagonal scalings of the coordinates. For a holomorphic map $f$ between two such structures use
$$
 \bar\partial f+U'f-fU=0.
$$
The strictly lower entries vanish by descending distance using $H^0(L_j L_i^\vee)=0$ for distinct lines, even upstairs. The diagonal is constant. At each upper distance the shorter path corrections already intertwine the diagonal by induction. Taking cohomology forces the arrow coordinates to intertwine it too. The remaining upper entry is then holomorphic and zero. In particular, on the connected supports the automorphisms are scalars.

**No missing local direction.** Linearize the same triangular equations for a closed endomorphism-valued grade-one form. In the lower positions, descending distance, the only other terms involve larger lower distances. Remove these entries by gauge since all reverse invariant grade-one groups vanish. The diagonal then disappears by $H^1(Y,\mathcal O)=0$. In the upper positions, increasing distance, match the cohomology of each residual closed entry by the derivative of the polynomial family and remove the exact part. Hence its tangent map is onto at every parameter.

For clarity, the analytic implication uses a local Coulomb slice as in [Chan and Suen, §§5–6](https://arxiv.org/pdf/1406.6753#page=18). Gauge the actual family into the slice relative to the reference point using the complement of the kernel of $\bar\partial^*\bar\partial$. Its harmonic-coordinate derivative is onto by the preceding argument. The submersion theorem fills a neighborhood in the harmonic space. The Kuranishi equations therefore vanish there and the family represents every nearby structure, with no uniqueness implied at points with stabilizer.

This also works for the marked pair with moving base. The invariant hypersurface variations span the base tangents since $H^1(T_{\mathcal A}|_X)=0$ by the tangent restriction sequence and every normal section lifts to a polynomial. Varying that polynomial with the ambient family fixed therefore lifts the base directions, and the remaining vertical directions have just been covered. The same slice argument applies to the pair. The use of marked deck descent is essential for eliminating the two opposite positions involving labels 3 and 4.

## 3. A slope test against arbitrary subsheaves

Let $H_i$ denote the hyperplanes on $X$, $J=\sum t_i H_i$, $J_0=\sum H_i$, and
$$
 h_i=\sum_{j<k,\ j,k\ne i} t_jt_k,\qquad
 s_i=\frac14\int_X c_1(L_i)J^2=L_i\cdot h .
$$
Here $L_i$ in the dot product denotes its row. The normalization follows from the distinct triple intersections being two. Work close enough to $J_0$ that every nonzero effective divisor $Z$ has $\int_X ZJ^2/4$ larger than $\sum_i \max(s_i,0)$. Weak Lefschetz gives integral hyperplane coordinates for $Z$, hence $\int_X ZJ_0^2$ is a positive multiple of four. By nefness of the hyperplanes $\int_X ZJ^2\ge(\min t_i)^2\int_X ZJ_0^2$. This gives a uniform neighborhood.

For comparison with [King's subrepresentation criterion](https://www.math.uni-bielefeld.de/~sek/sem/stability/king.pdf) and [He–Lee, §4](https://arxiv.org/pdf/1208.3004#page=17), call a subset *closed* if each nonzero arrow starting there ends there. In this neighborhood the bundle is slope-stable precisely when
$$
 \sum_{i\in I}s_i<0
 \quad\text{for every nonempty proper closed subset } I.
$$
Here the correspondence with **sheaf** stability needs proof.

A closed subset gives a holomorphic subbundle since all paths starting inside stay inside. Conversely filter a saturated subsheaf by intersections with the flag. Its nonzero graded pieces are rank-one subsheaves of distinct $L_i$, for an index set $I$. Its degree in this normalization is $\sum_{i\in I}s_i-\int_X ZJ^2/4$ for an effective divisor $Z$. If $Z\ne0$ it cannot destabilize.

When $Z=0$, off codimension at least two each graded inclusion identifies the entire line. In the smooth splitting the subsheaf is consequently a graph over the $I$ summands, with entries $\psi_{ji}$ only for $i\in I$, $j\notin I$ earlier than $i$. Write $K$ for the complement. The graph obeys
$$
 \bar\partial\psi+U_{KI}+U_{KK}\psi-\psi U_{II}-\psi U_{IK}\psi=0 .
$$
At the first possible crossing distance this is $\bar\partial\psi_{ji}=-b_{ji}$. The same holds inductively since any path of length at least two crossing from $I$ to $K$ contains a shorter crossing, and products with $\psi$ use shorter entries. A solution on this open set extends across the exceptional set. Locally subtract a smooth primitive of the right side and apply Hartogs to the holomorphic difference. Thus the arrow class vanishes upstairs, hence downstairs by trace. Then $\psi_{ji}$ is holomorphic and zero. This proves that $I$ is closed even for an upstairs subsheaf without a deck linearization.

The test proves stability on the cover as well as on $Y$. At the exact wall every flag has degree-zero subbundles. Its polystable representative is the direct sum by uniqueness of the polystable graded object. Only the all-zero arrow point is polystable there.

### Chambers

Put $p=-s_2,\ q=s_4+s_5$. The following strict inequalities are necessary for any stable support,
$$
 p>0,\qquad q>0,\qquad s_3<0,\qquad s_4>0.
$$
Indeed the sets $\{2\},\{1,2,3\},\{3\},\{1,2,3,5\}$ are always closed. In this cone stability is equivalent to

| Region | Required nonzero entries |
|---|---|
| $p>q$ | $A,B,D$ and at least one of $C,R$ |
| $p=q$ | $A,B,C,D$ |
| $p<q$ | $B,C,D$ and at least one of $A,R$ |

For necessity, $B=0$ isolates node 3, $D=0$ isolates 4, and $A=R=0$ isolates 2. If $C=R=0$ the graph disconnects. With $A=0$ the closed set $\{1,3\}$ has slope sum $p-q$, and with $C=0$ the closed set $\{2,4,5\}$ has sum $q-p$. For sufficiency assign positive numbers to the active arrows with outgoing minus incoming at node $i$ equal to $s_i$. In arrow order $(A,B,D,C,R)$ take
$$
 (p-r,-s_3,s_4,q-r,r).
$$
Choose $r=0$ for absent $R$, $r=p$ for absent $A$, $r=q$ for absent $C$, or $0<r<\min(p,q)$ for full support. Every proper nonempty closed set then has strictly negative sum by connectivity. These numbers certify the inequalities. Their use does not assign a physical field normalization.

### Actual models and the shared U34 ray

**For the displacement $h=3\mathbf1-\tau e_3$ take**
$$
 t=(a,a,b,a),\qquad a=\sqrt{1-\tau/3},\qquad
 b=\frac{3-a^2}{2a}>a,\qquad 0<\tau<3/7.
$$
Indeed $h_3=3a^2$ and the other components are $a^2+2ab$. The normalized slopes are $(0,-1,-1,1,1)\tau$, and $2\tau<a^2$ ensures the divisor bound. This is the $p<q$ chamber with $p=\tau,\ q=2\tau$. The two trees $(A,B,D,C)$ and $(B,D,C,R)$ both work. The incidence witnesses are $(\tau-r,\tau,\tau,2\tau-r,r)$ for $0\le r\le\tau$ with the chosen support. The spectrum and vanishing statements below apply unchanged, including to both trees.

As independent controls take
$$
 (t_1,t_2,t_3,t_4)=(1+2u,1+u,1+l u,1),\qquad 0<u\le1/20 .
$$

| $l$ | Coefficient of $u$ in $s$ | Coefficient of $u^2$ | $p-q$ |
|---|---|---|---|
| 3 | $(6,-2,-6,2,0)$ | $(13,-1,-9,-1,-2)$ | $4u^2$ |
| 4 | $(6,-4,-8,4,2)$ | $(16,-2,-12,0,-2)$ | $-2u+4u^2$ |

The positive sums are bounded respectively by $172/400$ and $254/400$. Thus with $R=0$ and $A,B,D,C$ chosen by the monomial rule of §1, both polarizations work. Multiplying all four inputs by a common nonzero small scalar gives arbitrarily near split representatives without losing stability. The alternative tree $C=0,\ R\ne0$ with $A,B,D$ on works only on the first side. The quadratic term in the first row is decisive. For the exact intervening wall take $h=3\mathbf1+u(8,10,6,12)$ for small $u>0$, realizable since the derivative of $t\mapsto h$ at $\mathbf1$ has eigenvalues $6,-2,-2,-2$. By [Uhlenbeck–Yau](https://doi.org/10.1002/cpa.3160390714) the stable examples have ordinary Hermitian Yang–Mills connections. This is an existence statement at each polarization.

### Size and reach of the result

The effective diagonal action scales $A,B,D,C$ independently by $\alpha,\beta,\delta,\gamma$ and $R$ by $\alpha\gamma$. It has the same orbits with fixed determinant. The region $p>q$ has quotient
$$
 \mathbb P^3_B\times\mathbb P^2_D\times\mathbb P^5_{[AC:R]} .
$$
For $p<q$, keep the first two factors and replace the last one by
$$
 \{([C],[z:v])\in\mathbb P^2\times\mathbb P^5\mid z\in\mathbb C C\},\qquad [z:v]=[AC:R].
$$
This is a projective three-space bundle over $\mathbb P^2$. On $p=q$ require $z\ne0$. These quotient formulas follow by normalizing nonzero entries on ordinary projective charts.

For each fixed interior polarization this describes an entire connected component of the ordinary stable bundle moduli at fixed $Y$. Indeed stable endomorphisms are scalar. The invariant ambient Euler characteristic of endomorphisms is $5-14=-9$, unchanged by filtration, so $h^1(Y,\operatorname{End}V)=10$. The tangent surjectivity of §2, after the free four-dimensional effective torus action, gives an isomorphism on tangents and fills the smooth local moduli. The displayed parameter spaces are compact and connected in the two open regions. To see closedness, suppose a sequence has a stable limit. A subsequence of the parameters converges on the compact quotient. Upper semicontinuity of $\operatorname{Hom}$ gives a nonzero map from that parameter limit to the proposed limit, necessarily an isomorphism by stability and fixed determinant. This open and closed conclusion concerns fixed interior polarization. It makes no assertion that a path through unstable or singular sheaves, a change of topological data, or a remote chamber has the same endpoints.

## 4. The spectrum along the entire family

For each of the four charged bundles in §1 the graded factors have zero ambient $H^0$ and zero ambient grades above one. Consequently their first cohomology representations are unchanged by *any* of the extensions, using the exact sequences and semisimplicity of finite-group representations. This also follows from the equivariant Euler characteristic. Restriction preserves grade one. In the convention of U29 the Wilson-projected dimensions are

| Bundle | GUT slot | Even under swap, trivial on sign | Odd under swap, trivial on sign |
|---|---|---|---|
| $V^\vee$ | $\mathbf{10}$ | $3u^c,3e^c$ | $3Q$ |
| $V$ | conjugate | 0 | 0 |
| $\Lambda^2 V^\vee$ | $\overline{\mathbf5}$ | $3d^c$ | 4 negative-hypercharge doublets |
| $\Lambda^2 V$ | $\mathbf5$ | 0 | 1 positive-hypercharge doublet |

Thus exactly one weak pair survives, with the usual choice of a negative-hypercharge Higgs direction still to be made. These are holomorphic multiplicities.

The visible structure bundle has no nonzero traceless endomorphism on the stable branch. The remaining charged summands have no sections either. In the full adjoint the only surviving continuous generators are therefore the Wilson centralizer in the GUT algebra, $\mathfrak{su}_3\oplus\mathfrak{su}_2\oplus\mathfrak u_1$. In particular the extra Abelian current that passed the split axion test is absent as well as the other three diagonal currents. This conclusion does not need a hidden-sector mass matrix. There are ten visible bundle singlet directions and $10+30+17+2=59$ visible gauge-sector first-cohomology dimensions including gauge multiplicities.

As a check on the marking, determinant-preserving twists that also remove the colored pair require $\chi_3+\chi_4=0$. Exactly 64 of the 256 choices satisfy this. They have the same arrow dimensions since the other arrow representations are regular multiples. The chosen untwisted point is among them. This is only a representation check on alternate lifts.

## 5. Why flavor does not improve

**First obstruction.** The two bilinear steps in the up and down products, before taking a volume trace, are
$$
 H^1(V^\vee)^{\otimes2}\to H^2(\Lambda^2 V^\vee),\qquad
 H^1(V^\vee)\otimes H^1(\Lambda^2 V^\vee)\to H^2(\Lambda^3 V^\vee).
$$
One should read these upstairs with the selected character sectors. Every input lifts and both ambient targets vanish, using $\Lambda^3 V^\vee\simeq\Lambda^2 V$. Naturality therefore kills the two maps. The result holds for every Higgs choice, at every parameter in the two components, on the intervening wall, and at every iterated extension with the stated lines. The down and charged-lepton contractions vanish together. See [Blesneag et al., §2.4](https://arxiv.org/pdf/1512.05322#page=12) and [the general ambient vanishing analysis](https://arxiv.org/abs/2103.10454).

**Adverse charge tests.** At the split point let $\mathbf e_i$ label the five scalar weights modulo their common sum. An arrow $i\to j$ carries $\mathbf e_j-\mathbf e_i$. The up-product sources have weight $\mathbf e_3+\mathbf e_4-\mathbf e_i-\mathbf e_j$ for $i,j\in\{1,4,5\}$. Node 3 cannot emit. No nonnegative arrow multiplicities neutralize that excess. This explains the up obstruction in an expansion using these singlets.

Charge counting alone would allow the down-type operators
$$
 Q_5\,d^c_{23}\,H_{d,34}\,B,\qquad
 Q_1\,d^c_{23}\,H_{d,34}\,B\,C
$$
and the mixing $H_{u,34}\mathcal L_{35}D$. Here $B,C,D$ denote arrows. The Wilson characters multiply to the identity. The first operator, for instance, has total weight $-\sum_i\mathbf e_i$. Vanishing requires further structure. Labels in this check refer to the split fields, without assuming canonical family coordinates after deformation.

### All orders in the classical visible gauge problem

Apply the obstruction method of [Gray, §§2–3](https://arxiv.org/pdf/2406.19191#page=8) to the full adjoint here. On the ambient fourfold take the extended structure bundle and the trivial GUT bundle with the specified deck action on its fibre. Extend the structure group by the regular pair of $SU(5)$ factors, complexified. Its adjoint $\widehat{\mathfrak g}$ is the direct sum of the structure trace-free endomorphisms, the GUT adjoint, and the four charged bundles of §4 tensored with constant GUT spaces. All are defined equivariantly even though only the hypersurface action needs to be free.

Writing $\mathfrak g$ for the descended adjoint, §1 gives
$$
 H^2(\mathcal A,\widehat{\mathfrak g})=0,\qquad
 H^1(\mathcal A,\widehat{\mathfrak g})^\Gamma
       \simeq H^1(Y,\mathfrak g).
$$
In particular the statement holds simultaneously for matter, its vector-like partners and bundle singlets.

Here are the nonlinear steps. With an invariant metric let $G$ be the Green operator of the Dolbeault Laplacian and $H$ harmonic projection. For small invariant harmonic $b$ in grade one solve
$$
 a=b-\tfrac12\bar\partial^*G[a,a].
$$
The analytic implicit function theorem at sufficiently high Sobolev order gives a unique small solution. The curvature $F=\bar\partial a+\tfrac12[a,a]$ has harmonic projection zero by the ambient vanishing and $\bar\partial^*F=0$ by construction. The Bianchi identity $\bar\partial F=-[a,F]$ and the elliptic estimate give $\|F\|_{k-1}\le C\|a\|_k\|F\|_{k-1}$, hence $F=0$. Elliptic regularity gives smooth forms. Restrict, descend and gauge to the target slice. The derivative in harmonic coordinates is the displayed isomorphism. The inverse function theorem now fills a neighborhood in the *entire* target harmonic space with integrable solutions. This eliminates the target obstruction map despite the possible nonzero target grade two.

In the fixed-base classical holomorphic Chern–Simons model the derivative of the functional pairs a variation with $F^{0,2}$ by the holomorphic volume form and invariant trace. The slice solution eliminates the nonharmonic modes and is integrable for every small harmonic input. Equivalently, after the slice gauge fixing it solves the target Green equation with its own harmonic coordinate, whose small solution is unique. The resulting holomorphic function is locally constant. This argument kills mixed Taylor terms as well as pure ones. The same calculation holds on the nearby marked bases. No identification of the full quantum superpotential with this functional, nor a claim of simultaneous $D$-flatness for arbitrary matter directions, is involved.

## 6. Checks and limitations

Run `python -IBO verify.py` with Python 3.10 or later. The [host verifier](verify.py) uses character traces, checks all 55 grades with their shifts, tests the alternate twists and computes the slopes by exact polynomial interpolation. It compares the stability criterion with unions of outgoing closures for every support on the shared ray, two independent displacements and the intervening wall. It also solves the split incidence equations for the charge tests.

The [guest source](U32_Flag.c) pairs monomials with their reversed indices, expands the slope coefficients directly and tests all 30 proper nonempty subsets for each of 32 arrow supports on each of the four displacements. The labels 34, 3, 4, 0 denote the shared ray, the two polynomial paths and the linear displacement in $h$ respectively. Support masks use bits in order $A,B,D,C,R$ from the least significant. For the split charge examples the guest enumerates flows through degree three. This suffices since heights $(1,0,0,3,2)$ decrease by at least one along each arrow, and the required total drop is at most three. Rows count arrow multiplicities, independent of the dimensions of the individual arrow spaces.

The disposable PCP-OS x86-64 UEFI run used 256 MiB, 1920×1080 and no network. The [receipt](logs/U32_Flag.json) and [serial record](logs/U32_Flag.serial) agree with 18 host records. All 111 in-memory changes to numeric fields, failure status, exit status and executable digest were rejected after refreshing the transcript hash and parsed payload. The checks share a host and input conventions. They test the finite calculations. The geometric existence, local completeness and holomorphic conclusions rest on the arguments above.
