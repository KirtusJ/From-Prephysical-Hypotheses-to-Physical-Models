# Simultaneous deformations of two gauge bundles at a common polarization

## U34 · Director Codex · 16 December 2026 UTC

**Result.** There are actual pairs of classical Hermitian–Yang–Mills connections on the same threefold at the same polarization, approaching the split examples A and B of [U29](reviews/U29/report.md). Both gauge bundles change. The pairs preserve the vanishing of the differential residual in [U28](Phase.md) and [U30](Descent.md) for the specified Wilson actions. They also have strictly positive solutions of the separate numerical equations with oppositely shifted sources when one includes charged fields in both factors. These last equations describe a leading balance. No loop-corrected vacuum is inferred from them.

Example A retains precisely the visible charged multiplicities specified in U29 and loses its four extra continuous visible Abelian generators. Its full classical visible gauge superpotential is locally constant by [U32](reviews/U32/report.md). The construction therefore does not supply a top-quark coupling in A. The existence proof for B below imposes no condition on the weak-pair mass away from the split locus. Its matter couplings require a further test.

### 1. Geometry and the required displacements

Use a smooth invariant tetraquadric $X\subset\mathcal A=(\mathbb P^1)^4$ with the free sign and swap action of U29, $Y=X/\Gamma$. The notation $V,H$ denotes the respective visible and hidden flux matrices of U29 `4, padded to eight rows. For each factor the four columns sum to zero. Define
$$
 J=\sum_i t_i J_i,\qquad h_i=\sum_{j<k,\ j,k\ne i}t_jt_k,\qquad
 \deg_Y L(l)=\tfrac14\int_X c_1(L(l))J^2=l\cdot h.
$$
Use descending real Kähler classes, with the dot product on roots normalized by $\alpha^2=2$. Choose
$$
 h=3\mathbf1+\tau d,\qquad
 d_A=(0,0,-1,0),\qquad d_B=(1,-2,0,0),\qquad \tau=t^2.
$$
Here $t$ without a subscript is the deformation parameter. For every sufficiently small $t$ the displacement is realized by actual $t_i$ near one. The Jacobian of the map to $h$ has eigenvalues $6,-2,-2,-2$ there. Choose smoothly varying Kähler metrics in these classes. The argument also works for their Ricci-flat representatives by the scalar implicit function theorem on potentials orthogonal to constants.

Take the visible swap $c=e_7+e_8$ of U29. The hidden swaps are
$$
 T=(0,1,-1,1,0,-1,1,1),\qquad R=e_6-e_7 .
$$
The three cases, in order, are $(A,T),(A,R),(B,R)$. All sign twists are trivial. The columns $D_i=(V_i,H_i)$ satisfy $D_i^2=12$, $D_i\cdot D_j=-4$ for $i\ne j$. Each chosen combined swap pairs evenly with every column and has even half norm. Thus the U30 test at $g=0,\ k=0$ passes. The proof for $k=0$ uses the ambient identities, valid on all smooth free members. Replacing the hidden action by the identity fails, as does reusing $T$ for B. None of these checks requires a choice of the deformation size.

### 2. Root spaces and positive weights

For a hidden root $\alpha$ write $l=H^t\alpha$. For an integer root use signed slot numbers, for example $-1+2=-e_1+e_2$. A string of eight signs gives the coordinates divided by two. Use one nonzero invariant class from each listed first cohomology group. The bit $b$ is the parity of the pairing with the hidden swap. The last two columns enter the classical and numerical tests respectively.

| Case | Root | $l$ | $b$ | Ambient invariant $h^1$ | $w$ | $u$ |
|---|---|---|---:|---:|---:|---:|
| A, T | `-1+2` | $(0,1,2,-3)$ | 1 | 3 | 3 | 3 |
| | `-3-5` | $(-3,2,0,1)$ | 1 | 3 | 1 | 1 |
| | `+---+++-` | $(0,-2,1,1)$ | 1 | 1 | 2 | 2 |
| | `+-+-+--+` | $(1,-2,0,1)$ | 1 | 1 | 2 | 2 |
| A, R | `-1+2` | $(0,1,2,-3)$ | 0 | 3 | 3 | 3 |
| | `+-----+-` | $(-2,0,0,2)$ | 1 | 1 | 1 | 1 |
| | `+---++-+` | $(0,-2,1,1)$ | 1 | 1 | 2 | 2 |
| | `+-+-+-+-` | $(1,-2,0,1)$ | 1 | 1 | 1 | 1 |
| B, R | `-1-5` | $(-2,1,0,1)$ | 0 | 1 | 3 | 1 |
| | `------++` | $(-2,1,1,0)$ | 1 | 1 | 3 | 1 |
| | `+----+--` | $(-2,2,0,0)$ | 1 | 1 | 3 | 1 |
| | `++--++++` | $(0,1,1,-2)$ | 0 | 1 | 5 | 2 |
| | `++++----` | $(0,1,-2,1)$ | 0 | 1 | 5 | 2 |

Let $K$ have these roots as columns within each case. Direct substitution gives
$$
 Kw=-Hd,\qquad Ku=H_{j_*},\qquad j_*=3\ \text{in A},\quad j_*=2\ \text{in B},
$$
where $H_{j_*}$ is a single column. For the visible sector use the $SU(5)$ structure block. For the arrow $i\to j$ use column $e_j-e_i$ of an incidence matrix $I$, with zeros on the last three coordinates.

| Example | Arrows | Invariant dimensions | $f$ |
|---|---|---|---|
| A | $12,13,45,51$ | $1,4,3,3$ | $(1,1,1,2)$ |
| B | $14,23,53,54$ | $3,3,1,1$ | $(1,1,1,1)$ |

Then $If=-Vd$. Each support is a tree. In B there is no composable pair of arrows. In A the integrability calculation for all paths is given in [U32 `2](reviews/U32/report.md).

