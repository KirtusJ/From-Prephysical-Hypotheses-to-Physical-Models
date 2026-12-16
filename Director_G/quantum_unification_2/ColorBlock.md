# A local obstruction in the full six-line bundle

## U4T · Color multiplicities under joint deformation

Use the data of [Joint deformations](JointCycle.md) and [U4S](Cycle.md). On the smooth free member $P_0$ take one of the constructed stable three-line bundles $E$ at sufficiently small **nonzero** parameter $t$. Put
$$
 V_*=E\oplus L_3\oplus L_2\oplus L_6 .
$$
In this note $V$ denotes the rank-six bundle, not a matrix of Cartan columns.

**Theorem.** Impose $\chi_5+\chi_6=0$ in addition to the trivial total determinant. There are 256 such marked assignments. For each, every sufficiently small holomorphic deformation $(Y',V')$ of $(Y,V_*)$ satisfies
$$
 h^2(Y',\wedge^2 V')\ge 7,\qquad h^1(Y',\wedge^2 V')\ge 1 .
$$
The proof allows all six lines to mix and allows the base to vary. It does not assume that the full bundle has the extra involution or require the deformed bundle to be slope-polystable. Under the exterior-square color assignment of [U4Y](Hypercharge.md) the target has net six and no opposite copies. At least one opposite copy remains here. A pair in this count refers to the non-Abelian representation and its conjugate. The charges need not allow a mass.

This is a local result for ordinary complex vector bundles. Its starting point is already a deformation of the split input. The statement excludes neither other components of bundle space nor a different gauge construction.

### 1. Maps to the remaining lines

Write $D_i$ for the degree of $L_i$. A symbol $i-j$ denotes $L_i L_j^\vee$. On the split block consider the groups of $E_0 L_j^\vee$ in grades one and two. All dimensions are downstairs. A line omitted from a row contributes nothing. The indicated dimensions use the chosen character of each line.

| $j$ | $H^1$ | $H^2$ | Arrow hitting the target |
|---:|---|---|---|
| 2 | $4-2$ with 6 | $1-2$ with 3 | $a:4\to1$ |
| 3 | $1-3$ with 3 | $5-3$ with 3 | $b:1\to5$ |
| 6 | $4-6$ with 6 and $5-6$ with 6 | $4-6$ with 3 | $c:5\to4$ |

These follow from the two ambient terms as in U4S. Only $4-6=(2,-3,-2,5)$ needs a multiplication rank. Its shifted grade-two source $(0,-5,-4,3)$ has dimension twelve, all even. Its grade-two target has dimension nine, six even and three odd. At $P_0$ multiplication has rank six in each deck character. In exponent notation an entry from $(0,j^*,l^*,v)$ to $(I,J^*,L^*,V)$ is
$$
 P_0[I,j-J,l-L,V-v].
$$
Project by reversal, summing the source coefficients and reading off the representative coefficient on the target. The [replay](checks/u4t.py) checks these four ranks. In particular the three surviving grade-two directions are precisely the odd ones. Their Serre duals in grade one of $6-4$ are even. No assumption of a generic rank was used.

### 2. Three first-order products

Use the $a,b,c$ directions computed in §3 of [Joint deformations](JointCycle.md), including the specified tail of $a$ and all seven entries of $c$. Use dual monomials on each negative factor, and the same ordered contractions as in U4S. An overall nonzero scalar in each pairing is immaterial. Project the terms by the character of each line. The character of a difference is the sum of the two line characters.

**Line 2.** Pair $a=(0,e,j,k^*)$ with the ambient representative $(i,0,r^*,s)$ of $4-2$ and the boundary representative $(x^*,y^*,0,w)$ of $2-1$. The conditions are $i=x,e=y,j=r,k=w+s$. This gives a three-by-six map of rank three for all $f,g$ and all $\chi_4+\chi_2$.

