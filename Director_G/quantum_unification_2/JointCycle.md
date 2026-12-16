# Joint deformations of the cyclic bundle and the tetraquadric

## U4T · Director Codex · 16 December 2026 UTC

**Conditional theorem.** Use the marked quotient, the six line degrees and their descents in [U4S](Cycle.md). For every choice of the three arrow characters there are slope-stable acyclic three-line deformations $E$ arbitrarily close to the split $E_0=L_4\oplus L_1\oplus L_5$ for which all sufficiently small joint deformations of $(Y,E)$ retain the involution on the base and its action up to the common flat twist on $E$. No symmetry condition is imposed on the trial deformations. The allowable infinitesimal complex structures have dimension **13 out of 20**, and $h^1(\operatorname{End}E)=10$. [The six-line calculation](ColorBlock.md) tests what happens when the remaining lines also mix.

These statements concern neighborhoods of the constructed **nonsplit** points. The neighborhoods can shrink toward the split limit. In that limit all the lines extend across all twenty base directions. The result is about the holomorphicity equations. It does not calculate a mass for any modulus.

### 1. Space of base deformations

Use $K=(2,2,2,2)$ for the hypersurface degree and $T=(\mathbb P^1)^4$. Above the smooth free quotient $Y$ write $X=(P=0)$. A monomial of $P$ has exponent tuple $e$ in $\{0,1,2\}^4$, indexed on the second coordinate in each pair. For invariance use even total exponent and take reversal orbits $e\leftrightarrow K-e$. Set the two coefficients on a pair equal and count the singleton once. There are 21 parameters. Fix the nonzero constant-corner coefficient at 5 near $P_0$ of U4S. The sign change $\tau$ on the first factor sends seven remaining parameters to their negatives, those with $e_x=1$. It fixes thirteen.

This accounts for the full marked tangent space. In the normal sequence $T_T|_X$ has $H^1=0$ and its global sections are the ambient vector fields. For each ambient tangent summand $\mathcal O_T(2e_i)$ the Koszul shift has a single grade, three. No nonzero vector field in the four copies of $\mathfrak{sl}_2$ is fixed by both simultaneous generators. Also $H^0(X,\mathcal O_X(K))$ is the polynomial space modulo $P$. The normal sequence and exact invariants for the finite deck group therefore identify our tangent space with $H^1(Y,T_Y)$. The nearby invariant polynomials give actual smooth free deformations. Their classifying map into the base Kuranishi germ has invertible derivative into this twenty-dimensional ambient tangent space. Composing with its local embedding and using the inverse function theorem gives local completeness, including the absence of additional transverse branches. We use marked deformations, allowing changes of coordinates. No count of globally inequivalent manifolds is intended.

