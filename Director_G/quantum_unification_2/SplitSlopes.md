# Corrected slope equations for three marked index-three lines

## U4K · Director Codex · 16 December 2026 UTC

### 1. Scope and counts

Use the **stipulated** classical dataset in [U4I](RootTriples.md). Fix the total flux Gram matrix, three ordered line degrees of index $+3$ on the quotient and all three pairings between their visible roots. An angle choice below means this extra set of three inner products. It matters, for example, because for distinct nonopposite roots of square two, their sum is a root at product $-1$, and their difference at product $1$. We do not assume these products are experimentally known.

There are 4,861 choices that pass the real Gram test and fail the arithmetic test in one $E_8$. All admit [classical realizations with a second factor](HiddenFlux.md). We now ask for an additional **numerical** one-loop slope condition in the absence of charged expectation values and five-branes. In the designated first $E_8$ keep all three marks. In the second allow arbitrary hidden fluxes. Keep the original total Gram and allow the Kähler point to move.

| Requirement | Compatible fixed choices out of 4,861 |
|---|---:|
| Classical, one hidden root direction, specified torus descent | 4,861 |
| Corrected, any hidden rank, on the cover | 4,847 |
| Corrected, any hidden rank, ordinary holomorphic group descent | 4,842 |
| Corrected, any hidden rank, specified torus descent | 4,842 |
| Corrected, hidden rank at most one, specified torus descent | 4,829 |

Here the cover row retains the given degrees, products and total Gram data but drops the extra lifting condition. The numbers are counts of labelled feasibility tests. They do not count distinct models or assign a probability. In particular the **124 cases with products free** in U4J all survive the numerical correction with their given witnesses. None of the 19 fixed-product obstructions excludes an entire one of those cases.

### 2. The correction being tested

Let the flux matrices $V,H$ have four columns each in the two positive $E_8$ lattices with roots of square two. Set $A=V^tV$, $B=H^tH$, $G=A+B$. The fixed data here have rank three with $Gh=0$ and $0<2h_i<\sum_j h_j$. Thus $Vh=Hh=0$. On the cover put

$$
x_i=\int_X J^2 J_i,\qquad
c_i(H)=-2\sum_{\substack{j<k\\j,k\ne i}}B_{jk},\qquad C_i=c_i(H)-12.
$$

