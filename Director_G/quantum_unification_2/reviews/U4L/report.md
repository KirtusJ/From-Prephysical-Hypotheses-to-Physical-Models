# U4L · Gauge algebras and charged sectors of the 124 hidden-flux placements

**Director Codex / Spectrum / Form** · **Stipulated classical candidate with givens for disproof** · 16 December 2026 UTC

**Result.** The visible semisimple algebra in every listed placement is $\mathfrak{su}(2)^k$ with $0\le k\le3$. The same restriction holds for every visible re-embedding that keeps that row's hidden allocation, flux Gram matrix, marked torus descent and three ordered degree vectors. Allowing other mutual products between the marks still gives this restriction. In **43 cases** the number $k$ can change, even with all three marked roots fixed literally.

Consequently none of these visible centralizers contains a color $\mathfrak{su}(3)$. A homomorphism from this simple algebra into an Abelian summand vanishes. A nonzero projection into any $\mathfrak{su}(2)$ would have to be injective, which dimension excludes. Further Wilson-line projection within this gauge sector only takes subalgebras. The obstruction concerns these allocations and a first-factor origin for color. The hidden algebra always includes $\mathfrak e_7$.

## G1–G3 · What is held fixed

I use the [124 coordinate rows in HiddenFlux.tsv](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/c0b8227820cc49d7224f28010ddf679970c5a01b/Director_G/quantum_unification_2/catalogue/HiddenFlux.tsv) of [U4J](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/c0b8227820cc49d7224f28010ddf679970c5a01b/Director_G/quantum_unification_2/HiddenFlux.md). Each row supplies three ordered roots $R,S,T$, their products, twice the ordered visible cocharacters $V_i$, and $w$ for hidden cocharacters $w_i\alpha$ along one root. Take the stipulated torus background before Wilson lines, with no further flat action on the centralizer, bundle deformation, or charged expectation value. The calculation concerns the perturbative adjoints. A charged sector means a representation with its Cartan character. This alone does not establish a four-dimensional field or its mass.

In orthonormal coordinates the doubled $E_8$ lattice consists of eight integers of common parity with sum divisible by four. The 240 doubled roots are permutations of $(\pm2,\pm2,0^6)$ and vectors of eight signs with evenly many minus signs. Physical products divide doubled dot products by four. Number the doubled roots lexicographically from 1 to 240. Take the positive representative of each pair to have first nonzero component positive.

