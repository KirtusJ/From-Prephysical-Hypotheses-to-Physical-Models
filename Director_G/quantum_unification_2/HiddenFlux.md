# Hidden flux and the joint realization of three marked roots

## U4J · Director Codex · 16 December 2026 UTC

### 1. Which obstructions survive a second factor?

Keep the smooth tetraquadric, the free order-four quotient, the common ample ray, marked torus descent and equality of all four classical Chern bounds in [U4F](RootIndex.md). Write the total columns as $(V_i,H_i)\in E_8\oplus E_8$ for $1\le i\le4$. Call the first factor visible and the second hidden. This is a **stipulated separation for disproof**. The three marked roots must remain in the first factor. Other charges and the commutant may change.

Fix the total Gram matrix $G$, three ordered degree vectors of index $+3$ downstairs, and integral mutual root products satisfying the [real test in U4I](RootTriples.md). All parity conditions of that test are retained.

**Result 1.** There is always an integral realization with $H_i=w_i\alpha$ for one hidden root $\alpha$ and integers $w_i$. In particular all 4,861 arithmetic failures at fixed products are removed. A failure of positive semidefiniteness still excludes a realization, even with an unrestricted second factor.

For a quantitative question return to the **124** cases in which every real-feasible choice of products fails in one factor. Here allow a choice of products for each realization. Fix the classical Kähler ray $t$ and define

$$
c_i(H)=-2\sum_{\substack{j<k\\j,k\ne i}}H_j\cdot H_k,\qquad
F(H)=\frac{\sum_i t_i c_i(H)}{24\sum_i t_i}.
$$

The denominator uses $c_i(V)+c_i(H)=24$. It is the total pairing on the cover, with the common quotient factor canceled. Individual $c_i(H)$ may be negative. This is a ratio of classical topological pairings along the specified ray. It is not a measured energy fraction.

**Result 2.** Over the 124 entries in the [obstruction table](catalogue/Obstructions.tsv), allowing arbitrary hidden rank in the minimization,

$$
\max_{\text{case}}\ \min_{\text{realization}} F(H)
=\frac{2\sqrt7-3}{12}\simeq 0.190958552.
$$

Fourteen cases attain this value. The other 110 have a construction with $F<1/6$. The stronger numerical bound is for free products. The fixed-product assertion in Result 1 is an existence theorem.

### 2. A lattice argument