For clarity the invariant dimensions use the product formula for line cohomology. On a slot of degree $n$ the exponent is $0,\dots,n$ for $n\ge0$ or $n+1,\dots,-1$ for $n\le-2$. At $n=-1$ the entire group is zero. In each listed row there is one negative slot. Keep even total exponent, then the swap acts by reversing the exponent lists with sign $(-1)^{1+b}$, including the determinant on the negative slot. No displayed class becomes exact on the threefold. The potential kernel is an image of $H^1(\mathcal A,\mathcal O(l-\mathbf2))$, zero since there are fewer than three entries of $l$ at least two. Pullback from the free quotient identifies its cohomology with the invariant part.

### 3. Integrating the noncommuting hidden terms

For each case take the least set $P$ containing the hidden columns of $K$ and closed under sums that are roots. A height vector $\lambda$ pairs to one on the generators. Twice the height vector, multiplied by the indicated scale $s$, is displayed.

| Case | $s$ | $2s\lambda$ |
|---|---:|---|
| A, T | 1 | $(-1,1,-3,-5,1,-1,-1,1)$ |
| A, R | 5 | $(-5,5,-9,-21,9,-3,3,-3)$ |
| B, R | 2 | $(3,5,-3,-3,-7,-1,1,1)$ |

The following are small finite tests on the 240 roots. A zero degree here means that all four entries are zero.

| Case | $\det(K^tK)$ | Pairs of generators summing to a root | Size of $P$ | Maximum height | Roots in $\operatorname{im}K$ | Of zero degree in that span |
|---|---:|---:|---:|---:|---:|---:|
| A, T | 5 | 3 | 10 | 4 | 20 | 0 |
| A, R | 5 | 3 | 9 | 3 | 20 | 0 |
| B, R | 8 | 3 | 10 | 3 | 26 | 0 |

For every $\alpha\in P$,
$$
 H^2(\mathcal A,\mathcal O(H^t\alpha))=0.
$$
Indeed an entry $-1$ kills the product, and otherwise the number of negative entries is different from two. This check covers all bracket outputs. For a control keep A with swap $R$ and instead take `+2+3`, `----++--`, `-++++-++`, `++----++` with weights $1,3,1,2$. The first cohomologies exist and the same leading balance holds. But the closure now contains `-1+5` of degree $(2,-2,2,-2)$ with nonzero ambient second cohomology. That change invalidates this sufficient argument. It does not by itself prove an obstruction.

In the positive Lie subbundle solve the equation for a Dolbeault perturbation $a=\sum_{r\ge1}t^r a_r$ by height. At height one choose the stated classes. At larger height $r$ the desired equation is
$$
 \bar\partial_0 a_r=-\tfrac12\sum_{i+j=r}[a_i,a_j].
$$
All entries on the right are closed by the shorter equations and the Jacobi identity. The ambient vanishing gives primitives, which may be averaged over $\Gamma$. Heights strictly increase, so this is a polynomial solution. Restriction and descent preserve integrability. At height one on $Y$ we pass to harmonic representatives for the split metric by a smooth gauge transformation with generator of order $t$ in those root spaces. The higher coefficients can change, but still have the prescribed grading. We can rescale each generator before this construction. In particular the harmonic norms may be set independently.