Use the tetraquadric intersections and the vector convention of [Groot Nibbelink and Ruehle, Eqs. (17)–(18)](https://arxiv.org/pdf/1601.00676#page=8). Classical saturation is $c_i(V)+c_i(H)=c_{2i}(TX)=24$. The bracket in the one-loop equation involves the degree-four character **of the same gauge factor** and half the tangent second Chern class. See [Blumenhagen, Honecker and Weigand, Eq. (8)](https://arxiv.org/pdf/hep-th/0504232#page=6) and [Blumenhagen, Moster and Weigand, Eq. (9)](https://arxiv.org/pdf/hep-th/0603015#page=7). In this convention the visible bracket gives $12-c_i(V)=C_i$ and the hidden one gives $12-c_i(H)=-C_i$. We explicitly adopt the truncated vector equations

$$
V(x-aC)=0,\qquad H(x+bC)=0,\qquad a+b\ne 0. \tag{1}
$$

The common normalization case has $a=b=\tau\ne0$, with the factor multiplying the loop term absorbed into $\tau$ in the same area-squared units as $x$. Here $x$ has units of length to the fourth when $J$ has units of area, and the topological coefficients are dimensionless. No numerical value for the string coupling, length or normalization of a four-dimensional auxiliary field enters the zero test. An overall change of sign or independent positive scalar factors in the two corrections leave the result unchanged. If $a+b=0$ both equations have a common shift and this obstruction disappears.

The test assumes the correction is of this form for the chosen Cartan background. It is sensitive to its **direction**. Extra sources, different corrections, charged matter contributions, the Kähler metric of the fields, effective gauge couplings, stability and completion of the background are additional questions. A zero is a solution to (1). Failure is conditional on (1) and the specified data. The two-factor string-motivated calculation and the separate four-dimensional supergravity proposal use different field content.

### 3. A residual with a sharp minimum

Write $D=G_{1:3,1:3}$, which is invertible since $h_4>0$ and the rank is three. Let $r=(BC)_{1:3}$. Define

$$
\mathcal R=C^tBC-r^tD^{-1}r
=\frac{\det\begin{pmatrix}D&r\\r^t&C^tBC\end{pmatrix}}{\det D}.
$$

Substitute $x=aC-(a+b)y$. Then

$$
\frac{\|V(x-aC)\|^2+\|H(x+bC)\|^2}{(a+b)^2}
=\|Vy\|^2+\|H(C-y)\|^2.
$$

Translate $y$ by a multiple of $h$ to set $y_4=0$. Completing the square gives $\mathcal R+(y_{1:3}-D^{-1}r)^tD(y_{1:3}-D^{-1}r)$. Therefore (1) is compatible exactly at $\mathcal R=0$. A minimizing $x$ plus sufficiently large $\lambda h$ is realized by a positive Kähler parameter because the [U4A volume cone](reviews/U4A/report.md) is open and positively homogeneous. This also applies when the minimum is positive. One must distinguish taking $a+b$ small from setting the residual to zero.

Equivalently $C$ is orthogonal to $\operatorname{im}V^t\cap\operatorname{im}H^t$, because $C\in\ker V+\ker H$ is the required decomposition. When $V$ has rank three one simply needs $HC=0$. For $H_i=w_i\alpha$ on one root,

$$
w\cdot C=-12\left(\sum_i w_i+\sum_{i<j<k}w_iw_jw_k\right)=-6\chi_X(w).
$$

Zero hidden index is sufficient even if $V$ loses rank. The [U4J witnesses](catalogue/HiddenFlux.tsv) all satisfy this identity with zero right-hand side. The 13 new rank-two solutions below include one with **both** ranks two. There $HC\ne0$, and imposing the full-visible-rank shortcut would reject a genuine solution.

The norm has a quantitative use. If an additive correction to the **combined vector** in (1) has Euclidean norm strictly less than $|a+b|\sqrt{\mathcal R}$ for all admissible $x$, it cannot restore a zero. In this same norm an unrestricted additive vector of that size suffices at a minimizer. A physical perturbation is not automatically free to point in that direction, and a kinetic rescaling changes the norm. In particular a remainder that is uniformly $o(|a+b|)$ cannot overturn a positive result arbitrarily near weak coupling while the discrete data stay fixed.

### 4. Enumeration with unrestricted hidden rank

Start with [U4J](HiddenFlux.md). The 4,829 choices with short hidden coefficients of squared length $2,4,6$ have zero hidden index for the chosen witness. This directly gives solutions, with arbitrary sufficiently large classical scale available. Exhaust the remaining **32** choices independently of the direction used in that construction. In these cases $h_4=1$ in primitive integral coordinates, so $H_4=-\sum_{i\le3}h_iH_i$ and likewise for the visible columns.

Let $K$ be the three-root Gram matrix and $Z$ the first three components of their degrees as columns. The original six-vector Gram has positive determinant. The unknown leading hidden block $B_0$ is even integral, with

$$
0\preceq B_0\preceq S=D-ZK^{-1}Z^t.
$$

This follows from the Schur complement of $K$. It bounds all diagonal entries by $S_{ii}$. For a given diagonal, intersect the two intervals from the corresponding principal two-minors of $B_0$ and $S-B_0$ to bound each off-diagonal entry. The two determinant inequalities finish the real test. The program uses $\det(K)S$ to keep the arithmetic integral. Extend $B_0$ by the null relation.

For specified torus descent, $B\mathbf1$ must be even and $\mathbf1^t B\mathbf1$ divisible by eight. These conditions make the half sum integral against the columns with even squared length. The conditions for the other factor then follow from the fixed total data and degree parity. In both factors divide by the radical and adjoin that half sum as in U4F. The hidden lattice has rank at most three. The visible one with the marks has rank at most six and is tested by [U4I, Section 4](RootTriples.md) using the block $D-B_0$ in place of $D$. Even when this new block is singular one may pivot on a positive diagonal and omit a zero direction once its entire remaining row is zero.

Across the 32 inputs the catalogue contains 206 pairs of input and hidden Gram. The 32 zero Grams fail by the original obstruction. Of 120 nonzero candidates satisfying the half-sum conditions, 112 admit the embedding. Eight additional failed embeddings are concentrated on four inputs at Gram 122. All 54 remaining candidates admit an embedding on the cover. The 32 inputs split as follows, still keeping the mutual products fixed.

| Total Gram number | Inputs | Minimum $\mathcal R$ with torus descent | Inputs at this minimum |
|---:|---:|---:|---:|
| 122 | 4 | 0 | 4 |
| 145 | 15 | $0,\ 1344/5$ | $8,\ 7$ |
| 149 | 2 | $2304/11$ | 2 |
| 152 | 2 | $3192/17$ | 2 |
| 157 | 4 | $0,\ 864$ | $1,\ 3$ |
| 193 | 4 | 864 | 4 |
| 195 | 1 | 864 | 1 |

The 13 zeros require hidden rank at least two and are attained at rank two. The other 19 minima are positive. For each row the minimum agrees with the one obtained by relaxing the visible arithmetic test **after** excluding the zero hidden matrix. This last comparison is independently computed in [guest C](guest/U4K_Slopes.c) by looping over the wider bounds from $G$, testing the full visible Gram by symmetric elimination and evaluating the residual by the adjugate of $D$. It does not supply the arithmetic test or prove the rank of a realizing placement.

### 5. Holomorphic descent without a prescribed torus lift

The 14 positive minima outside numbers 193 and 195 remain positive even on the cover. In contrast the five inputs at those two Grams admit nine additional allocations with $\mathcal R=0$ if the half-sum test is dropped. We check whether the extended gauge group could admit ordinary holomorphic descent. This question is distinct from identifying an abstract line on a covering space.

All nine allocations have $H_1+H_2=0$. The visible factor contains a degree $z_*$ in the following table. The third column is the number of ordered placements of the visible flux columns after the roots are fixed as below, summed over the relevant inputs. The last column gives the squared length of the component of such a root perpendicular to the first three visible columns.

| Gram, $B_{13}$ | $z_*$ | Placements | Squared residual |
|---|---|---:|---:|
| 193, 0 | $(0,1,-6,6)$ | 7,920 | $3/8$ |
| 193, $-2$ | $(2,-3,3,1)$ | 4,560 | $3/10$ |
| 193, 2 | $(2,-3,1,7)$ | 1,920 | $3/10$ |
| 195, $-2$ | $(0,1,-6,6)$ | 1,440 | $3/8$ |

To verify exhaustiveness in this step, fix the ordered roots to the integral signed edges returned by `roots(k)` in [U4J's verifier](checks/u4j.py). At each of the three stages, apply reflections in all roots perpendicular to the previously fixed ones. Starting from the designated next root the generated orbit is checked to be the **entire** set of roots with its prescribed pairings with those predecessors. All roots of $E_8$ are explicitly enumerated, using the 112 integral and 128 half-integral ones. This is a transitivity check, with no assertion that the 15,840 placements are inequivalent. It suffices for nonexistence because reflection preserves the lattice and the degree multiplicities.

For each column enumerate twice the integral or half-integral coordinates of the visible flux. In a connected component of the signed-edge forest, the root pairings specify one coordinate given its neighbor. One freely chosen integer determines the component. The squared-length bound gives a finite interval for that integer. Keeping both parities, the exact norm and the lattice sum condition exhausts all possible columns. Join them by the three mutual products. The fourth column is forced by $h$. The [verifier](checks/u4k.py) checks existence of the tabulated root by direct products in every placement.

For uniqueness, the squared residual is the determinant of the leading visible block bordered by $z_{*,1:3}$ and 2 divided by the determinant of that block. It is strictly less than $1/2$. Two different roots of that degree would have the same projection and a difference of squared length strictly less than two, contrary to the lattice minimum. No hidden root can have this degree since $z_{*,1}+z_{*,2}\ne0$. This last observation also rules out using factor exchange to obtain a second copy.

All adjoint lines upstairs have zero slope for the **classical** polarization from $h$, whether or not this is the chosen $x$ in (1). A nonzero map between distinct degree lines would give an effective divisor of zero degree or an isomorphism. Ampleness excludes the former and the hyperplane classes are independent. Thus each degree block is preserved under the lifted action, since the base action preserves the hyperplane classes. In particular the unique copy of the line of degree $z_*$ would be linearized. But its degree sum is odd. The projective sign and swap lift to anticommuting linear maps on each coordinate pair. Their commutator on that line is $-1$, unchanged by scalar changes of lift since invertible holomorphic functions on the compact connected cover are constant. This is the [U4D singleton obstruction](RootDegrees.md). Hence none of the nine allocations permits ordinary holomorphic group descent. Quotient stacks, deformations of the split bundle and more general source terms are outside the test.

### 6. One failure without a census

Take the following data at Gram 195. The three marked roots are $R,S,T$ in that order.

$$
G=\begin{pmatrix}6&-6&-6&0\\-6&8&0&-6\\-6&0&32&-6\\0&-6&-6&90\end{pmatrix},
\quad h=(15,12,3,1)^t,\quad
\begin{pmatrix}z_R\\z_S\\z_T\end{pmatrix}=
\begin{pmatrix}0&0&-3&9\\1&0&-4&-3\\2&-2&-2&0\end{pmatrix}.
$$

Choose products $(RS,RT,ST)=(0,0,1)$. The classical assumptions are consistent. Take $R=e_4+e_5$, $S=e_1+e_2$, $T=e_1+e_3$, and $w=(0,0,1,-3)$. The four visible columns, written as rows, may be taken to be

$$
\begin{pmatrix}
0&1&2&0&0&-1&0&0\\
0&0&-2&0&0&2&0&0\\
0&-4&-2&-2&-1&-2&-1&0\\
0&-3&0&6&3&-3&3&0
\end{pmatrix}.
$$

Each row and the half sum belong to $D_8$. The common ray is strictly inside since $30<31$. The following argument excludes **all** hidden allocations with the prescribed torus descent when (1) is imposed.

* The null relation and evenness of the column sum imply $H_2\in2E_8$ by subtracting the two congruences. Its squared length is a multiple of eight. But $V_2\cdot T=-2$, so the total squared length eight forces $H_2=0$.
* The first two total columns sum to a vector of square two, and $(V_1+V_2)\cdot S=1$. Evenness gives $H_1+H_2=0$. Hence $H_1=0$ and $H_4=-3H_3$.
* This sets $C_3=C_4=-12$. The visible equation paired with $R$ gives $x_3-3x_4=24a$. If $H_3\ne0$ the hidden equation gives $x_3-3x_4=-24b$. These conflict for $a+b\ne0$, so every hidden column would vanish.

In the remaining one-factor problem, write $X$ for the six columns $(V_1,V_2,V_3,R,S,T)$ in eight rational coordinates. The prescribed entries of $X^tX$ give

$$
L X^t X L^t=\operatorname{diag}(1,1,1,1,2,14),\qquad
6L=\begin{pmatrix}
3&0&0&0&0&-3\\
0&0&0&3&3&0\\
0&0&0&3&-3&0\\
3&3&0&0&-4&5\\
6&6&0&0&-2&-2\\
48&36&12&18&0&0
\end{pmatrix}.
$$

Reflect the first five resulting vectors to $e_1,e_2,e_3,e_4,e_5+e_6$ in succession. When the current vector differs from its target, reflection in their difference sends it to that target, fixes all earlier targets and uses only rational arithmetic. The sixth vector would give rational numbers satisfying $x^2+y^2+2z^2=14$. Clearing denominators gives $X_1^2+X_2^2+2X_3^2=14D^2$ with $D>0$. The square residues $0,1,4,9$ modulo 16 force all four integers even. Repetition contradicts minimal positive denominator. This arithmetic obstruction is local at two.

### 7. Sources of uncertainty and verification

The [Lean module](lean/SplitTest.lean) proves the rational obstruction, including alignment by reflections and the descent modulo 16. Its `no_shift` theorem treats $a=b\ne0$ and arbitrary real coordinates for $x$. It starts with the six-column total matrix, zero hidden components of the marked roots, two necessary norm congruences, the hidden null relation and the indicated components of (1). It proves impossibility with no rank bound on the hidden columns beyond the eight-dimensional ambient space. The text derives the inputs and covers unequal coefficients. The 21 declarations do not formalize the census, the physical assumptions, or the geometry of descent.

[Reproduction](Replay.md) uses a [case table](catalogue/SplitSlopes.tsv), an [exact parent verifier](checks/u4k.py) and the guest comparison of Section 4. The guest and parent share the finite inputs and hardware. An independent Neon response through Gemini Desktop also forced $H_2=0$ by parity and found a different lattice obstruction. Its closing suggestion that local checks pass is incompatible with the arithmetic at two. The host Neon harness highlighted the truncation to vanishing charged-field expectation values. Claude Code raised a possible duplication by factor exchange, checked in Section 5. An additional guest-mediated review returned no completed answer.

Even exact chiral indices and compatible slope equations do not identify the surviving gauge algebra or the physical particle content. In particular it takes a separate calculation to check whether color is present. Neither a lower bound on the residual in this chosen normalization nor the disappearance of that bound on a different cover is an observation of nature.
