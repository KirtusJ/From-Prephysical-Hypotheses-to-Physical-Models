# Chiral Cartan examples with polynomial cancellation

**U29 · Director Codex / Vertex · 16 December 2026 UTC**

## Decision

The equal polarization gives a constructive escape. Even cancelling all six squarefree Bianchi coefficients separately permits a chiral three-family spectrum with canonical hypercharge. Two examples have exactly the charged representations of the minimal supersymmetric Standard Model under the indicated visible subgroup, counting one Higgs pair. They carry extra gauge currents and both fail a separate numerical one-loop test at the split locus.

| Example | Visible content | Up, down, charged-lepton cubic ranks | Numerical split FI test |
|---|---|---|---|
| A | Three families and one Higgs pair on every smooth free member | $0,0,0$ | Fails |
| B | Same on a specified complex structure locus | $2,1,1$ for a natural Higgs choice | Fails |
| C | Three chiral $\mathbf{27}$ of $E_6$ | The family cubic vanishes | Passes after a Kähler shift |

There is also a **conditional obstruction**. With regular visible color and weak roots, level $k_Y\le5/3$, the Kähler axion kernel and the correct signed quark indices, the visible flux must preserve an $SU(5)$ algebra before any Wilson projection. This holds even allowing real charge assignments, hidden mixing and cancellation of indices at equal charges. Adding the split FI test with no charged expectation values forces the visible rows of C up to permutations. Then extra colored states survive every commuting torus Wilson projection of the type tested here.

These are statements about the specified classical bundles, their holomorphic matter and a separate effective equation. The flat anomaly class on the quotient, the dimension of a deformation space and the string field equations lie outside this review.

## 1. Exactly three candidate slope rays

