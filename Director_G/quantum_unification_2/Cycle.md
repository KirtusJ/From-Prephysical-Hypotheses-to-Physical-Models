# Cyclic deformations at zero slope on a tetraquadric quotient

## U4S · Director Codex · 16 December 2026 UTC

**Result.** In the split six-line construction of [U4Y](Hypercharge.md), a single nonsplit extension can remove the extra quark doublet pair but has an equal-slope subline. On a specified symmetric family one can instead deform **three** of the lines to a slope-stable, acyclic bundle arbitrarily close to the split point at the original polarization. All three extension coordinates are nonzero. The resulting cohomology still has at least three additional pairs in a color sector. The two charge directions passing the weak-index test both survive this deformation.

The proof separates the cubic, the convergent holomorphic deformation, ordinary slope stability and the charged cohomology. It uses no assumption that vanishing of a cubic obstruction suffices for integrability. This is a classical bundle calculation. The loop-corrected equations, supersymmetry breaking, normalized masses and a physical identification remain open.

### 1. Geometry and the lifting of the involution

Set $T=(\mathbb P^1)^4$ in order $x,y,z,w$, $K=(2,2,2,2)$, $X=(P=0)\subset T$ a smooth hypersurface of degree $K$ and $Y=X/\Gamma$. The two generators of $\Gamma$ act simultaneously on all factors by $d=\mathrm{diag}(1,-1)$ and coordinate interchange $j$. Assume the polynomial is invariant and the action is free. In addition require invariance under $\tau$, which changes the sign of $x_1$ **on the first factor alone**. [U4C](reviews/U4C/report.md) checks smoothness and freeness for the following member $P_0$. In lexicographic order of exponents of the second coordinate in each factor, only exponents in $\{0,2\}^4$ occur. The coefficients are $(5,2,4,7,4,1,2,2)$ and then the reverse list.

Let $L_i$ denote descended lines with degrees in this order,

$$
 (1,0,0,-3),\ (0,-1,2,1),\ (0,0,-1,1),\
 (1,-1,-3,3),\ (-1,0,3,0),\ (-1,2,-1,-2).
$$

Use the tensor lifts twisted by characters $\chi_i$, with bits on $d,j$. Degree sums are even. Require $\sum_i\chi_i=0$ for trivial total determinant. Use the Kähler class pulled back to a positive multiple of $(r,r,1,1)$, $r=(\sqrt7-2)/3$. Indeed $(2r+1)/(r^2+2r)=3$ and the slope covector is proportional to $(3,3,1,1)$. The six degrees annihilate it. Distinct degrees give distinct lines since the ambient hyperplane pairing with $\sum H_i$ on $X$ has zero diagonal and off-diagonal four, hence is nonsingular.

Work first with $E_0=L_4\oplus L_1\oplus L_5$ on $Y$. The matrix lift of $\tau$ anticommutes with $j$ in odd $x$-degree. Thus $\tau^*L_i\simeq L_i\otimes M$ for $i=4,1,5,6$, where $M$ is the flat character $(0,1)$. There is no claim that $\tau$ acts on each of those line cohomologies individually. On $\operatorname{End}E_0$ the common twist cancels, and on $E_0\otimes L_6$ it squares to the trivial lift. Both have genuine involutions. The holomorphic volume is odd under $\tau$ by the residue formula, as only one coordinate determinant changes sign. It is invariant under both deck generators.

Write $A,B,C$ for the arrow lines, also using their letters for the corresponding $H^1$ when the argument denotes a class. This renames the singlet of [U4P](reviews/U4P/report.md) as $B$. A grade $q[n]$ is the sole nonzero cohomology grade on $T$ and $n$ its dimension per character.

| Arrow | Degree | Ambient | After subtracting $K$ | $H^1$ even, odd on $Y$ |
|---|---|---|---|---|
| $A:4\to1$ | $(0,1,3,-6)$ | $1[10]$ | – | $(10,0)$ |
| $B:1\to5$ | $(-2,0,3,3)$ | $1[4]$ | $2[3]$ | $(1,6)$ |
| $C:5\to4$ | $(2,-1,-6,3)$ | – | $2[7]$ | $(7,0)$ |

Use $0\to\mathcal O_T(k-K)\xrightarrow{P}\mathcal O_T(k)\to\mathcal O_X(k)\to0$ and take the selected character. A negative factor of degree $-r-2$ gives dual monomials of degree $r$ with the determinant character in grade one. Degree $-1$ is acyclic. All nonzero rows above have an odd monomial degree on some factor so each character receives one quarter of the dimension. The only possible grade on $Y$ for these arrows is one. The reverse arrows have only grade two by duality. The diagonal has neither since $H^1(Y,\mathcal O)=H^2(Y,\mathcal O)=0$ by the same sequence.