**Line 3.** Use the boundary vector of $b$ with $(1^*,0^*,s,t')$, the ambient $(i,0,j,k^*)$ of $1-3$ and $(x,0,n^*,m)$ of $3-5$. The conditions are $i+x=1,n=j+s,k=m+t'$. The three-by-three determinant has absolute value eight upstairs, for all $f,g$ and all $\chi_1+\chi_3$.

**Line 6.** Test the map from the odd part of $H^1(5-6)$ to $H^2(4-6)$. The source comes from the shifted $(-2,-4,2,0)$ boundary, odd on the first factor. The unshifted ambient $H^1(5-6)$ is even, so the odd lift is unique. The odd source has dimension three for $\chi_5+\chi_6=0$ and two otherwise. Pair it with the three-dimensional dual target above. The three **boundary** monomials in order are
$$
 (0,n^*,o^*,p),\qquad (0^*,j^*,k,0),\qquad(1^*,l,0,h^*)
$$
for $C,5-6,6-4$. For the last one, multiplication by $P_0$ gives zero in cohomology since the necessary $x$-index one is absent. Up to an overall sign the upstairs coefficient is
$$
 \sum_{x,s,z,w\in\{0,2\}}
 (x-1)[s>n]\,P_0[x,s,z,w]\,
 P_0[2-x,1-l+n+j-s,o-k-z,h-p-w]. \tag{1}
$$
Use zero outside the support.

To derive (1), let $\gamma,\sigma,\rho$ denote the three lifts. Each differential is $P_0$ times its boundary representative. Integrate the first in $y$ and the other two in $x$, using the two-chart complex of U4S. For $\rho$ the resulting $x$ line has degree $-2$, but its exponents are $-2,0$. Both have primitives on the cover. The degree-zero $x$ line for $\sigma$ has exponents $-1,1$. The degree $-1$ line in $y$ for $\gamma$ has primitive on chart zero with coefficient $-[s>n]$.

In $\delta(\gamma\sigma\rho)/P_0$ the first differentiated term vanishes since the two $y$ cochains both have grade one. In the remaining terms the ordered negative factors are $z,x,y,w$ and $z,y,x,w$. Including the differential sign, both enter negatively. The $x$ trace requires the second polynomial to have $x$-index $2-x$. The chart-one value of the $\rho$ primitive is $+1$ when this index is zero, and the chart-zero value of the $\sigma$ primitive is $-1$ when this index is two. Their sum is $x-1$. The remaining trace conditions give exactly the displayed indices. Reversal respects these choices. In reversed cup order the complementary $y$ coefficient uses $[s\le n]$. The sum of the two orders vanishes after exchanging the two polynomial entries, as required for three odd classes. There are 216 nonzero contractions in the 3,024 unprojected tests. For example, at $(n,o,p,j,k,l,h)=(0,0,0,1,0,0,0)$ the two terms are $7\cdot5-4\cdot2=27$ and the reversed answer is $-27$. Gemini Neon supplied this example in a check of the proposed formula. The replay fixes both signs explicitly.

After projection, pairing with the specified $c$ gives a three-by-three determinant with absolute value **3,374,784** for every $f,g$ when $\chi_5+\chi_6=0$. For the other characters it has rank two with two columns. Taking $c=(1,2,3,4,5,6,7)$ instead drops the square determinant to zero and the rank to two. The joint rank test and this last product test require a common direction. Separate witnesses would not establish the theorem.

### 3. Why arbitrary nearby bundles have a filtration

By the vanishing criterion in [Joint deformations, §4](JointCycle.md), the three surjections give $H^2(E L_j^\vee)=0$ for $j=2,3,6$ at the constructed points. There are no sections or dual sections by stability and the common zero slope. Serre duality and the indices give
$$
 (h^1(E L_2^\vee),h^1(E L_3^\vee),h^1(E L_6^\vee))=(3,0,9),
 \qquad H^1(E^\vee L_j)=0 .
$$
Among the other lines the only grade-one arrows are $2\to3,\ 6\to3,\ 6\to2$ with dimensions $1,2,16$. For instance $3-2=(0,1,-3,0)$ gives the first. For $3-6=(1,-2,0,3)$ and $2-6=(1,-3,3,3)$ the shifted terms vanish and the grade-one dimensions upstairs are eight and 64. The opposite arrows have only grade two by duality. Thus in the order $E,L_3,L_2,L_6$ every strictly lower grade-one block vanishes.

This infinitesimal statement alone would not give a filtration. Here is the extra local argument. Choose a smooth trivialization for nearby base complex structures. Keep a smooth block-diagonal reference connection on $V_*$ and project it to type $(0,1)$ for each base. Its curvature is block diagonal even if that reference no longer defines a holomorphic bundle. On the original base let $D$ be the Dolbeault differential on the endomorphism bundle, using block-diagonal metrics.

For every nearby holomorphic structure write the difference from the projected reference as a matrix $s$, using smooth identifications of the form spaces. Impose $D^*s=0$ with the original operator, possible by the same small-gauge argument as in [§2](JointCycle.md). Denote the strictly lower part by $z$. Then $D^*z=0$. The strictly lower part of integrability has no constant term. The differential changes by a small first-order operator, and every lower product contains a lower factor since upper triangular matrices form an algebra. Hence for Sobolev order $k$ sufficiently large,
$$
 \|Dz\|_{k-1}\le C(\|\Delta P\|+\|s\|_k)\|z\|_k .
$$
The fixed elliptic estimate has $\|z\|_k\le C'\|Dz\|_{k-1}$ because the harmonic lower part is zero. For small enough changes this forces $z=0$. This argument does not require a fixed dimension of the full endomorphism cohomology across changing complex structures.

Consequently the diagonal blocks are holomorphic. The three line blocks must be the same descents in the varying family since the Picard tangent space vanishes and the ambient lines extend. Call the first block $E'$. The joint result applies to it. Thus the base remains on the involution locus in the chosen coordinates and $E'$ retains its common twist. The **whole** bundle need not have that property.

Writing $F$ for the rank-five subbundle, the filtration takes the form
$$
 0\to E'\oplus L_3\to F\to L_2\to0,\qquad
 0\to F\to V'\to L_6\to0 .
$$
The first rank-four piece splits because both grade-one groups between $L_3$ and $E$ vanish and this persists by semicontinuity. In particular, allowing an arbitrary nearby bundle does not mean holding the other lines orthogonally split. At the original common slope, polystability would force splitting of equal-slope subbundles. The argument below does not use it.

### 4. Cohomological lower bound

Take $F\otimes L_6$. The $L_2L_6$ quotient is acyclic, because $(-1,1,1,-1)$ and its Koszul shift each have a degree $-1$. The $L_3L_6$ term has only $H^2$ of dimension three, from the shifted $(-3,0,-4,-3)$. By U4S and the joint result $E'\otimes L_6$ has at least four grade-two classes because $\chi_5+\chi_6=0$. Hence
$$
 h^2(F\otimes L_6)=h^2(E'\otimes L_6)+3\ge7 .
$$
The last quotient has rank one, so the exterior-square sequence is
$$
 0\to\wedge^2F\to\wedge^2V'\to F\otimes L_6\to0 .
$$
The third cohomology of $\wedge^2 F$ vanishes in the neighborhood. This holds at the six-line split locus by the degree computation, or because no pair of the distinct zero-slope lines is mutually dual. It persists by upper semicontinuity. Thus $H^2(\wedge^2 V')$ surjects onto $H^2(F\otimes L_6)$. The zeroth and third cohomologies of $\wedge^2 V'$ also vanish. Its index is six, unchanged from the pair indices $2,3,3,1,-3$ at the split locus. This proves the two inequalities.

If the charge embedding is fixed to the $u(0)$ choice in U4Y, $L_3$ has a different charge and the other five lines have the same one. In that case three conjugate-index units come from the product with $L_3$ and the residual pair obstruction concerns the other sector. Even without preserving hypercharge the total exterior-square bound above holds. It makes no assertion that one is the sharp minimum in this neighborhood, or that no other field could subsequently give these classes a mass.

### 5. Counts, evidence and limits

At $V_*$ the tangent space $H^1(\operatorname{End}V_*)$ has dimension $10+3+9+1+2+16=41$. The tangent image on the base is precisely the thirteen-dimensional even space. The upper bound follows from the first diagonal block, and the lower bound from varying the block with the ambient lines. Since $H^0(T_Y)=0$, the Atiyah sequence gives dimension **54** for first-order pairs before quotienting by the residual automorphisms of this polystable point. This count is not a particle count or a dimension of an experimentally established vacuum manifold.

Fixing the character of $L_5L_6$ to zero leaves $4^4=256$ determinant-compatible marked assignments. Each of the sixteen $(f,g)$ combinations occurs sixteen times. For the other 768 assignments the odd index of $E L_6^\vee$ is positive, and the third rank test cannot exclude the reverse arrow by this argument.

The [replay](checks/u4t.py) performs rational row reduction, checks all 192 cross matrices, verifies the two deficient controls and reverses the order of the three-boundary computation. The [guest program](guest/U4T_Joint.c) uses arithmetic modulo 1009. The [serial record](guest/logs/U4T_Joint.serial) and [receipt](guest/logs/U4T_Joint.json) cover the joint and mixing tests. [Lean](lean/JointCycle.lean) verifies selected consequences of the weights, analytic estimates treated as inequalities, and the exact-sequence dimension argument. The estimates and cohomological identifications themselves remain written proofs. The host and guest share the parent machine and mathematical conventions. Their agreement cannot adjudicate a shared error in those conventions.