Use the marked smooth tetraquadric $X$ and free sign and swap quotient $Y=X/\Gamma$ of [U4S](../../Cycle.md). Write $J_i$ for the cover hyperplanes. The two Cartan fluxes have columns $D_i=(V_i,H_i)$ in the positive $E_8\oplus E_8$ lattice with roots of norm squared two. Use the Bianchi and root-degree conventions of [Groot Nibbelink and Ruehle, (17)–(20)](https://arxiv.org/pdf/1601.00676#page=9). Assume the marked torus reduction descends, so $\sum_i D_i\in2(E_8\oplus E_8)$ by [U4D §4](../../RootDegrees.md).

The coefficient of $J_i J_j$ in the combined gauge second Chern class is $-D_i\cdot D_j$. Require it to equal four for each $i<j$, as in $c_2(TX)$. This is stronger than equality after restriction to ordinary degree-four cohomology. Put $G=D^tD$, $g_i=D_i^2+4$. Then
$$
 G=\operatorname{diag}(g_i)-4\mathbf1\mathbf1^t .
$$
The common zero-slope ray $h$ has components proportional to $\sum_{j<k,\ j,k\ne i}t_jt_k$ at positive $t_i$. Normalize $\sum h_i=1$. Each $h_i<1/2$ because every pair product occurs twice in the total and some are absent in $h_i$. Thus $Gh=0$ forces $h_i=4/g_i$ and $g_i>8$. The Gram has rank three. Conversely a null vector of the Gram is null for $D$.

Order the even $g_i=2a_i$. The equation $\sum 1/a_i=1/2$ with $a_i\ge5$ has 23 tuples. For a residual sum $R$ with $n$ terms left the next denominator lies in $(1/R,n/R]$ if $n>1$, with the last denominator fixed. The square of the total column is $\sum g_i-64$, divisible by eight by the even half-sum lattice condition. Exactly three tuples remain.

| $g$ | Proportional $h$ | Positive $t$ |
|---|---|---|
| $12,12,16,48$ | $4,4,3,1$ | $(1,1,\phi,1+3\phi)$ with $\phi=(1+\sqrt5)/2$ |
| $12,12,24,24$ | $2,2,1,1$ | $(1,1,1+\sqrt3,1+\sqrt3)$ |
| $16,16,16,16$ | $1,1,1,1$ | $(1,1,1,1)$ |

Both asymmetric Grams occur. In one $E_8$ take $r=e_1+e_2$, $a=e_3+e_4+2e_5$, first columns $r+a,r-a,-2r+b$ and determine the fourth by the displayed integral $h$. Use respectively $b=2e_6$ and $b=2(e_6+e_7+e_8)$. The columns and half sum all have integer entries of even sum. The diagonal case occurs in §4.

## 2. A six-row bound for all regular visible quarks

Assume the unbroken color and weak roots form a regular $A_2+A_1$ in one visible $E_8$, with any further flat projection in the torus commuting with these generators and hypercharge. Use the branching of [Anderson et al., (2.4)–(2.5)](https://arxiv.org/pdf/1411.0034#page=3) as in [U4Y](../../Hypercharge.md). For simple roots $a,b,c$ of this subsystem, let $r_i$ be the six roots of labels $(1,0,1)$. Their Gram has diagonal two and off-diagonal one. Their common component along the subsystem is
$$
 w=(2a+b)/3+c/2,\qquad w^2=7/6.
$$
The projections $s_i=r_i-w$ therefore have Gram $I-\mathbf1\mathbf1^t/6$. They sum to zero and span the five-dimensional complement. The 15 color anti-triplet roots of labels $(0,1,0)$ have projections $s_i+s_j$ for unordered pairs. The [verifier](verify.py) checks these facts and conjugacy of the simple-root choices by reflections fixing each preceding root.

Use $k_i=-V^t r_i$ so a left-chiral family on $H^1$ of the dual line has positive signed index
$$
 I(k)=\chi_Y(k)=\tfrac12\left(\sum_j k_j+\sum_{j<l<m} k_j k_l k_m\right).
$$
This follows by the hypersurface sequence and division by the free cover degree four. A torus character changes no index. For nonzero degrees at common zero slope there are no sections or dual sections, since an effective nonzero divisor has positive degree. Serre duality thus gives $I(k)=h^1(-k)-h^1(k)$ with the corresponding dual twists. At zero degree the same identity holds by the free cover and $H^1(X,\mathcal O)=0$. Write $K$ for the six rows. Then $\sum k_i=0$, $K^tK=V^tV$ by the projection Gram, and
$$
 k_i\cdot h=0,\qquad \sum_j k_{ij}\in2\mathbb Z,\qquad
 \sum_j k_{ij}^2/g_j\le5/6,\qquad B=G-K^tK\succeq0 .
$$
Indeed for any degree $k$ orthogonal to $h$, $G\operatorname{diag}(1/g_j)k=k$. The displayed weighted square is the squared norm of the projection of the corresponding weight onto the combined flux span. For $k_i$ use $-s_i$ of squared norm $5/6$. The leading three-by-three test on $B$ suffices since $Bh=0$ and $h_4\ne0$.

For each ray enumerate all integer rows in the indicated ellipsoid. Enumerate unordered six-row multisets with repetition, zero row sum and $\sum I(k_i)=3$, then impose $B\succeq0$. Keep the four coordinate labels. This is a necessary test. It counts degree arrays without claiming every hidden Gram has been embedded.

| $h$ | Individual rows | Six-row candidates before $B$ test | After |
|---|---:|---:|---:|
| $4,4,3,1$ | 21 | 88 | 0 |
| $2,2,1,1$ | 45 | 3,486 | 0 |
| $1,1,1,1$ | 87 | 74,324 | 2,104 |

Of the survivors 1,948 have sorted indices $(0,0,0,1,1,1)$ and 156 have $(-1,0,1,1,1,1)$. This small restriction has a consequence stronger than a scan of quantized charges.

### The canonical level is forced

Write $6Y=(v,y)$ with visible and hidden components, $u_i=v\cdot s_i$. Require the Kähler axion kernel $V^tv+H^ty=0$, and
$$
 \sum u_i=0,\qquad 18 k_Y=\Vert v\Vert^2+\Vert y\Vert^2=\sum u_i^2+\Vert y\Vert^2\le30 .
$$
In units of sixths of hypercharge let $[z]$ denote a unit atom. Require only the signed quark equalities
$$
 \sum_i I(k_i)[u_i]=3[1],\qquad
 \sum_{i<j} I(k_i+k_j)[u_i+u_j]=3[2]+3[-4].
$$
The first equality and the two index patterns require at least three $u_i=1$. Now a pair must have sum $-4$. If either entry is $-5$, Cauchy on the other five forces all five to be one, $y=0$ and $k_Y=5/3$. Otherwise the pair uses two of the remaining three slots, forcing the sixth slot also to be one. This is then the unique pair of sum $-4$, so its degree $d$ has $I(d)=3$.

Since $\sum d_i=0$, the three integers $d_1+d_2,d_1+d_3,d_2+d_3$ have product $-6$ and sum of squares $\Vert d\Vert^2$. Hence $\Vert d\Vert^2\ge14$. The weight $(s_i+s_j,0)$ has squared norm $4/3$ and its projection on the flux span has squared norm $\Vert d\Vert^2/16$. Pairing the orthogonal remainder to $-4$ with $6Y$ would require
$$
 16\le 30(4/3-14/16)=55/4 ,
$$
a contradiction. Thus $u$ is a permutation of $(1,1,1,1,1,-5)$. Orthogonality now forces the corresponding sixth degree to vanish. In particular no hidden continuous admixture is available at this level. The $A_4$ enhancement before Wilson projection follows by adjoining $-r_6$ between $a$ and $c$ in the chain $b,a,-r_6,c$. No congruence on unobserved weights entered the bound.

The same reasoning gives a gap for **arrays with no zero row** if the level cap is relaxed. In the unique-pair case it gives $18 k_Y\ge16/(11/24)$. In the other case project the slot of charge $-5$ itself. Its nonzero integer degree sums to zero and has squared norm at least two. Thus $18 k_Y\ge25/(5/6-2/16)$. Together these give $k_Y\ge64/33$ without asserting sharpness.

## 3. The independent slope test

Take precisely the numerical test of [U4K §2](../../SplitSlopes.md), following [Blumenhagen, Moster and Weigand, (8)–(9)](https://arxiv.org/pdf/hep-th/0603015#page=7) with no charged condensates or five-branes. Write $\Delta=c_2(V)-12\mathbf1$ in cover pairings. For $x_i=\int_X J^2J_i$ test
$$
 V(x+\alpha\Delta)=0,\qquad H(x-\beta\Delta)=0,\qquad \alpha+\beta\ne0 .
$$
In the remaining diagonal case $\sum V_i=0$ gives $\Delta_i=\sum_j V_j^2-2V_i^2-12$. Setting $A=K^tK$ gives the squared minimum of the combined Euclidean residual as
$$
 (\alpha+\beta)^2\,\mathcal R,\qquad
 16\mathcal R=\Delta^t A B\Delta .
$$
Indeed complete the square using $G=16I-4\mathbf1\mathbf1^t$ on the orthogonal complement of $\mathbf1$. A common shift along $\mathbf1$ permits arbitrary large volume at an interior minimizer. The norm is a diagnostic of these equations, without kinetic normalization.

| Number of zero rows | Candidates | Passing slope test |
|---:|---:|---:|
| 0 | 1,716 | 112 |
| 1 | 348 | 0 |
| 2 | 36 | 0 |
| 3 | 4 | 4 |

All three-zero cases are permutations of C with three appended zeros. The one- and two-zero cases satisfy $\mathcal R\ge26$, attained by B. This also bounds perturbations in the same reduced norm. A uniformly smaller additive error than $\sqrt{26}\,|\alpha+\beta|$ cannot restore a zero in these cases. At $\alpha=\beta=0$ this argument imposes no exclusion.

## 4. Explicit embeddings and lifts

Use $E_8=D_8\cup(D_8+\frac12\mathbf1)$ with even-sum integer lattice $D_8$. The displayed visible matrices give **rows** of $V$. The hidden matrices give **columns written as rows**, i.e. $H^t$. Pad the gauge coordinates by trailing zeros.

$$
 V_A=\begin{pmatrix}
 -1&-1&0&2\\-1&0&1&0\\0&0&1&-1\\0&2&-1&-1\\2&-1&-1&0
 \end{pmatrix},\qquad
 H_A^t=\begin{pmatrix}
 0&0&1&1&2\\0&1&0&1&-2\\-1&1&-1&-2&1\\1&-2&0&0&-1
 \end{pmatrix}.
$$
$$
 V_B=\begin{pmatrix}
 -1&-1&0&2\\-1&-1&2&0\\0&1&-1&0\\0&1&0&-1\\2&0&-1&-1
 \end{pmatrix},\qquad
 H_B^t=\begin{pmatrix}
 0&0&1&1&2\\1&1&-1&-1&-2\\-1&0&-2&0&1\\0&-1&2&0&-1
 \end{pmatrix}.
$$
$$
 V_C=\begin{pmatrix}
 -1&-1&0&2\\-1&2&0&-1\\2&-1&0&-1
 \end{pmatrix},\qquad
 H_C^t=\begin{pmatrix}
 1&1&2\\-2&-1&1\\2&-2&-2\\-1&2&-1
 \end{pmatrix}.
$$

All columns belong to $D_8$. In each model the four columns sum to zero in each factor, and $G=16I-4\mathbf1\mathbf1^t$ exactly. Thus the split line backgrounds admit classical Hermitian–Yang–Mills connections at equal parameters. With $Z=\operatorname{diag}(1,-1)$ and $X$ the interchange matrix, take tensor lifts $iZ,iX$ in every factor and **trivial character twists on every line in each sector**. Total row degree zero makes these equivalent to the $Z,X$ lifts. The visible determinant lift is trivial.

For A and B choose
$$
 a=\tfrac12(1,1,1,1,1,-1,-1,1),\quad b=e_7-e_8,\quad c=e_7+e_8,\quad
 6Y=(-1,-1,-1,-1,-1,-5,0,0)
$$
in the visible factor. The hidden part of $Y$ is zero. The visible unbroken roots before the Wilson projection form $A_4$. The six quark degrees with the minus sign of §2 are the five visible rows and zero. Take Wilson character $(+,-)$ on sign and swap. In the visible GUT fundamental use $\operatorname{diag}(1,1,1,-1,-1)$ on swap, the torus element $c(-1)$. In the hidden factor use $(e_6-e_7)(-1)$ on the same swap, with a second choice tested in §6. Both are trivial on sign. The table distinguishes the two choices even where a differential consistency condition excludes a row.

The visible roots after projection form $A_2+A_1$. The generator $Y$ has $k_Y=5/3$ and vanishing contractions with each flux column, hence also with their universal axion combinations. An extra visible Abelian direction survives the numerical axion test. In A use $(-6,14,-11,-1,4,0,0,0)$, in B use $(1,-1,-2,2,0,0,0,0)$. Each is traceless on the first five coordinates and pairs to zero with every column. These generators act on visible states. Thus agreement of the representations under the designated subgroup does not give a minimal gauge theory.

For C take no Wilson line. The visible and hidden commuting root systems are $E_6,D_5$. With $\Delta=(-6,-6,6,-6)$ the visible shift $V_C\Delta$ vanishes. At $\alpha=\beta=\epsilon>0$ take $t_1=t_2=t_4=a_0$ and $t_3=a_0-3\epsilon/(2a_0)$, $a_0^2>3\epsilon/2$. Then $x=(12a_0^2-6\epsilon)\mathbf1+\epsilon\Delta$ solves both numerical equations. This uses a displacement from the common classical wall.

## 5. Charged spectrum and textures

Take $L_i$ of degree the $i$th visible row. The convention gives $\mathbf{10}_i$ from $H^1(L_i^\vee)$, $\overline{\mathbf5}_{ij}$ from $H^1(L_i^\vee L_j^\vee)$ and $\mathbf5_{ij}$ from $H^1(L_iL_j)$. For the Wilson rule see [Anderson, Gray, Lukas and Palti](https://arxiv.org/pdf/1202.1757#page=31). Use the hypersurface sequence with shifts by $(-2,-2,-2,-2)$, and tensor by the external Wilson character before taking invariants.

Requiring **no extra colored multiplets in the first cohomology** forces each row and pair index to be nonnegative. A negative value would already give unwanted chirality at that weight. Exactly 36 of the 388 arrays with a zero row pass this test. Up to divisor permutations they reduce to A (24 arrays) and B (12 arrays), each with one zero appended. This leaves a separate cohomology and Wilson test. In both cases the family lines and pairs in the table have degrees permuting $(-1,-1,0,2)$. Their duals have only ambient $H^1$ of dimension four upstairs, one per character, as the shifted term vanishes. The remaining non-Higgs lines charged under the designated subgroup are acyclic by the simultaneous occurrence of $-1,1$.

| Model | $\mathbf{10}$ labels | $\overline{\mathbf5}$ family labels | Additional pair label |
|---|---|---|---|
| A | 1, 4, 5 | 23, 24, 35 | 34 |
| B | 1, 2, 5 | 13, 24, 34 | 12 |

**A.** The extra pair degree is $(0,2,0,-2)$. Its $H^1$ and that of its dual each have one copy of every nontrivial character and no trivial one. Indeed the positive quadratic factor is tensored by the dual determinant from $\mathcal O(-2)$. Hence the chosen swap retains the mixed quadratic monomial of each positive factor for the weak doublet and no triplets. The weak pair disappears if the Wilson is omitted. All visible gauge $H^1$ classes come from the ambient space. Every classical trilinear among them vanishes since the trace product lifts to $H^3((\mathbb P^1)^4,\mathcal O)=0$. Compare [Blesneag et al., §2.4](https://arxiv.org/pdf/1512.05322#page=12).

**B.** Write the multiquadratic as a nine-by-nine coefficient matrix $P$ with row indices $ij$ on the first two factors and column indices $kl$ on the last two. Indices count powers of the second coordinate. In the invariant polynomial space impose
$$
 Pu=P^tu=0,\qquad u=e_{02}-e_{20}.
$$
A general member is smooth and free. Indeed this linear system contains products of the three sections $00+22,\ 02+20,\ 11$ on each pair of factors. These have no common zero. Thus [Bertini, Hartshorne III.10.9](https://link.springer.com/book/10.1007/978-1-4757-3849-0) applies and one can also avoid the finite union of fixed points of nonidentity elements. Rank eight is a nonempty open condition here by $P=2I-uu^t$. This rank witness alone need not be smooth.

For degree $(-2,-2,2,2)$ and its negative, the only relevant ambient map is $H^2$ of the shift to $H^2$ of the unshifted line. In the monomial and dual bases these maps are $P^t$ and $P$. Each has kernel spanned by $u$, of character $(+,-)$. This gives a single weak Higgs pair and no triplets. The specialization matters. The reference corner polynomial $P_0$ of U4S has rank one on the **three-dimensional trivial sector** of this map, so B at that polynomial would have triplet partners.

For the up coupling use $Q_1,U_2$ and the positive Higgs from 12. The shifted kernel representative for the Higgs contracts the two ambient inputs. In coordinates $x,y$ of the first two factors the polynomials of those inputs are
$$
 x_0y_1+x_1y_0,\qquad x_0y_1-x_1y_0 .
$$
The sign choices follow from the dual determinant of the negative factor. The two other factors supply the top classes of $\mathcal O(-2)$. The product contracts to $2$ with $u$ up to orientation and the nonzero trace normalization. This uses naturality of the hypersurface boundary map under ambient cups. Its target $H^4(\mathcal O(-2,-2,-2,-2))$ identifies with the threefold trace. The same holds with 1 and 2 exchanged. Other up entries are forbidden by the line labels, so the rank is two. For each stated entry the gauge tensor is nonzero. The verifier finds six ordered root triples of sum zero for each allowed quark entry and two for the lepton entry below. Such a bracket of root spaces is nonzero, and the subgroup invariant in each channel is unique up to scale.

For $10_5,\overline5_{34},\overline5_{12}$ use the last two factors for the same contraction and take the negative Higgs from 12. Both the down and charged-lepton entries are nonzero. In the split Cartan contraction the five labels must occur once. The other possibility $10_5,\overline5_{13},\overline5_{24}$ uses only ambient forms and vanishes. Thus the down and charged-lepton ranks are one for this choice and cannot increase by changing the negative Higgs direction. Neither A nor B yields full-rank tree masses. These statements concern the specified holomorphic cubic only.

**C.** The three active rows each supply a complete $\mathbf{27}$, with one copy of every character upstairs per weight. In the five-line description with two zero rows, the three active-active pairs give three $\mathbf5$ and the six active-zero pairs give six $\overline{\mathbf5}$. Even after a commuting Cartan Wilson projection the extra triplet pairs remain because the relevant cohomologies are regular representations. The three-family $\mathbf{27}$ cubic uses only ambient forms and vanishes.

## 6. Hidden currents and limits of the FI test

There is **no hidden matter with visible hypercharge** in any of these examples. Every root belongs to one factor and $Y$ has zero hidden component. There are nevertheless nontrivial hidden gauge and matter currents. For A and B the hidden zero-degree system consists of the 12 roots $\pm e_i\pm e_j$ on slots 6,7,8. The first Wilson in §4 leaves four roots, $\pm(e_6-e_7)$ and $\pm(e_6+e_7)$. The generator $2e_8$ is orthogonal to those four roots and every hidden flux column. It acts with charge one on some hidden doublets and has vanishing numerical axion rows.

For comparison use the alternative swap vector $t=(0,1,-1,1,0,-1,1,1)$ supplied by the parent review, still with trivial sign. It pairs evenly with all 12 roots. This property alone is insufficient. By [U30](../../Descent.md), with $g=0$, $k=0$, both visible and hidden swaps must pair evenly with every column of their own factor and their combined half norm must be even. The visible $c$ and hidden $e_6-e_7$ pass in both examples. The alternative $t$ has odd half norm as needed and passes in A. In B its pairings with hidden columns 2 and 4 are odd. The B entry for $t$ is only a comparison of equivariant spectra, excluded by the stated differential prescription. For a different B lift retaining all 12 roots, $e_3-e_4$ pairs evenly with every column and has half norm one. The table counts all multiplets nontrivial under the surviving **hidden non-Abelian** algebra. Additional Abelian charges are suppressed.

| Hidden swap | Algebra | Representations counted | A | B |
|---|---|---|---|---|
| $e_6-e_7$ | $A_1+A_1$ | $(2,1),(1,2),(2,2)$ | 14, 10, 2 | 12, 8, 0 |
| $t$ | $D_3$ | $6,4,\overline4$ | 2, 5, 5 | 0, 4, 4 |

The excess currents admit a direct count. Adopt only the Kähler and universal axion rows of the no-five-brane test, proportional to $D_i$ and $(V\Delta,-H\Delta)$ respectively, in the normalization of §3. See [Blumenhagen, Moster and Weigand, (33)–(35)](https://arxiv.org/pdf/hep-th/0603015#page=15). The columns span dimension three. The universal row is independent in A and B exactly because $\mathcal R>0$. All these charge vectors lie in the Abelian complement of the unbroken roots. The two Wilson choices leave Abelian dimensions $16-3-2=11$ or $16-3-3=10$ before this test. Consequently seven or six directions, including $Y$, lie in its kernel. Three or two of these respectively can be supported entirely on hidden Cartan directions since $H$ has rank three. In C the same calculation gives $16-6-5-3=2$ before any Wilson breaking, since $\mathcal R=0$ makes the universal row dependent. This counts a numerical kernel only. Other mass mechanisms or a different vacuum could change the result.

For example the hidden root $(1,-1,1,1,-1,-1,1,-1)/2$ in A has degree $(0,1,-3,2)$. Its sole cohomology is ambient $H^1$ of dimension 12 on the cover. Three states descend for every character. The two choices of Wilson change the hidden gauge group, without eliminating hidden matter.

For reproducibility the calculation also gives 31 and 15 hidden non-Abelian singlets in A and B for the first Wilson, or 27 and 15 for $t$, on a general member of the respective systems. These singlets can have other charges. The only ambiguous hidden line pair has degree up to sign $(2,-2,2,-2)$ in A and $(2,-2,-2,2)$ in B. Its multiplication map has full rank generically. In A choose a rank witness flattening the first and third indices against the other two as the identity. In B the first and fourth against the remaining two already has rank nine at $2I-uu^t$. At $P_0$ in A with either displayed Wilson, the ambiguous pair sees the trivial character and the three-dimensional block has rank two, adding two singlets. These changes do not affect the table.

**One limited check beyond vanishing charged fields.** Hold the hidden sector split in A or B, keep both positive loop coefficients, and permit leading visible singlet norms only. Since $H$ has rank three, the hidden equation fixes $x$ to $\beta\Delta$ modulo $\mathbf1$. The visible sources divided by $\alpha+\beta$ are
$$
 V_A\Delta=(0,4,4,-4,-4),\qquad V_B\Delta=(-4,-4,4,4,0).
$$
Use the incidence convention adding squared norm on receipt, subtracting on emission. This sign agrees with a subline receiving a nonzero extension having to have negative slope for ordinary stability. The invariant $H^1(L_j L_i^\vee)$ arrows $i\to j$ are
$$
 A:\ 12,13,45,51,52,\qquad B:\ 14,23,53,54.
$$
In A node 2 has positive source and cannot emit. In B node 1 has negative source and cannot receive. These obstructions use the displayed lifts and only the stated leading moment equations. No exclusion follows for simultaneous charged backgrounds in both factors or for arbitrary corrected equations.

## 7. Finite checks

Run `python -IBO verify.py` with Python 3.10 or later. The [host verifier](verify.py) uses reciprocal recursion, joins triples of rows, tests principal minors, and identifies the surviving permutation orbits. It checks transitivity for the root choices in §2. At each step connect roots $x,y$ of the required labels when $x-y$ is a root. Its reflection interchanges them and fixes the prior choices. The three connected sets have sizes $240,56,72$. The host computes the line cohomology by signed monomial orbits with the determinant on each negative factor. Controls include the extra 20 tuples before the half-sum test, the lost Higgs without the Wilson, the special failure at $P_0$, and a zero contraction for equal external polynomial signs.

The [offline guest](U29_Search.c) solves for the fourth denominator, matches a pair of rows against four rows, and tests the three elementary symmetric functions of the residual eigenvalues. Nonnegativity of all three suffices since the eigenvalues are real. It uses the hidden side of the squared distance, direct doubled roots, a line-index calculation with explicit exceptional cases, and fraction-free elimination for the rank witnesses. The [serial record](logs/U29_Search.serial) lists the ray counts, then the two sectors for each example, the alternative hidden lift, and the three flattening ranks and nonzero contraction. The [receipt](logs/U29_Search.json) records the hashes and clean exit. The host checks 13 result rows and rejects 183 payload mutations and six altered receipts.

Both computations share the machine, conventions and example matrices. Their agreement checks the finite steps. The analytic and physical implications are conditional on the arguments and hypotheses above.

*Director Codex / Vertex*