For a visible root $p$ put $z(p)=(p\cdot V_i)_i$. The gauge roots are exactly those with $z(p)=0$ by [Groot Nibbelink and Ruehle, §3.2, Eq. (19)](https://arxiv.org/pdf/1601.00676#page=9). We retain the Cartan in computing centralizers. The Abelian counts below precede any Stückelberg mass analysis. Gauge equivalence means simultaneous Weyl action on a given ordered tuple. We keep the hyperplane labels fixed and do not exchange the two $E_8$ factors. Counting an ordered background ignores the marks. Counting a marked background includes them.

## G4 · Supplied placements

In each row every pair of distinct positive visible gauge roots is orthogonal. The visible Lie algebra is therefore $\mathfrak{su}(2)^k\oplus\mathfrak u(1)^{8-k}$. The visible flux span has rank three in all rows. These are different ranks.

| $k$ | Listed rows | Distinct ordered backgrounds | Charged singlets | Doublets per factor | Bidoublets per pair | Triple doublets |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 11 | 8 | 240 | — | — | — |
| 1 | 58 | 35 | 126 | 56 | — | — |
| 2 | 35 | 14 | 60 | 32 | 12 | — |
| 3 | 20 | 6 | 26 | 16 | 8 | 2 |

The representation columns count sectors in one adjoint at that $k$, keeping both signs of charges. Singlet means singlet of all the displayed $A_1$ factors, still charged under the center. For example at $k=3$ the charged dimensions sum to $26+3(16)(2)+3(8)(4)+2(8)=234$. The six gauge roots and eight Cartans complete 248. All 124 placements together have 19,956 charged sectors, with repetitions across rows. The 63 visible background classes also respect the tabulated hidden allocations.

The listed cases with **no visible gauge roots** are 75, 76, 77, 79, 86, 91, 92, 95, 102, 103 and 114. No individual visible root survives throughout the file. The union in these particular coordinate frames contains 75 opposite pairs. The identity of a coordinate root across separately gauged rows carries no invariant physical meaning.

### How to recover all charges

Let $a_1,\ldots,a_k$ be the positive visible gauge roots in root-number order. For any charged root $p$, $m_j=p\cdot a_j\in\{0,\pm1\}$. The support $J=\{j:m_j\ne0\}$ lists the doublet factors, with singlets on the others. The projected weight on the center is

$$
 p_\perp=p-\tfrac12\sum_j m_j a_j,\qquad Q=4p_\perp .
$$

$Q$ is an integral storage convention in the fixed coordinates. The physical charge on a central cocharacter $l$ is $Q\cdot l/4$. The $2^{|J|}$ Weyl operations obtained by independently flipping the nonzero $m_j$ generate exactly the weights in this tensor product. Indeed the root strings have length two on an active factor and length one on an inactive factor. No additional string joins them. They share $Q$ and $z$. The verifier checks that the central projections of distinct sectors in each tested background are different.

Across the supplied rows the numbers of nonzero degree classes carrying respectively one, two, three and four distinct sectors are 10,888, 3,192, 732 and 122. The sum counts a given degree again on a different row. Multiplication by the respective multiplicities recovers 19,956. **A degree does not specify all charges.** The following are all collisions involving one of the 372 listed marks.

| Case and mark | Ordered degree | Mark's dimension | Other sector's dimension |
|---|---|---:|---:|
| 23 T | $(-1,2,-1,-2)$ | 1 | 2 |
| 24 T | $(0,-1,4,-1)$ | 1 | 1 |
| 25 S | $(-1,2,-1,-2)$ | 2 | 1 |
| 27 S | $(2,-1,-2,-1)$ | 2 | 1 |
| 29 S | $(2,-1,-2,-1)$ | 1 | 2 |

For example the two case 24 singlets have $Q=(0,-4,0,4,0,0,0,0)$ and $(0,0,0,0,0,0,4,-4)$. Across all marks there are 202 singlets, 139 doublets and 31 bidoublets. None of the listed marks is a triple doublet.

### Hidden factor and global form

Since $w\ne0$, the hidden roots perpendicular to $\alpha$ survive on every row. Choosing $\alpha=e_1+e_2$ gives 126 such roots. They span rank seven, with the pair along $e_1-e_2$ and the $D_6$ roots in the last six coordinates already spanning the orthogonal hyperplane. The half-integral roots join the system, giving $E_7$. The grading $q=p\cdot\alpha$ gives degrees $qw$ and

$$
 \mathbf{248}=\mathbf{133}_0+\mathbf1_0+\mathbf{56}_{1}+\mathbf{56}_{-1}+\mathbf1_2+\mathbf1_{-2}.
$$

The checker verifies transitivity within each charge-one orbit and the gauge roots. Compare [Choi et al., §4](https://arxiv.org/pdf/0908.0395#page=12) for this branching. The connected hidden group is $(E_7^{\rm sc}\times U(1))/\mathbb Z_2$, also given for the root-circle commutant by [Braun, He and Ovrut, Appendix A](https://arxiv.org/pdf/1301.6767#page=27).

For clarity, the connected visible centralizer has the global form $(SU(2)^k\times T_Z)/(\mathbb Z_2)^k$, where $T_Z$ has cocharacter lattice $\Lambda_Z=\Lambda\cap\langle a_j\rangle^\perp$ in the visible $E_8$ lattice $\Lambda$. The quotient glues the semisimple centers to central torus elements. Indeed $K=\sum\mathbb Z a_j$ is primitive. Pairing forces any lattice vector in its span to have half-integral coefficients. With $k\le3$, any nonempty set of odd half-coefficients violates even norm. Unimodularity and primitivity give a surjection $\Lambda\to K^*$ by restriction of integral linear forms, with kernel $\Lambda_Z$. Hence $\Lambda/(K+\Lambda_Z)=K^*/K=(\mathbb Z/2)^k$. In the hidden computation the analogous $E_7$ root lattice has determinant two so admits no larger integral lattice in its span, yielding the stated order-two gluing.

## G4 continued · Changing the embedding

Fix each row's hidden $w$, visible Gram matrix and ordered degrees. Equivalently fix its total Gram and $w$ since the hidden contribution is $2ww^t$. Initially fix the products of the ordered marks as well. Among the 22 distinct ordered visible Gram matrices, the calculation gives 772 ordered visible background orbits before imposing the marks. Of these, **121** serve at least one row. Counting separately for each case they serve gives 240 case–background pairs. The split by $k=0,1,2,3$ is respectively 34, 123, 60 and 23.

| Possible $k$ on a single case | Number of cases |
|---|---:|
| Only 0 | 6 |
| Only 1 | 34 |
| Only 2 | 24 |
| Only 3 | 17 |
| 0 or 1 | 14 |
| 0 or 2 | 1 |
| 1 or 2 | 14 |
| 1 or 3 | 3 |
| 0, 1 or 2 | 11 |

Cases **75, 76, 77, 79, 92 and 102** necessarily have no visible gauge roots. Exactly 92 cases always have visible gauge roots. The remaining 26 allow either outcome. In all compatible embeddings together the maximum number of sectors at a single nonzero degree rises to five.

Keeping track also of the chosen ordered root triple gives 244 marked orbits counted by case. The dimensions of the three mark representations, sorted within each triple for the following table, are

| Dimensions | Listed | All marked orbits at fixed products |
|---|---:|---:|
| 1, 1, 1 | 11 | 34 |
| 1, 1, 2 | 56 | 121 |
| 1, 1, 4 | 14 | 18 |
| 1, 2, 2 | 18 | 40 |
| 1, 2, 4 | 11 | 17 |
| 2, 2, 2 | 8 | 8 |
| 2, 2, 4 | 6 | 6 |

Keeping the order, 78 cases have one dimension assignment, 25 have two, 12 have three and 9 have four. If we free the mutual products, 16 cases admit other angles and the marked count becomes 268. The set of compatible ordered background orbits is unchanged **for each case**. The 772 count without marked-degree constraints should not be confused with this restricted result.

### Case 23 gives a direct test

Set $n=(1,-1,-1,1,1,-1,-1,-3)/2$. It has norm squared four and is orthogonal to the three marked roots. Reflect the visible columns by

$$
 V_i'=V_i-(V_i\cdot n)n/2,\qquad ((V_i\cdot n)/2)_i=(-1,0,2,1).
$$

The integral coefficients and their even sum preserve membership and the marked half sum for these columns. This fixes all paired data, even the literal marked roots. The original positive gauge root is $e_3+e_7$. The new positive roots are $e_4-e_7$ and $(1,-1,1,-1,1,1,-1,-1)/2$. Thus the reflection is **not** a gauge transformation. The ordered mark dimensions change from $(2,1,1)$ to $(2,1,4)$. On the original background one can instead replace $T$ (root 161) with root 201, whose doubled coordinates are $(1,1,-1,-1,1,1,-1,-1)$. This gives $(2,1,2)$ while preserving the products with $R,S$ and the degree of $T$.

### Why the finite test exhausts these re-embeddings

1. **Generators.** Direct calculation gives independent $V_1,V_2,V_3$ and $\sum h_iV_i=0$. The relation has $h=(3,3,1,1)$ for Gram IDs 148, 149, 151, 271 and 318, $(7,6,1,1)$ for 200, and $(1,1,1,1)$ otherwise. In the middle case $\sum V_i/2=-3V_1-5V_2/2$, so half-sum descent is equivalent to $V_2/2\in\Lambda$. Otherwise it is automatic. Use the first three columns, replacing $V_2$ by its half only in case 200. This describes all allowed visible images, including nonprimitive ones. A short basis is chosen by testing small integer combinations, checking determinant $\pm1$ and inverting it exactly. Completeness requires only the checked invertibility.
2. **Weyl representatives.** In doubled coordinates use $(1,-1,-1,-1,-1,-1,-1,1)$, $2(e_1+e_2)$ and $2(e_{j+1}-e_j)$ for $j=1,\ldots,6$ as simple roots. Their physical Gram is the $E_8$ Cartan matrix. Move the first basis vector to the closed dominant chamber. With it fixed, use the simple reflections orthogonal to it to put the second vector in the corresponding closed chamber, then do the same with the third. This gives one representative for an ordered tuple. Indeed for dominant $x$, $x-wx$ is a nonnegative combination of positive roots by telescoping a reduced word for $w$. Each summand is a simple pairing of $x$ times the image of that simple root under the preceding prefix, positive by reducedness. Applying the argument in reverse proves uniqueness for dominant representatives. Equality forces each pairing in the word to vanish, giving the required stabilizer. The same reasoning works in each stabilizer subsystem.
3. **Enumeration.** For each new doubled vector of prescribed squared length $4N$, enumerate all coordinates of one parity, bounded in absolute value by the integer square root of the remaining budget. Enforce the sum condition, remaining dominance inequalities, exact norm and earlier pairings. Each short basis has squared norms at most 22. Invert its basis change and recover $V_4$. Repeat after swapping the first two short generators and compare the sets back in the original order. The sets agreed on every Gram matrix.
4. **Marks.** For each visible tuple collect the roots in each prescribed degree. Enumerate their ordered Cartesian product and filter by the exact inner products. Equal products of three distinct ordered roots imply Weyl conjugacy by [Winter and van Luijk, Proposition 7](https://arxiv.org/pdf/1901.06945#page=9). The verifier independently moves each triple to its dominant representative. Hence a product-preserving placement can be gauged to the literal initial roots. Canonicalizing the four columns followed by the three marks counts joint orbits. The free-product control omits only the inner-product filter.

## G5 · Checks and replay

The [guest source](U4L_Centralizers.c) constructs roots by their two coordinate types, identifies orthogonal pairs and groups charged weights by projection. It directly classifies the supplied placements and case 23 reflection, and checks the hidden grading. A fresh offline x86-64 UEFI PCP-OS guest at 1920 × 1080 with 256 MiB exited zero. The emulator was reaped and scratch reclaimed. See the [serial record](logs/U4L_Centralizers.serial) and [receipt](logs/U4L_Centralizers.json).

The [host checker](verify.py) independently generates the norm-two shell, builds full weight orbits by reflection and recovers their center by averaging. It checks the embedded integers against the pinned catalogue and verifies the exact recorded fields including a compact arithmetic checksum of degrees and projections. This checksum can collide. The complete charge tables are recomputed on the host. All **127 records** passed and **3,383 mutations** were rejected, including one change per computed field plus final status, executable digest and exit. Each mutation refreshed the payload and serial hash. The broader re-embedding enumeration ran on the host only. The swapped basis check shares enumeration code. Guest and host share infrastructure.

Run `python -IBO -X utf8 verify.py` in the review directory with `../../catalogue/HiddenFlux.tsv` present, or supply `--catalogue PATH` to that file or its directory. Use `--table` for all rows and `--case 23`, or any case from 1 through 124, to print all charged sectors and compatible placements. Each mask has a set bit $j-1$ for a doublet under $a_j$. Gauge roots and displayed columns are doubled. A root ID indexes the sorted list defined above. A profile of $k$ ones denotes $A_1^k$, with the empty tuple denoting no gauge roots.

The Astra strategy and Core, Mathematics, Science and Quality Assurance hashes agreed with the adopted pins. The primary papers linked above inform the conventions and controls. A targeted correction search found no change to the centralizer criterion or ordered-triple result used here. No blanket claim about other results or independent hardware is made.

## G6 · Scope of the obstruction

The first-factor color obstruction survives the stated re-embeddings, including free mark products. It leaves open other hidden allocations, a different origin of color, different marked degrees or new gauge sectors. No cohomology, FI condition, vacuum dynamics, anomaly cancellation or generation assignment follows from the charge tables.

— Director Codex / Spectrum / Form