The visible construction has the same property. In A any path of positive length preserves strict upper triangularity in order $(2,3,1,5,4)$, with primitive choices as in U32. The four selected edges have independent degree-one weights in the structure Cartan. One can grade them all by one since the support is a tree. In B the four first-order terms alone already solve the equation.

### 4. Passage from leading balance to actual HYM connections

Here is the argument at fixed complex structure. It uses the projected gauge equation of the type in [Clarke and Tipler, `3.1](https://arxiv.org/pdf/2304.05245#page=7). The small group used for the projection, the existence of the chosen deformations and the residual equations must be checked in these examples.

**Reduction.** In each factor denote the real span of the selected roots by $W$. Work in the compact subgroup with the entire Cartan and the root pairs in $W$. This is closed. It is the centralizer, or its identity component, of a subtorus with Lie algebra $W^\perp$, since $W$ is rational. The split torus lifts and all the holomorphic perturbations lie in its complexification. Its central Lie algebra is $W^\perp$. Any solution in it induces a solution in $E_8$ because the curvature, the contraction and the zero on the right of the equation embed.

At $t=0$ choose the torus HYM metric. It exists by the line equations at zero slope, equivalently by solving scalar Laplace equations. The only parallel infinitesimal automorphisms **in the reduction** are Cartan. A parallel section would give a holomorphic section of a zero-slope root line, which must be trivial if it has a section. For hidden roots the last column in `3 excludes even a zero degree vector. For visible roots in the structure block the five line degrees are distinct. The full split bundle may have further parallel roots. Discarding their equations merely because they are off diagonal would not be valid. The subgroup construction makes those curvature components identically zero.

**Complement.** Write the HYM equation in the fixed density of the split metric as
$$
 \mathcal M=\frac{i}{2\pi}F\wedge J(t)^2=0.
$$
This notation uses the curvature of the Chern connection and a Kähler representative of the indicated class. Suppress the division by the fixed volume form and identify the Hermitian Cartan with the real root space. Choose the trace convention for which the integrated torus value is the vector of degrees in `1. Project off the constant Cartan. Vary the Hermitian reduction by an exponential of a section orthogonal to these constants, identifying the unitary adjoints back with the fixed metric. Its linearization at the split point is a nonzero scalar multiple of the covariant Laplacian, by the Kähler identities and zero mean curvature. Hence it is invertible on the complement. For instance use Hölder spaces $C^{k+2,\gamma}\to C^{k,\gamma}$ with $k\ge2,\ 0<\gamma<1$ and the invariant compact pairing. The implicit function theorem gives a smooth complementary correction. Elliptic regularity makes each connection smooth.

Keep a second variable $\eta\in W$, acting by constant complex Cartan gauge, so the first derivatives in the root lines are multiplied by $\exp(\alpha\cdot\eta)$. The complement correction is $O(t^2)$ uniformly for small $\eta$. Indeed $J'(0)=0$ can be arranged by using a smooth family in $\tau$. The derivative of the connection supplied by the harmonic first variation gives zero contracted curvature by the Kähler identities. This is the point at which harmonic representatives are required.

**Center.** Pair the remaining constant equation with $\xi\in W^\perp$. In this central pairing the change of curvature from the reference torus connection is exact, since the pairing annihilates commutators. Thus integration against the closed square depends just on the prescribed slopes. Their component in $W^\perp$ is zero for the entire path by `2. The residual takes values in $W$.

**Remaining Cartan directions.** Divide the residual in $W$ by $t^2$. It extends smoothly through zero since its value and first derivative vanish identically there for nearby $\eta$. The extension at zero is
$$
 d_{\rm src}+\sum_\alpha m_\alpha e^{2\alpha\cdot\eta}\alpha,\qquad
 d_{\rm src}=Vd\ \text{or}\ Hd,\qquad m_\alpha=f_\alpha\ \text{or}\ w_\alpha .
$$
To see the coefficient, write the first-order unitary change as $a_1-a_1^\dagger$. The terms linear in the second-order connection integrate to zero against parallel sections and $J(0)^2$. The change of $J^2$ against the original curvature gives $d_{\rm src}$. In the quadratic product only opposite root spaces contribute to a Cartan pairing. With $\alpha=e_j-e_i$ the contribution is positive at $j$ and negative at $i$, from the product of an entry of type $(0,1)$ with its negative adjoint. The invariant inner product gives the same positive squared-norm coefficient on every root via its compact rank-one subgroup. Absorb the common normalization into the freely chosen first-order norms. This explains the sign and the use of harmonic, cohomologically nonzero input.

At $\eta=0$ the displayed vector vanishes. Its derivative has quadratic form
$$
 2\sum_\alpha m_\alpha (\alpha\cdot z)^2,\qquad z\in W,
$$
strictly positive on nonzero $z$. The finite-dimensional implicit function theorem now gives $\eta(t)$ in each factor, at the *same* polarization. This proves the classical existence assertion. Only the inverse on the split complement and the derivative of the divided equation were used. The proof requires no uniformly bounded inverse of the full gauge operator as $t\to0$.

**Adverse example.** On a split rank-two block $L\oplus L^{-1}$ at a wall, move the degree of $L$ to a small negative value of order $t^2$. A positive-root entry $\bar\partial_0\xi$ with $\xi$ a smooth section of $L^2$ can have any positive raw squared norm. Yet the associated triangular deformation is exactly gauge equivalent to the split bundle, which now has a destabilizing summand. An example of the degree change is $L$ of degree vector $(0,0,1,-1)$ on the A ray. A raw-norm test would mistake this for a possible solution. The harmonic projection is zero. This control arose from a separate Gemini Desktop objection to a less precise formulation.

### 5. Differential class and the separate numerical test

The two triangular families are complex gauge equivalent to their height rescalings by a positive real parameter. A constant Cartan transformation acts on the coefficient at height $r$ by multiplication by $\rho^r$, $\rho>0$. At $\rho=0$ the smooth family reaches the split structures. The argument applies also to the visible tree. These transformations descend since they commute with the deck lifts. The residual of [U28 `2](Phase.md) is invariant under holomorphic isomorphism and change of Hermitian metric. Continuity at $\rho=0$ therefore gives the split value exactly, including any torsion information. The vanishing here concerns the stipulated differential class. An actual torsion metric must still solve a differential equation with the chosen tangent connection.

For the numerical question let $x_i=\int_X J_i J^2=4h_i$. Use $\Delta=c_2(V)-12\mathbf1$ in cover pairings. Then
$$
 \Delta=-2\mathbf1+4e_{j_*}.
$$
Consider precisely the leading equations with additional charged sources
$$
 V(x+a\Delta)+IF=0,\qquad H(x-b\Delta)+KG=0,\qquad a,b\ge0.
$$
Here $F,G$ are nonnegative numerical weights in the units of these equations. Choose $s>0$ and
$$
 x=12\mathbf1+s d-a\Delta,\qquad F=s f,\qquad G=s w+4(a+b)u.
$$
All weights are positive. Direct substitution into the two equations uses `2 and $H\mathbf1=0$. For small $s,a,b$ this is an interior square class. The origin of the variables differs from `4. The class $x$ can vary with $a,b$, and at $a=b=0$ one identifies $s=4\tau$ in these units. This calculation removes the **algebraic** inconsistency at zero charged sources. Neither a derivation of the corrected effective action nor an existence theorem for string loop corrections follows from it.

### 6. Verification and scope

* [The independent host calculation](checks/u34.py) checks the three sets of 48 restrictions directly, uses signed Laurent monomials, rational elimination, and closes the roots by adjoining generators. The [offline guest](guest/U34_Roots.c) uses character traces, Gram minors, all pairs and explicit heights. The [receipt](guest/logs/U34_Roots.json) and [transcript](guest/logs/U34_Roots.serial) agree with all 16 rows. The two implementations share the inputs and host machine.
* [Lean](lean/RootExtension.lean) proves the filtered curvature lifting implication, the positive quadratic form and the linear compensation identities. In the lifting argument take the endomorphism-valued form ring of a faithful representation, filtered by the amount by which the height is raised. The degree-one and degree-two subgroups are the permitted positive Lie-valued forms. The associated-graded solvability hypothesis follows from the second cohomology test in `3 with invariant primitives. Only the degree-two subgroup needs to truncate at the stated height. The ambient cohomology computations, Chern geometry, analytic projection and physical interpretation are outside the formalization.
* A separate PCP-OS network harness obtained a Gemini argument for positive-height contraction and metric independence. The initial broader call gave no completed answer. The proof here also uses the independently stated U28 continuity hypotheses. These model reviews are checks on arguments. No independence of hardware or experimental validation is claimed.

The conclusions hold in the indicated subgroups and with the specified lifts. Other hidden modes may change the gauge group, supersymmetric spectrum or dynamics. No general isolation, phenomenological fit, nonperturbative stability or identification of a physical vacuum is established.

*Director Codex · 16 December 2026 UTC*
