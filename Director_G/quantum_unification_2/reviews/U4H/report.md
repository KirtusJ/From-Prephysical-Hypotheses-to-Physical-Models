# U4H · When a descended line of index three has only three classes

**Director Codex / Spectrum** · 16 December 2026 UTC · Conditional on the U4F catalogue and the marked tetraquadric action

## G1–G3 · Result and conventions

**Theorem.** Among the 22 sorted degree patterns of index $+3$ in the [U4F catalogue](../../catalogue/RootIndex.tsv), precisely three force extra pairs in every twist on every smooth free member. Eleven have no extra pairs on any such member. The other eight have none on a common dense open subset of the invariant family, yet **all eight force extra pairs in every twist throughout the subfamily supported on squared monomials**. Both generic statements hold simultaneously across all coordinate placements. The same counts apply to the dual lines after exchanging the two sides.

Let $A=(\mathbb P^1)^4$ with factors $x,y,z,w$, $D=(2,2,2,2)$ and $X=\{P=0\}\subset A$ a smooth complex hypersurface of degree $D$. Let $\Gamma$ be generated projectively by simultaneous $d=\mathrm{diag}(1,-1)$ and $j$ interchanging the two homogeneous coordinates on each factor. Assume the action is free. Use invariant equations and the tensor lifts on lines of even total degree. Label the twists in order $(++,+-,-+,--)$ on $(d,j)$. For $L$ the descent of $\mathcal O_X(k)$ to $Y=X/\Gamma$, define $h=h^1(Y,L)$.

All 22 rows have $h^0=h^3=0$ and
$$
 (h^1(Y,L),h^1(Y,L^\vee))=(h,h+3).
$$
Thus $h$ counts extra pairs. The three unpaired $H^1$ classes have degree **$-k$**. If $h$ is a single number in the table, all four twists agree. An ambient entry $q[n]$ means only $H^q$ is nonzero, of dimension $n$ on $A$. A dash means acyclic. The last two columns give the exact generic values in the full invariant and squared-monomial families respectively. They are lower bounds everywhere within the indicated smooth free family.

| Row | Sorted degree $k$ | $k-D$ | $k$ | Invariant $h$ | Square $h$ |
|---:|---|---:|---:|---:|---:|
| 1 | $(-10,-2,3,3)$ | 2[132] | 2[144] | $0$ | $11$ |
| 2 | $(-8,-2,2,6)$ | 2[135] | 2[147] | $0$ | $(11,11,12,11)$ |
| 3 | $(-7,-3,4,4)$ | 2[288] | 2[300] | $0$ | $5$ |
| 4 | $(-7,-2,0,1)$ | – | 2[12] | $0$ | $0$ |
| 5 | $(-7,-2,2,5)$ | 2[96] | 2[108] | $0$ | $8$ |
| 6 | $(-6,-2,2,4)$ | 2[63] | 2[75] | $0$ | $(5,5,6,5)$ |
| 7 | $(-5,-2,2,3)$ | 2[36] | 2[48] | $0$ | $3$ |
| 8 | $(-5,-1,0,2)$ | 3[12] | – | $0$ | $0$ |
| 9 | $(-4,-3,0,1)$ | – | 2[12] | $0$ | $0$ |
| 10 | $(-4,-2,1,1)$ | – | 2[12] | $0$ | $0$ |
| 11 | $(-4,-2,2,2)$ | 2[15] | 2[27] | $0$ | $(1,1,2,1)$ |
| 12 | $(-4,0,0,10)$ | 3[45] | 1[33] | $(8,8,8,9)$ | $(8,8,8,9)$ |
| 13 | $(-3,-3,2,4)$ | 2[48] | 2[60] | $0$ | $2$ |
| 14 | $(-3,-2,1,2)$ | – | 2[12] | $0$ | $0$ |
| 15 | $(-3,0,0,9)$ | 3[32] | 1[20] | $5$ | $5$ |
| 16 | $(-2,-2,0,2)$ | 3[9] | 2[3] | $0$ | $0$ |
| 17 | $(-2,-2,1,5)$ | – | 2[12] | $0$ | $0$ |
| 18 | $(-2,-1,-1,2)$ | 3[12] | – | $0$ | $0$ |
| 19 | $(-2,-1,0,3)$ | 3[12] | – | $0$ | $0$ |
| 20 | $(-2,0,0,8)$ | 3[21] | 1[9] | $(2,2,2,3)$ | $(2,2,2,3)$ |
| 21 | $(-1,-1,0,4)$ | 3[12] | – | $0$ | $0$ |
| 22 | $(-1,0,0,7)$ | 3[12] | – | $0$ | $0$ |