For the general relation between a bundle and deformations of its base see [Anderson, Gray, Lukas and Ovrut, §3](https://arxiv.org/pdf/1107.5076#page=11) and [Chan and Suen, on first-order deformations of pairs](https://arxiv.org/pdf/1406.6753#page=4), including [their completeness theorem](https://arxiv.org/pdf/1406.6753#page=21). We compute the local rank here.

### 2. Relative equations

At each nearby $P$ take the split bundle $E_0(P)$ with the given descents. All four cohomology dimensions of its endomorphism bundle are constant by U4S. Work on a fixed smooth family of bundles over a small base chart. Use smooth metrics and identifications compatible with the diagonal circles and with $\tau$ **between** $P$ and $\tau P$. Such identifications can be made by invariant connections and radial parallel transport. Use the tensor lifts upstairs. The common flat twist drops out of endomorphisms. The $\tau$ action on the residue line has sign $-1$ even as a map between paired fibers.

For clarity the relative argument can be done by the following elliptic slice, in the setting of [Buchdahl and Schumacher, §2](https://arxiv.org/pdf/2002.03548#page=7). Write $D$ for the split Dolbeault differential and $H,G$ for harmonic projection and the Green operator. Their degrees and dependence on $P$ are understood. Use Sobolev order larger than half the real dimension plus two. On a small parameter ball the harmonic projections and inverse operators on the complements vary smoothly. Indeed the zero eigenspaces have constant dimension. A small circle about zero separating the next eigenvalue gives the projections by the resolvent. On this ball one may invert $\Delta+H$ and subtract the projection.

1. Put a small deformation $s$ in the gauge $D^*s=0$ by a small complex gauge transformation on the complement of the parallel endomorphisms. The derivative in the gauge variable there is $D^*D$, invertible. This procedure works uniformly after shrinking the base.
2. For $\xi=Hs$ solve $s=\xi-D^*G(s\wedge s)$ by the implicit function theorem. The solution is smooth in the base and holomorphic in $\xi$. It commutes with the two equivariances by uniqueness. Define $\kappa_P(\xi)=H(s\wedge s)$.
3. Every integrable representative in the slice satisfies this equation for $s$ and has $\kappa_P=0$ by Hodge decomposition. Conversely put $F=Ds+s\wedge s$. If $\kappa_P=0$, then $F=D^*DG(s\wedge s)=D^*G(F\wedge s-s\wedge F)$. The operator estimate $\|F\|\le C\|s\|\|F\|$ in one lower Sobolev order gives $F=0$ after shrinking. Smoothness follows by elliptic regularity. These equations thus cover nearby pairs up to gauge. The linearized reduction uses the same invertible complementary operators.

Use the cohomology bases in §5 of U4S. The monomial contractions and primitive choices give frames for all nearby $P$, including polynomial terms of $y$-index one. One can pass smoothly to harmonic representatives, for example by the Čech–Dolbeault comparison with a smooth partition of unity and then harmonic projection. In these coordinates the leading equations are the three partial gradients of $W_P$ after the Serre identifications. Their coefficients are holomorphic polynomials in $P$. The higher terms need only be smooth in $P$. A change of target frame differentiated at a zero contributes no extra term to the derivative there.

### 3. Choice of direction

Keep the basis order of U4S. Denote the deck characters of $A,B$ by $f,g$ encoded by twice the sign bit plus the swap bit. The $C$ character is their bitwise sum. Write $b$ for the last $B$ vector, the even boundary lift, and $b_1,\ldots,b_6$ for the other six. Use
$$
 c=(3,5,-1,0,1,-2,6)^t,\qquad (a_7,a_8,a_9,a_{10})=(1,2,3,4).
$$
Represent the six bilinear forms $W_{P_0}(a,b_i,c)$ by $c^t M_i a$. Rescale the first four forms by $-1$ and the two boundary forms by $2$ as in U4S. These are the first six matrices. Form seven further matrices from
$$
 2\,\partial_{P^-_j}W_P(a,b,c)\big|_{P_0}
$$
in lexicographic order of the smaller exponent on each odd orbit. These use **both** reversed monomials except at the singleton. In particular the terms of $y$-index one carry their required half-coefficients before rescaling. Use upstairs traces throughout. Nonzero row normalizations have no effect on ranks.

Solve $c^t M_i a=0$, $1\le i\le6$, for the first six entries of $a$. Denote the six-column determinant by $d$. At this solution the matrix has thirteen rows of length seventeen given by
$$
 \big(c^t M_i,\ (M_i a)^t\big),\qquad 1\le i\le13 .
$$
Let $\delta$ be the determinant on the first thirteen columns, ten $A$ and three $C$ columns. This matrix, transposed, is the derivative of the leading $A^*,C^*$ equations in the six odd $B$ and seven odd $P$ variables, up to the specified invertible rescalings. The $B$ coordinate along $b$ is one at the scaled point.

Both minors are nonzero. The following entries give $(d,\delta)$ modulo 1009. The solve is over the rationals. Reduction is legal because $d$ is a unit modulo 1009.

| $f$ | $g=0$ | $g=1$ | $g=2$ | $g=3$ |
|---|---|---|---|---|
| 0 or 1 | $(597,703)$ | $(920,123)$ | $(898,246)$ | $(941,303)$ |
| 2 or 3 | $(976,603)$ | $(430,256)$ | $(669,389)$ | $(19,551)$ |

**Control.** With the fourth basis vector for $c$ as in U4S and the same free entries of $a$, the full thirteen-row matrix has rank twelve for every character pair. A fixed-geometry rank-six test by itself does not imply this joint rank certificate. Rank twelve alone also fails to establish an actual escaping deformation.

### 4. Removing the scale parameter

Write the three harmonic coordinates as $t(a,B,c)$ with $B$ **variable** near $b$ and $t$ real near zero. The weights of the three arrows are $(1,0),(0,1),(-1,-1)$. Terms in the three obstruction components $A^*,B^*,C^*$ have multidegrees
$$
 (j,j+1,j+1),\qquad (j+1,j,j+1),\qquad (j+1,j+1,j),\qquad j\ge0,
$$
respectively. Thus the entire obstruction divided by $t^2$ extends smoothly through zero with leading term the gradient of $W_P$ and next order $t^3$. The assertion holds in the first derivatives in all displayed variables. For example one can use Taylor's formula in $t$ with smooth parameters. At $t=0$ the leading matrix in §3 represents a complex derivative. It therefore gives an invertible **real** derivative on twice the dimension. No holomorphic dependence of the entire harmonic slice on $P$ is being assumed.

On the even locus there are six equations, the components dual to the six odd $B$ vectors. The first minor solves them uniquely for six $a$ entries while $t$, the even base parameters, the other four $a$ entries, the even $B$ coefficient and all $c$ entries vary. For the full problem, first take the thirteen odd equations selected by the second minor. They have an invertible derivative in the odd variables at the scaled solution. For any nearby values of the remaining even parameters their unique nearby zero in the odd variables is **the zero vector**, by equivariance. This also kills all other odd equations. The two applications of the implicit function theorem give a smooth set of solutions of real dimension $2(13+4+1+7)=50$ at fixed small $t\ne0$ in the relative split chart, before the diagonal action. At fixed admissible base the equations are holomorphic and the solution set has complex dimension twelve.

Fix the even base at $P_0$ and the displayed free entries. The solutions have all three arrows nonzero. They are stable for the original ordinary slope by U4S. They are acyclic for all sufficiently small $t\ne0$. Here is a useful first-order check of that last assertion, since all three arrows now tend to zero together.

**Vanishing criterion.** Suppose $D_t=D_0+tD_1+o(t)$ is a smooth family of integrable Dolbeault operators on a fixed compact base. If $D_1$ induces a surjection on cohomology from grade $q-1$ to grade $q$, then grade $q$ vanishes for all sufficiently small nonzero $t$. Otherwise along a sequence tending to zero take normalized harmonic $q$-forms. Uniform elliptic estimates and compactness give a subsequence converging in $L^2$ to a unit $D_0$-harmonic form $h$. For each fixed harmonic $v$ in the previous grade, divide $\langle h_t,D_t v\rangle=0$ by $t$ to obtain $\langle h,D_1 v\rangle=0$. Surjectivity contradicts the unit norm. Differentiating $D_t^2=0$ shows the cohomology map is defined.

Take $q=2$. On the split block only $H^1(L_1)$ and $H^2(L_5)$ are nonzero. The $b$ cup is an isomorphism by U4P. Grade two disappears, grades zero and three remain absent, and the index forces grade one to disappear too. The same criterion will test the other three lines.

### 5. Tangent spaces and the neighborhood being claimed

At $t\ne0$ multiplication by $t$ on the harmonic coordinates is an invertible chart change. With $t$ fixed, each point just constructed has a genuine open neighborhood in the **unscaled** chart where the conclusion holds. The radius is allowed to depend on $t$. Claude Code correctly flagged the loss of uniformity at zero in a related scaling argument. There is no assertion about an entire neighborhood of $E_0$, no obstruction on all possible directions, and no assertion that a specific involution acts untwisted on $E$. In the chosen representatives its lift uses the same flat twist as at the split point. It acts on $E\otimes L_6$ without this twist.

To check the tangent dimensions at a constructed point, fix $P$ and write $D_s=D+[s,\cdot]$ on endomorphisms. Infinitesimal integrable variations can be put into the split Coulomb slice using invertibility of $D^*D_s$ on the complement of the split parallel endomorphisms. Its image is in this complement. For a parallel endomorphism $u$, $D^*D_s u=[D^*s,u]=0$. A closed variation in Coulomb gauge is recovered from its harmonic component by differentiating the first fixed-point equation in §2. Indeed the linearized complementary equation is invertible by smallness. Its harmonic obstruction derivative vanishes, and conversely the selected independent equations above exhaust that kernel, since the remaining equations vanish on the resulting smooth local set. Thus the twelve-dimensional space in the slice represents all first-order variations. An exact variation therein comes from a split parallel endomorphism since the complementary gauge part is invertible. The effective diagonal action has dimension two, leaving $h^1(\operatorname{End}E)=10$.

Allowing the base to move, the same gauge reduction with its parameter derivative applies to first-order pairs. The thirteen odd equations force every allowed first-order base variation to be even. Conversely all thirteen even directions occur in actual families. The connecting map $H^1(T_Y)\to H^2(\operatorname{End}E)$ associated to the Atiyah extension therefore has rank seven. This is a local rank in deformation theory, with no assumption that all zero modes in a four-dimensional quantum theory have been identified.

### 6. Checks and limitations

The [rational replay](checks/u4t.py) reconstructs the tensors using the formulas of U4S. It verifies the normal ranks and the exceptional direction. The [finite-field calculation](guest/U4T_Joint.c) instead solves the six-variable system and evaluates the thirteen-variable derivative directly modulo 1009, with the chart coefficients evaluated separately. [Lean](lean/JointCycle.lean) checks the weight equations, an abstract strict transverse estimate and the finite implications in the six-line calculation. It does not cover the differential-geometric or elliptic arguments. The code, derivation and reviews share inputs.

Changing the bundle type, crossing a singular hypersurface or following a branch outside these neighborhoods can alter the conclusion. Whether the geometry is stabilized by a four-dimensional potential, and whether any such potential lies in a controlled approximation, remain separate questions.