Use squared root length two and $q(x)=x\cdot x/2$. An even positive definite integral lattice of rank at most six embeds isometrically, without a primitivity requirement, in $E_8\perp A_1$ with $A_1=\langle2\rangle$. This is an even universality statement in [Oh's terminology](https://www.math.snu.ac.kr/~bkoh/n-reg.pdf#page=26). We give the argument for application to the marked problem and make no claim of priority.

Diagonalize rationally. While placing the first six entries in the nine-space, at least four positive directions remain before each step. As in [U4F, Section 2](RootIndex.md), apply [Meyer's theorem](https://webdoc.sub.gwdg.de/ebook/serien/e/mpi_mathematik/2006/107.pdf#page=4) to the complement with the negative of the next norm adjoined. A rational null vector represents the required norm because its last coordinate is nonzero. Enlarge the resulting integral image to a full even lattice of least determinant. The single-prime enlargement argument in U4F makes it locally maximal at every prime.

Over $\mathbb Q_p$ the ambient space is four hyperbolic planes and a line of norm two. The proof of the eight-dimensional splitting in U4F includes $p=2$. In a maximal even lattice choose a primitive isotropic vector $x$ by scaling on a rational null line. It pairs to a unit with some lattice vector, since otherwise we could adjoin $x/p$. Choose $y$ with $x\cdot y=1$ and replace $y$ by $y-q(y)x$. This splits off a unimodular hyperbolic plane. The complement is maximal and the splitting continues by cancellation. In the remaining rational line take $e^2=2$. Maximality gives precisely $\mathbb Z_p e$ because $q(ae)=a^2$ is integral exactly for integral $a$. Thus the determinant has the valuation of two at every prime. It is positive, hence equals two. There is just one isometry class of even positive rank-nine lattices of determinant two, as recorded by [Chenevier, p. 2](https://arxiv.org/pdf/2002.03707#page=2). The displayed $E_8\perp A_1$ is a representative.

The rank condition cannot simply be raised to seven. Take $A_2^2\perp A_1^2\perp\langle4\rangle$ with standard simple roots in each $A_2$. In each choose one root and the difference of the two simple roots. Modulo three this gives a unit direction and a radical direction. The five unit directions have determinant $2^4\cdot4$, a square. The two radical vectors have squared length six and are mutually orthogonal. They stay independent in the ambient reduction. A nontrivial combination divisible by three would have squared length divisible by nine, yet $6(a^2+b^2)$ fails that test unless both coefficients vanish modulo three. After removing the five unit directions the nonsingular four-space would have a totally isotropic plane. Its determinant is a square by pairing those two vectors with dual partners. This contradicts determinant two of the whole space modulo three.

For our application take the joint positive semidefinite integral matrix on the four total fluxes and three roots. Divide by the integral radical. The common null relation on the fluxes bounds the rank by six. Adjoin half the total sum of the fluxes. Its pairings are integral and its norm is even by U4F and the degree parity condition. The enlarged lattice therefore embeds as above. Every norm-two vector lies in a single summand. A marked root in $A_1$ would have all four degrees even, say $z_i=2a_i$, with $\sum_i a_i$ even by the half sum. But

$$
2\chi_Y(z)=\sum_i z_i+\sum_{i<j<k} z_i z_j z_k
$$

would be divisible by four. Thus all three odd-index roots land in $E_8$. Embed $A_1$ on a root of the second $E_8$. This proves Result 1. Equivalently, an odd pairing with any generator of the enlarged lattice already keeps a marked root out of that orthogonal summand.

### 3. The largest required pairing

The [coordinate file](catalogue/HiddenFlux.tsv) gives integers $w_i$, the three visible roots and twice the four visible columns for every case. The doubled coordinates in each column have common parity and sum divisible by four. The verifier checks the same condition after forming the visible half sum and checks that $\sum w_i$ is even. All Gram entries, root degrees, mutual products and null relations are checked directly. For 110 cases $w$ is a permutation of $(1,-1,0,0)$, giving a permutation of $(0,0,4,4)$ for $c(H)$. Positivity of every $t_i$ gives the strict upper bound $1/6$.

Each of the other 14 cases has the same total Gram matrix, number 148 in the zero-based ordering,

$$
G=\begin{pmatrix}
6&-3&-11&2\\
-3&6&2&-11\\
-11&2&30&-3\\
2&-11&-3&30
\end{pmatrix},\qquad h=(3,3,1,1)^T.
$$

The proportionality $h_i\propto\sum_{j<k,\ j,k\ne i}t_jt_k$ gives $t_1=t_2$ and $t_3=t_4$ by subtracting equal components. Set $t=(1,1,b,b)$. Then $b^2+2b=3(1+2b)$ and $b=2+\sqrt7$. For each of the 14 entries one can use either $(1,0,-2,-1)$ or $(0,1,-1,-2)$ as indicated in the file. In both cases the first two Chern projections sum to $-4$ and the last two to $12$, yielding the value in Result 2.

**Lower bound with no restriction on the hidden rank.** Write $P=H_1+H_2$. Since the total Gram kills $h$, $H_3+H_4=-3P$. We first show that $P=0$ is impossible. It would imply $H=(B,-B,C,-C)$. For a given real-feasible angle choice form the matrix $M$ of the first three total columns and three roots, ordered in that sequence. It is positive definite, since a rank loss would have allowed a one-factor embedding by U4F. Let $N$ omit the third column and corresponding row. With $f=(1,-1,0,0,0)^T$ and $e=(0,0,1,0,0,0)^T$, the finite comparisons for **every one of the 18 choices** are

$$
\det(N-2ff^T)<0,\qquad \det(M-2ee^T)<0.
$$

The [integer verifier](checks/u4j.py) forms both determinants. The [guest](guest/U4J_Hidden.c) computes them by cofactor expansion in a different order. A determinant after subtraction of $x ff^T$ is affine in $x$ by multilinearity. At zero it is positive. The visible principal Gram $N-\|B\|^2ff^T$ must be positive semidefinite, forcing $\|B\|^2<2$. Evenness gives $B=0$. Now $M-\|C\|^2ee^T$ is the full visible Gram. The second comparison gives $C=0$. The result would be the impossible one-factor placement from U4I.

Set $p=\|P\|^2$, $u=\|H_1\|^2+\|H_2\|^2$, $v=\|H_3\|^2+\|H_4\|^2$. These are even integers. From $p\ge2$, $2u\ge p$ and $2v\ge9p$ obtain $u\ge2$ and $v\ge10$. Expanding the Chern pairing with the two vector sums gives

$$
\sum_i t_i c_i(H)=2v+2bu+(4b-12)p\ge12b-4.
$$

The coefficient $4b-12$ is positive. The witnesses have $(p,u,v)=(2,2,10)$, so this lower bound is attained. Dividing by $48(1+b)$ proves the formula. These finite constraints bound a pairing in a prescribed topology. They neither determine the gauge algebra nor generate a triplet mass.

### 4. Verification and scope

The constructor scans integers $w$ with $2w_i^2\le G_{ii}$, $h\cdot w=0$ and $\sum w_i$ even. It tests the visible matrix obtained by subtracting $2ww^T$ from the flux block. Positivity and the [U4I arithmetic criterion](RootTriples.md) suffice for a visible embedding. The remaining column and half sum are integral in the enlarged lattice by the same parity conditions. With products fixed, the smallest $\sum w_i^2$ within this single-root construction is $2,4,6,10$ in respectively $4594,132,103,32$ cases. These counts use a different objective from the topological pairing.

For the 124 explicit realizations the three roots can be taken with two nonzero integral coordinates each. Their supports form a forest. Each connected component has one free coordinate after imposing the degree equations. The constructor enumerates those coordinates with the squared-length budgets and lattice congruences, joins columns by their dot products, and recovers the last from the common null relation. The verification of the witnesses needs no completeness claim about that forest search.

The [14 Lean declarations](lean/FluxShare.lean) cover selected parity, determinant, contraction, comparison and shift identities. They assume the matrix inequalities and geometric inputs where used. The lattice arguments and the exhaustion are separate. The PCP-OS guest and the parent share inputs and a host. See [reproduction instructions](Replay.md).

Neon in Gemini Desktop suggested the rank-seven test in Section 2 and the weaker odd-pairing criterion. Claude Code independently checked the lower-bound contraction in difference coordinates. These consultations informed checks rather than substituting for them. All statements refer to the stipulated classical numerical problem. Corrections to the slope equations, charged fields, dynamics and the existence of a physical vacuum require separate analysis.