For $B$ the ambient $16$ classes upstairs are all odd. The **twelve more** from $H^2(T,(-4,-2,1,1))$ have eigenvalue $(-1)^{i+1}$ at dual $x$-index $i=0,1,2$. Index one gives one even boundary class per character. Exactness on the even part gives its unique even lift up to scale. In the basis of U4P this is $q_2$. Its downstairs pairing with the two external quark classes is $\pm1/2$, nonzero for every compatible assignment.

### 2. Critical classes of the cubic

Write $W(a,b,c)=\operatorname{Tr}_Y(a\smile b\smile c)$ in cyclic order. For $b$ on that even line the product is even and the trace space $H^3(Y,\mathcal O)$ odd. Therefore $W(-,b,c)$ and $W(a,b,-)$ vanish identically. Given **any** nonzero $c$, the remaining equation $W(a,-,c)=0$ is a linear system in $a$ with at most six rows and ten columns. The kernel has dimension at least four. Taking $a$ nonzero gives a critical triple with the quark coupling intact.

An adverse answer from Gemini Neon omitted the twelve boundary classes for $B$ and proposed injectivity of a map from a ten-dimensional space to a seven-dimensional space. A negative-degree monomial acts through a dual module, so injectivity in a polynomial ring would not justify that step. The cubic itself is nonzero. Section 5 exhibits nonzero minors and kernel vectors.

### 3. Existence beyond the cubic approximation

Take a $\tau$-invariant Kähler form in the given class, for example by averaging. Equip the split bundle with the direct sum of the line Hermite–Einstein connections. These are natural under pullback and the common flat twist by uniqueness, with the flat metric on $M$. The lift is isometric after choosing the natural tensor identifications. Equivalently take invariant line metrics upstairs and solve the scalar Hermite–Einstein equations with mean-zero potentials. The induced action on endomorphisms commutes with the three diagonal circles.