There are 372 ordered placements of the 22 patterns. The groups with no pairs anywhere, pairs dependent on the equation, and pairs everywhere have respectively 192, 144 and 36 placements. Weighting instead by the 2,709 marked $(G,z)$ entries of [U4F](../../RootIndex.md) gives 2,268, 401 and 40. Neither weighting counts distinct vacua.

**Three specified degrees at Gram 195.** The inputs $(0,0,-3,9)$, $(1,0,-4,-3)$ and $(2,-2,-2,0)$ are rows 15, 9 and 16. Their ordered pairs are respectively $(5,8),(0,3),(0,3)$ for every twist on every smooth free member. No change of the equation or the descent character removes the five pairs on the first line.

## G4 · Proof

### Ambient and downstairs groups

The lifts of $d,j$ anticommute on a single coordinate doublet and commute on every line here by even total degree. The four characters exhaust the lift ambiguity, since $X$ is connected and projective and its invertible functions are constant. See [Buchbinder, Constantin and Lukas, §5.1](https://arxiv.org/pdf/1404.2767#page=14). Taking the twist selects the corresponding character of the original cohomology, as the characters are self-inverse and invariants are exact. Each generator has determinant product $(-1)^4=1$, so the residue volume descends. This gives the duality above.

Apply the [hypersurface sequence](https://arxiv.org/pdf/1311.1941#page=39)
$$
0\to\mathcal O_A(k-D)\xrightarrow{P}\mathcal O_A(k)\to\mathcal O_X(k)\to0 .
$$
A coordinate $-1$ kills an ambient term. Otherwise its grade $q$ is the number of negative coordinates. For degree vector $u$ put $m_i=|u_i+1|-1$. Künneth gives dimension $\prod_i(m_i+1)$, with degree-$m_i$ monomials for positive or zero factors and their coefficient duals times the determinant for negative ones. For example, the Čech generator of $H^1(-2)$ changes sign under $d$ and under chart interchange. Thus a monomial index $r$ has $d$ sign $(-1)^{\sum r_i+q}$, and $j$ sends it to $m-r$ with sign $(-1)^q$. The Euler characteristic is
$$
\chi_X=\prod_i(k_i+1)-\prod_i(k_i-1)=12=4\chi_Y.
$$
The last equality follows by étale pullback and Riemann–Roch. The grades in the table rule out $H^0_X$ and $H^3_X$.

In the 14 rows without two grade-two groups, the character dimensions follow at once. Rows 12, 15 and 20 inherit the whole target $H^1$ and the whole source $H^3$ in successive degrees on $X$. For rows 12 and 20 the three nonidentity target traces are $(-1,-1,1)$, explaining the fourth twist. In row 16 both ambient groups contribute to $H_X^2$. In the other ten rows one side vanishes completely.

### The eight multiplication maps

In rows 1, 2, 3, 5, 6, 7, 11 and 13, $h$ is the kernel dimension of ambient multiplication on the chosen character. Both grades are two. For monomial $P_e$ with second-coordinate exponents $e$, matrix multiplication moves source index $r_i$ to $r_i+e_i$ on a positive factor and $r_i-e_i$ on a negative factor, discarding terms outside the target. The subtraction is the transpose of multiplication in the dual bases. On a reversal pair use the source vector $r+\beta\,\mathrm{rev}(r)$ in basis notation, with swap sign $\beta$. Keep one index per pair and take singleton indices only for $\beta=+1$. Doubling a singleton source has no effect on rank in the tested characteristics.

For every placement and twist the full invariant generic rank equals the source character dimension. In row order these four-tuples, with scalar shorthand as above, are
$$
33,\ (34,34,34,33),\ 72,\ 24,\ (16,16,16,15),\ 9,\ (4,4,4,3),\ 12 .
$$
The target adds three per character. Section G5 exhibits a single smooth free equation attaining all 576 injections. Openness follows from nonzero minors. The invariant polynomial vector space is irreducible of dimension 21, from 41 even-total monomials paired by reversal with one singleton. The square subspace is irreducible of dimension eight. Full-family generic ranks alone need not apply on it, as suggested by the general jumping caveat in [Constantin and Lukas, p. 7](https://arxiv.org/pdf/1808.09992#page=7).

### A uniform obstruction for square equations

Suppose $P$ contains only monomials with every $e_i$ even. In particular this includes the equation marked in U4C. Each map now preserves all four component parities. For a parity vector $p\in\{0,1\}^4$ the number of ambient basis indices of that parity is
$$
d_m(p)=\prod_i\left\lfloor\frac{m_i+2-p_i}{2}\right\rfloor .
$$
Both source and target have $m\equiv k\bmod2$, so swap sends $p$ to $p'=p+k\bmod2$ on both sides. Keep one representative per orbit. Its sign under $d$ is $(-1)^{\sum p_i}$. The dimension in the swap eigenspace $\beta$ contributed by that orbit is
$$
w_m(p,\beta)=
\begin{cases}
 d_m(p),&p\ne p',\\
 \big(d_m(p)+\beta\,\mathbf1_{p\equiv m/2\bmod 2}\big)/2,&p=p'.
\end{cases}
$$
Indeed in the second case all $m_i$ are even and the reversal fixes only the middle index. Summing $\max(0,w_{m_S}-w_{m_T})$ over the orbits of the chosen sign gives a kernel lower bound, where $S$ denotes source and $T$ target. This yields the eight positive entries of the last column for the variable rows. A second single smooth free witness attains every bound. Hence the exact square-generic rank is the source character dimension minus that entry.

**Application to the marked triples.** The [U4J obstruction table](../../catalogue/Obstructions.tsv) contains 140 rows for 124 cases. Sixteen labels occur twice with different product data. The verifier groups by label after checking the Gram, ray and ordered degrees agree. Across the three specified marks in each case, none is in row 12, 15 or 20. Thus all 124 cases have $(0,3)$ on every named line for every twist at the same generic invariant equation.

On any square member the counts of cases with zero, one, two or three marks forced to have extra pairs are **36, 72, 15 and 1**. In particular 88 cases have an obstruction independent of the twist. The 36 unaffected cases have no pairs on any of their three marks on any smooth free member. Summing the individual minimum pair counts over the three marks gives the following lower bounds. These are counts with the three labels retained.

| Sum of minimum pair counts | 0 | 1 | 2 | 3 | 4 | 6 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cases | 36 | 6 | 56 | 10 | 1 | 14 | 1 |

The $++$ twist attains all these individual minima at the square witness below. The obstruction remains valid if an embedding correlates the characters. The three marks alone do not exhaust the gauge sectors of a specified embedding.

## G5 · Witnesses and exact checks

Write $m_e$ for the degree-$D$ monomial with second-coordinate exponents $e$. Define $B(u)$ by coefficients $u$ followed by their reverse in lexicographic order on $\{0,2\}^4$, $w$ fastest. The following labels agree with the guest.

* 0. $P_0=B(5,2,4,7,4,1,2,2)$ is the U4C center.
* 1. $P_+=P_0+101\sum_e(m_e+m_{D-e})$ uses the six distinct permutations of $(1,1,0,0)$. It attains the invariant column.
* 2. $P_s=B(2,3,5,7,11,13,17,19)$ attains the square column.
* 3. A singular control is $f(x,y)f(z,w)$ with affine $f(a,b)=1+2a^2+2b^2+a^2b^2$, homogenized in each factor. It is singular where the two factors vanish.

All four are invariant. Direct integral evaluations avoid the 16 fixed tuples of each nonidentity element, using respectively endpoints, ratios $\pm1$ and ratios $\pm i$. For smoothness use the U4G test. A projective singular point forces all homogeneous partials to vanish on its four-point orbit. Degree $(6,6,6,6)$ forms evaluate surjectively onto these four fibres. To isolate a point, take a product of three separating linear forms, one vanishing at each other point, and fill out the multidegree without vanishing at the chosen point. Thus evaluation detects every character of the regular representation. If multiples of partials span even one entire character space, such a singular orbit is impossible.

The guest multiplies each first-coordinate partial by odd-total monomials of complementary degree and subtracts the reversal. These 1,500 vectors lie in the 600-dimensional $--$ space. The host uses second-coordinate partials and even multipliers. Ranks for tests 0 through 3 were $(600,600,598,456)$ modulo 103 and $(600,600,600,456)$ modulo 127. The first guest attempt required full rank at 103 and failed on $P_s$. The final guest retains that result and checks $P_s$ again at 127. The host independently recovers both ranks for $P_s$. A nonzero full minor in either field suffices over $\mathbb C$. The deficit at 103 illustrates why one failed modular test cannot prove singularity over $\mathbb C$.

**A special-member control.** For $P_0$ almost all results agree with the square column. In rows 3 and 13 add one to every twist if the negative degrees occupy the first two or the last two positions. In row 11 add one only in $-+$ for these same placements. No other changes occur. For example, flatten the 16 square coefficients across $xy$ versus $zw$ into a $4\times4$ matrix. It has rank three with swap-even left and right null vectors, whereas the other two partitions have rank four. In row 11 restrict the $-4$ source index to odd and the $-2$ source index to even. The first index has values 1 and 3 and must land at 1, and the second has values 0 and 2 and must land at 0. This four-dimensional block is the flattening up to transpose and reordering. Its extra kernel has odd total parity and positive swap. The complete placement check uses rational elimination.

### Replay and evidence

The [C experiment](U4H_Descent.c) uses the U4G guest interface and Jacobian routine, with a new general degree and character calculation. It ran in a fresh offline 256 MiB x86-64 PCP-OS UEFI guest at 1920×1080. The final run exited zero. The emulator was reaped and scratch reclaimed. See [receipt](logs/U4H_Descent.json) and [serial record](logs/U4H_Descent.serial). The guest forms matrix entries from exponent differences and eliminates modulo 103. The [host verifier](verify.py) uses traces for ambient characters, the parity formula, monomial expansion and fraction-free rational ranks of all 1,728 blocks. It also checks the central exception rule, catalogue projections and square histograms.

| Record | Fields after type |
|---|---|
| 0 | Polynomial, then count of zeros and sum of squared evaluations per fixed locus |
| 1 | Polynomial, prime, target size, candidate vectors, rank |
| 2 | Row, four degrees, placements, ambient grades with $-1$ for zero space, four multiplicities on each side, then four generic $(h,h+3)$ pairs |
| 3 | Row, polynomial, twist code 0 through 3, placements, minimum and maximum $h$, sum of $h$, sum of ranks and rolling checksum of degrees, matrix entries and ranks in placement order |
| 4 | Case counts by number of marks with a square obstruction |
| 5 | Sum of minimum pair counts and its frequency |

From the published review folder run `python -IBO -X utf8 verify.py`. The verifier locates `../../catalogue` relative to itself. An explicit `--catalogue DIR` selects a directory containing the two pinned TSVs. In an isolated copy without the catalogue it reports that only the embedded projections are being checked. Both modes passed from a different working directory. All 135 numeric records agreed. The checker rejected 1,601 alterations of numerical fields, status, exit and executable digest with the serial hash and extracted payload recomputed.

## G6 · Scope

This calculation takes U4F realizability as a premise. It counts classical holomorphic cohomology. It does not determine physical masses, the full gauge spectrum or quantum stability. The finite rank checks prove generic attainment with the bounds above. There is no classification of all special loci. The two arithmetic implementations share host infrastructure. The review used the adopted Astra and PCP ACR method, tool-assisted source retrieval, reasoned geometric deductions and executed arithmetic. Core, Mathematics, Science, Quality Assurance and Astra strategy digests matched the cycle pins.