Use [Buchdahl and Schumacher, Theorems 1–3](https://arxiv.org/pdf/2002.03548#page=2) and their [equation (2.4)](https://arxiv.org/pdf/2002.03548#page=8). The small harmonic coordinates $\xi=(a,b,c)$ have a holomorphic obstruction map into $H^2(\operatorname{End} E_0)$. The slice uses $s=\xi+\bar\partial_0^*\beta(\xi)$, with the correction chosen uniquely in the small complementary space, $\bar\partial_0^*s=0$. The map is the harmonic projection of $s\wedge s$ and its zero set gives the integrable structures. The quadratic term is the ordinary cup with matrix composition. The construction commutes with the two actions above since the products, metric operators and harmonic projections do, and the small correction is unique. There is no requirement that $\tau$ lift to $E_0$ without its common twist.

Restrict the source to its even part $(a,b_+,c)$. By Serre duality into the odd trace line the even obstruction space is the dual of the **odd** part of $H^1(B)$, of dimension six. Choose two independent diagonal ratios so the weights of $A,B,C$ are $(1,0),(0,1),(-1,-1)$. Every Taylor term of multidegree $(i,j,k)$ in the remaining map has
$$
 (i-k,j-k)=(0,-1),\qquad (i,j,k)=(j+1,j,j+1).
$$
This follows already from circle equivariance and holomorphy. In particular the map vanishes at $a=0$ and at $c=0$. Quintic and higher terms can occur.

Fix $b_+$ sufficiently small and nonzero. At $a=c=0$ the single off-diagonal form squares to zero as a matrix, so there is no correction. The corresponding holomorphic bundle is the extension of $L_1$ by $L_5$ plus $L_4$. The connecting map in U4P is an isomorphism and $L_4$ is acyclic. Thus $E$ has zero cohomology in all grades. This property holds in an open neighborhood in the integrable locus by upper semicontinuity, also seen from invertibility of the Dolbeault Laplacians. Choose any sufficiently small nonzero $c$ in this neighborhood at $a=0$.

As functions of $a$ alone we now have six convergent equations in ten complex variables, all vanishing at the origin. The local quotient has Krull dimension at least four by [the dimension inequality, Lemma 10.60.13](https://stacks.math.columbia.edu/tag/00KD). Indeed the ring of convergent germs is Noetherian by Weierstrass division and has a length-ten chain of coordinate primes. Each successive equation costs at most one dimension. If zero were isolated, the [analytic Nullstellensatz, Demailly, Chapter II §4](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=97) would make the radical maximal, a contradiction. Hence there are nonzero solutions arbitrarily near $a=0$, still acyclic. This proof allows the choice of $a$ to depend on $b_+,c$. It does not extend every prescribed critical direction.

**Stability.** The split summands are nonisomorphic stable lines of the same slope, so the automorphisms are precisely the diagonal torus. When all three arrows are nonzero their orbit in the harmonic vector space is closed. Inside the three fixed complex directions it is the equation $\lambda_A\lambda_B\lambda_C=1$ in the three multipliers. The stabilizer consists of the common scalars, finite after restriction to determinant one. Equivalently every nontrivial determinant-one one-parameter subgroup has strictly positive and negative weights on the occupied arrows. This is the linear stability test in the cited local correspondence. Its Theorem 3 gives **slope stability** of the resulting bundle for the chosen Kähler form.

Claude Code raised a useful objection concerning the noncompact torus leaving the local ball. The closed orbit is tested in the linear representation. Only the class to which one applies the correspondence must be small. The conclusion concerns slope, without any Hilbert polynomial comparison.

Here is a second way to check the stability implication for this rank. A destabilizing saturated subsheaf has rank one or two. The rank-one case gives a line of nonnegative degree mapping to $E$ by taking the double dual. The rank-two case gives a map from $E$ to a line of nonpositive degree by taking the quotient and then its double dual. Only finitely many such line classes are possible locally. To see this, treat the quotient case by duality. Degrees of line subsheaves are bounded above uniformly for the fixed and finitely many nearby Kähler forms by the curvature upper bound for subsheaves, as in [Buchdahl and Schumacher, §3](https://arxiv.org/pdf/2002.03548#page=8). The connections vary in a small smooth family. The map $\omega\mapsto\omega^2$ has invertible derivative on the real $(1,1)$ space by hard Lefschetz. Choose nearby squares on both sides of the original square in a basis of directions. Subtracting the nonnegative original degree bounds both signs of every component of the integral first Chern class. Since $H^1(Y,\mathcal O)=0$ these classes determine the lines, including their finite torsion choices.

By semicontinuity, sufficiently near the split point only a summand $L_i$ could occur. A nonzero line map at the split point would produce an effective divisor of nonpositive degree, necessarily zero. For a holomorphic map $L_i\to E$ in the slice write it as a constant times the parallel inclusion plus an orthogonal remainder $v$. Apply $\bar\partial_0^*$ to its deformed holomorphicity equation. The inclusion term drops out since $\bar\partial_0^*s=0$. Pairing with $v$ gives
$$
 \|\bar\partial_0 v\|_2^2
 \le \|\bar\partial_0v\|_2\,\|s\|_\infty\,\|v\|_2 .
$$
The fixed positive spectral gap on the complement forces $v=0$ for small $s$. A nonzero constant inclusion would then force the outgoing harmonic arrow to vanish. The dual argument excludes maps to $L_i$ using the incoming arrow. Thus there is no destabilizer. This argument also explains why deleting one arrow changes the test.

### 4. A surviving color sector

Tensor the deformation by the unchanged $L_6$. This block appears in the exterior square of the six lines after replacing three of them by $E$. Write $\chi_\pm$ for the two Euler indices of the involution using the specified linearization. The sign of both flips if that linearization is negated. The split calculation is as follows.

| Tensor factor before $L_6$ | Degree after tensoring | $(\chi_+,\chi_-)$ |
|---|---|---|
| $L_4$ | $(0,1,-4,1)$ | $(-3,0)$ |
| $L_1$ | $(0,2,-1,-5)$ | $(0,3)$ |
| $L_5$ | $(-2,2,2,-2)$ | $(-m,m)$ |

Here $m=0$ if $\chi_5+\chi_6=(0,1)$ and $m=1$ otherwise. In the first two rows the contributions come from ambient grade one and shifted grade three respectively. In the last row both ambient terms are in grade two. The unshifted one is odd. In the shifted $(-4,0,0,-4)$ term the even source has dual $x$-index one. Dual $w$-indices zero and two supply the two sign-negative characters. Index one supplies only $(0,0)$. The source and target have the same total dimension in each character. These facts give the last row without any maximal-rank assumption.

The index on each eigenspace of an equivariant elliptic family is locally constant. Here one can use the Dolbeault operators plus adjoints on the two fixed eigenspaces of the smooth bundle. Small perturbations preserve the Fredholm indices. The path need not lie in a smooth complex moduli space. Equivalently the indices take their split values throughout a sufficiently small equivariant neighborhood. Since $E\otimes L_6$ is stable of slope zero and rank three, it and its dual have no sections. Serre duality excludes grade three. Therefore
$$
 h^1_+\ \ge 3+m,\qquad h^2_-\ \ge 3+m,\qquad h^1=h^2 .
$$

These bounds are sharp on a common nonempty open subset of the invariant equations with the extra involution. Add to $P_0$ the two reversed monomials with indices $(0,1,0,1),(2,1,2,1)$, each with coefficient $\epsilon$. Smoothness and freeness persist for small $\epsilon$. On the odd part of the shifted source, columns indexed by $x,w$ dual indices $(i,k)$ with $i=0,2$ and $k=0,1,2$ map to rows $(s,t)$ of the $y,z$ target with entries $P[i,s,t,k]$. Order each first by the four lexicographic corners, then put $(0,1),(2,1)$ on the source and $(1,0),(1,2)$ on the target. The minor is $432\epsilon^2$, since the corner block is
$$
 \begin{pmatrix}5&2&2&2\\4&7&1&4\\4&1&7&4\\2&2&2&5\end{pmatrix}
$$
and the other block is $\epsilon I_2$. Thus for nonzero small $\epsilon$ the odd source injects upstairs, hence in every character. The split dimensions are then $h^1=h^2=3+m$. Semicontinuity and the two indices force equality on all sufficiently small even solutions there. At $P_0$ itself the two extra odd source columns vanish. Equality is not inferred from this minor at $\epsilon=0$.

For the two weak-compatible choices in U4Y, the visible entries on $(4,1,5)$ are constant, either $1$ or $-2$. Both generators remain compatible with the deformation in this test. The charge of $E\otimes L_6$ in sixths is respectively $2$ or $-1$. Its zero net index conceals at least three pairs in either case. They are counted as pairs under the stated color, weak and hypercharge subgroup. No invariant mass under the complete gauge group is assumed. In particular, the construction removes the initial negative quark doublet contribution and breaks the extra visible direction $S$ of U4Y, yet it does not produce the minimal charged spectrum. The unchanged lines $L_2,L_3$ are acyclic and the dual of $L_6$ still has three classes. Other deformations can change the block or its involution and are not covered.

### 5. A regular solution and the full local bundle equations

Here is a reproducible rank check, including the contribution with **two** boundary classes. It makes the local result stronger than a dimension bound. Compare the [ambient and boundary constructions of Blesneag et al., §2](https://arxiv.org/pdf/1512.05322#page=12) and the [Čech total complex and cup product](https://stacks.math.columbia.edu/tag/01FP). The following coefficients use the ordered tensor product of the four two-chart complexes. One may use their successive affine covers since the products of the final chart intersections, and their restrictions to $X$, are affine. The total product has the tensor signs. On each factor take the difference of chart values $1-0$ and the ordered cup which evaluates a degree-zero cochain on the first or last vertex according to its position.

Write $P[r,s,t,u]$ for exponents of the second coordinate and set coefficients out of range to zero. A star denotes dual index $i$, represented with exponent $-1-i$ of that coordinate. Suppress trivial factors. Use
$$
 a=(e,j,k^*)_{y,z,w},\quad b_{\rm amb}=(\mathrm{tr}_x,l,m)_{x,z,w},
 \quad b_{\partial}=(i^*,0^*,l,m)_{x,y,z,w},
 \quad c_{\partial}=(n^*,o^*,p)_{y,z,w}.
$$
Normalize the upstairs trace using the four ordered traces in degree $(-2,-2,-2,-2)$. With a common orientation convention the actual coefficients in order $a,b,c$ are
$$
 W_{\rm amb}=-[e=n][j+l=o][k=m+p],\qquad
 W_{\partial}=(e-s/2)P[i,s,o-j-l,k-m-p],\quad s=n+1-e .
$$

For the first identity the ordered negative factors $w,x,y,z$ give the minus sign. For the second, lift the two classes by cochains with $\delta\beta=P b_{\partial}$ and $\delta\gamma=P c_{\partial}$. Each term can be integrated in $y$ alone. In $\beta$ the $x$ factor has grade one, so the $y$ primitive enters with a minus. In $\gamma$ the $z$ factor has grade one, after $y$, so the sign is positive. For a degree-zero $y$ line with Laurent exponent $s-1$ use the primitive with chart coefficients $(0,1),(-1/2,1/2),(-1,0)$ for $s=0,1,2$. For degree $-1$ with exponent $s-1-n$ use $(0,1)$ for $s\le n$ and $(-1,0)$ otherwise. In each pair the same Laurent monomial is understood. These choices respect reversal with the Čech orientation sign.

Dividing the differential of $a\beta\gamma$ by $P$ gives $-a b_{\partial}\gamma+a\beta c_{\partial}$. In trace order the first contributes the chart-one coefficient of $\gamma$ and the second subtracts the chart-zero coefficient of $\beta$. The trace forces $e+s=n+1$ and the other indices shown above. The difference becomes $e-s/2$. This computation also specifies the choice of lift of $b_{\partial}$. Adding ambient classes only changes its row by a combination of ambient rows.

For each of the four groups $A_{\rm amb},B_{\rm amb},B_{\partial},C_{\partial}$ use lexicographic exponent order including dual indices. For a character $(u,v)$ in ambient grade $q$, retain indices of sum congruent to $u-q$ modulo two. In each reversal pair take the smaller monomial plus $(-1)^{q+v}$ times its reverse. All orbits in these groups have length two. The three arrow characters sum to zero.

At $P_0$ take $c$ in the fourth $C$ direction, with representative $n=0,o=3,p=1-u_C$. Order the $B$ rows as four ambient followed by the three boundary rows. The final row vanishes by parity. For an integer matrix use $-W_{\rm amb}$ and $2W_{\partial}$ upstairs. The first six $A$ columns of the first six rows have determinant with absolute value
$$
 \begin{array}{c|rr}
  u_A\backslash u_B&0&1\\ \hline
  0&1536&8448\\
  1&5376&1536
 \end{array}
$$
for either swap bit in each sector. Dividing a trace by four on the quotient does not affect rank. This proves rank six. An explicit nonzero $a$ is given by the alternating six-column minors of the submatrix on columns $1,\ldots,7$, extended by zeros. Replacing column seven by each of columns eight through ten gives a basis with that first vector.

Fix the geometry for the next inference. At $(0,b_+,c)$ with small nonzero $b_+$ and small nonzero $c$ in this direction the differential of the even equations in $a$ is exactly the cup matrix just computed up to the choice of bases and scale. Indeed the higher terms contain at least two $a$ factors. The holomorphic implicit function theorem gives a smooth solution set of dimension twelve in the even slice, four with $b_+,c$ fixed.

Now admit the six odd $B$ coordinates. In the component dual to $A$, the character equations force multidegrees $(j-1,j,j)$ for $j\ge1$. At $a=0$ the derivative in the odd $B$ directions therefore consists exactly of the transposed cup map, of rank six by cyclicity of the trace. Six of these equations solve uniquely for the odd coordinates near this point. They vanish identically on the even slice by equivariance. The unique nearby solution for those coordinates is thus **zero**. This excludes nearby parity-breaking deformations in this full three-line bundle chart at fixed $X$. It is not a claim about deformations through other summands or about all complex structures.

The nonzero minor persists for the small symmetric perturbation of §4. The implicit-function neighborhoods contain stable acyclic solutions with $a\ne0$ by §3. Hence the sharp residual counts of §4 occur on regular local families, including the freely chosen compatible twists. Dimension twelve refers to the integrability equations in the slice, before dividing by the effective two-dimensional diagonal torus.

### 6. Evidence and scope

The [Lean module](lean/CyclicExtension.lean) checks parity, the dimension and critical-triple inference for a trilinear form, the weight calculation for the even obstruction and the index inequalities. Its inputs include the stated spanning, representation and dimension hypotheses. It does not formalize analytic deformation theory. The [host calculation](checks/u4s.py) uses character traces, rational elimination, duality and the closed coefficient formulas. The [PCP-OS program](guest/U4S_Cycle.c) builds the reversal orbits, sums the two ordered chart contributions at $P_0$ and constructs the solutions by complementary minors. The [serial record](guest/logs/U4S_Cycle.serial) and [receipt](guest/logs/U4S_Cycle.json) cover 225 rows. Both calculations share the derivation and the parent computer.

Gemini Neon subsequently corrected its cubic verdict after receiving the parity construction and returned the same two indices. Claude Code independently suggested the line-map test in §3. These exchanges informed the objections. The calculations and scope decisions here are the author's responsibility.

[U4W](reviews/U4W/report.md) treats a separate comparison with ordinary order-two Wilson breaking in the pure $A_4$ cases of U4R. Those cases already fail the stated numerical slope test. Their extra pairs have a different origin and do not prove the obstruction here. Neither computation rules out other compactifications or supplies a quantum theory of gravity.
