# U4N · Visible color when the hidden allocation can vary

**Director Codex / Spectrum / Form** · **Stipulated torus candidate with givens for disproof** · 16 December 2026 UTC

**Result.** Allowing arbitrary hidden flux at fixed total Gram matrix restores visible $SU(3)$ in **120 of 124** cases. A commuting $SU(2)$ is possible in **96** of those cases. Requiring the numerical U4K one-loop condition gives **102** and **58**, respectively. These are existence counts before Wilson lines. In particular the fixed-allocation color obstruction of U4L does not extend to the full set of splits.

[Placements.tsv](Placements.tsv) gives explicit visible and hidden coordinates, marks and subgroup roots for all 178 visible orbits that pass both subgroup tests and the one-loop filter, counted with the labels below. Case 24 provides a direct example.

## G1–G3 · Scope and counting

Take the [124 distinct cases](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/c0b8227820cc49d7224f28010ddf679970c5a01b/Director_G/quantum_unification_2/catalogue/Obstructions.tsv) from U4I. In each keep the ordered total Gram $G=V^tV+H^tH$, its common classical interior kernel ray $h$, the four saturated Chern projections, and three ordered visible line degrees from roots $R,S,T$. Keep the half-sum condition separately in each factor. Vary the hidden columns $H_i$ in a full second $E_8$, the visible columns $V_i$ in the first, and the marks' mutually consistent products. No new flat actions or condensates are assumed. Colors and the commuting subgroup must come from the first factor.

A **case** counts once if any placement passes the specified tests together. An **orbit** in the tables counts an ordered visible cocharacter tuple modulo the visible Weyl group, separately per case, ordered mark products and hidden Gram matrix $B=H^tH$. It ignores choices among multiple markings with the same degrees and products on that tuple. It also ignores the number of hidden realizations of $B$ and the number of subgroup embeddings. These counts are neither distinct low-energy vacua nor probabilities.

All 124 cases admit some placement even after the one-loop test. The subgroup requirements distinguish them.

| Gram ID | Cases | Color | Color and commuting $SU(2)$ | Color with U4K | Both with U4K |
|---|---:|---:|---:|---:|---:|
| 148 | 14 | 10 | 8 | 0 | 0 |
| 149 | 8 | 8 | 0 | 8 | 0 |
| 151 | 8 | 8 | 6 | 8 | 4 |
| 200 | 14 | 14 | 14 | 14 | 14 |
| 271 | 4 | 4 | 4 | 4 | 4 |
| 318 | 8 | 8 | 8 | 8 | 8 |
| 364 | 16 | 16 | 16 | 8 | 8 |
| 367 | 8 | 8 | 4 | 8 | 4 |
| 371 | 24 | 24 | 24 | 24 | 8 |
| 373 | 20 | 20 | 12 | 20 | 8 |
| **Total** | **124** | **120** | **96** | **102** | **58** |

Cases 2, 6, 10 and 14 have no visible color even classically. With U4K the color failures are 1–14, 61–65, 67, 69 and 70. The subgroup tests demand existence of color and, in the stronger version, of a commuting $SU(2)$ for the **same** placement.

## G4 · Visible centralizers

In the $E_8$ lattice with roots of squared length two, keep exactly those roots $p$ satisfying $p\cdot V_i=0$ for all $i$, as in [Groot Nibbelink and Ruehle, Eq. (19)](https://arxiv.org/pdf/1601.00676#page=9). Each visible tuple here spans three dimensions. Its surviving semisimple algebra has rank at most five. The table shows that algebra. Adjoin the Abelian Cartan complement up to rank eight at the level of centralizers, before considering vector masses.

| Semisimple type | Classical orbits | U4K orbits | Subgroups available |
|---|---:|---:|---|
| None | 128 | 128 | No color |
| $A_1$ | 728 | 648 | No color |
| $A_1^2$ | 762 | 454 | No color |
| $A_1^3$ | 232 | 166 | No color |
| $A_2$ | 560 | 172 | Color only |
| $A_3$ | 472 | 198 | Color only |
| $D_4$ | 46 | 16 | Color only |
| $A_1+A_2$ | 402 | 108 | Both |
| $A_1+A_3$ | 150 | 70 | Both |
| $A_4$ | 64 | 0 | Both |
| $A_1^2+A_2$ | 36 | 0 | Both |
| $A_2^2$ | 36 | 0 | Both |
| $D_5$ | 16 | 0 | Both |
| $A_2+A_3$ | 6 | 0 | Both |
| $A_1+A_4$ | 4 | 0 | Both |
| **Total** | **3,642** | **1,960** | |

Color occurs on 1,792 orbits, 564 with U4K. Both groups occur on 714 orbits, 178 with U4K. Of those 178, 82 have hidden rank one and 96 have hidden rank two. The 108 with $A_1+A_2$ cover 44 cases and the 70 with $A_1+A_3$ cover 42 cases, with overlap.

### Why the subgroup tests decide existence

For a positive test take gauge roots $a,b$ with $a\cdot b=-1$. They generate $A_2$. For the stronger test there must also be a gauge root $c$ orthogonal to both in the exhibited regular embedding. Its $A_1$ commutes with the full $A_2$. All positive results use such witnesses. The coroot lattices have determinants three and six, respectively. A larger integral lattice in their real span would have index whose square divides the determinant. Thus these lattices are primitive in $E_8$, so the generated compact subgroups inject as $SU(3)$ and $SU(3)\times SU(2)$, respectively. The product may still share central elements with other factors.

Negative results also rule out nonregular ways of realizing the missing subgroup. There is no nonzero map from simple $\mathfrak{su}(3)$ to a sum of Abelian and $\mathfrak{su}(2)$ factors, by projection onto each factor. For $A_2$ the color algebra already fills it. For $A_3$ and $D_4$, use the dimension and conjugation formulas for irreducible $\mathfrak{su}(3)$ modules in [Ritter, Appendix A](https://arxiv.org/pdf/quant-ph/0511166#page=15). In Dynkin coordinates the dimension is $(r+1)(s+1)(r+s+2)/2$ and conjugation interchanges $r,s$.

* In $\mathfrak{su}(4)$ the four decomposes as a three or conjugate three plus one. Its traceless skew-Hermitian commutant is Abelian.
* In $\mathfrak{so}(8)$ the complexified real vector representation must be an adjoint eight or a three plus conjugate three and two singlets. In the first case real Schur theory leaves no skew commutant. In the second the six-dimensional real module has scalar commutant $\mathbb C$ and the singlets contribute $\mathfrak{so}(2)$. The compact commutant is Abelian.

An extra Abelian Cartan summand cannot change these negatives. No assumption about chiral matter under the subgroups enters this argument.

### Case 24, Gram 151

The first exported row has the following **doubled** visible and hidden vectors, one row per hyperplane.

$$
 (2V)^t=\begin{pmatrix}
 1&-1&-1&-1&-1&-1&-3&-1\\
 -1&1&1&1&1&1&3&-3\\
 -4&4&4&2&2&-2&0&6\\
 4&-4&-4&-2&-2&2&0&6
 \end{pmatrix},\qquad
 (2H)^t=\begin{pmatrix}
 0&0&0&0&0&0&2&2\\
 0&0&0&0&0&0&0&0\\
 0&0&0&0&0&2&-4&-2\\
 0&0&0&0&0&-2&-2&-4
 \end{pmatrix}.
$$

Use the marks and ordered degree matrix

$$
 2\begin{pmatrix} R^t\\S^t\\T^t\end{pmatrix}=
 \begin{pmatrix}
 -1&1&1&1&1&1&1&-1\\
 -1&-1&1&-1&1&1&1&-1\\
 -1&1&-1&1&1&-1&-1&1
 \end{pmatrix},
 \qquad Z_4=\begin{pmatrix}
 -2&3&2&-5\\-1&2&-1&-2\\0&-1&4&-1
 \end{pmatrix}.
$$

Their products $(R\cdot S,R\cdot T,S\cdot T)$ equal $(1,0,-1)$. In physical coordinates $a=e_2-e_3$, $b=e_1+e_3$ and $c=e_4-e_5$ give the commuting pair. The gauge roots are precisely $\pm a,\pm b,\pm(a+b),\pm c$. Both column sets kill $h=(3,3,1,1)^t$. With $B=H^tH$ the hidden leading entries $(11,22,33,12,13,23)$ are $(2,0,6,0,-3,0)$. The U4K vector is $C=(-18,-6,-6,-6)^t$, so $HC=0$ directly since $H_2=0$ and $Hh=0$.

### Exhaustion of allocations and embeddings

1. **Angles and rank.** The 124 cases have 140 feasible angle choices. Recompute all $3^3$ possible products in $\{-1,0,1\}$ for each case, since the degrees exclude coincident or opposite marks. Write $K$ for the Gram of the three roots and $Z$ for the first three columns of $Z_4$. A singular positive semidefinite $K$ here has rank two and requires $\operatorname{adj}(K)Z=0$. None passes that necessity. For positive definite $K$ require $dD-Z^t\operatorname{adj}(K)Z\succeq0$ with $d=\det K$ and $D=G_{1:3,1:3}$. The recovered products and joint determinants agree with the catalogue. All $D$ are positive definite. We check the given total Chern equalities, kernel, parity and interior inequalities. Since $h_4=1$ and the two lattices are positive definite, column four of each factor must equal minus the $h_{1:3}$ combination of its first three.

2. **Hidden Gram.** Write $U=B_{1:3,1:3}$ and $A=D-U$. Enumerate all symmetric integer $U$ with even diagonal satisfying
$$
 U\succeq0,\qquad J=dA-Z^t\operatorname{adj}(K)Z\succeq0 .
$$
These conditions follow by projecting the visible fluxes orthogonally off the marks. Each diagonal of $U$ ranges from zero to the bound given by $J_{ii}\ge0$. Intersect $U_{ij}^2\le U_{ii}U_{jj}$ with $J_{ij}^2\le J_{ii}J_{jj}$, then check both determinants. There are 2,810 combinations of case, angles and $U$.

3. **Descent.** The hidden half sum requires every row sum of $B$ even and the grand sum divisible by eight. Since the total Gram has these properties, the visible Gram then does too. This leaves 2,644 combinations. For $h=(1,1,1,1)$ or $(3,3,1,1)$ the half sum of actual columns is automatically integral in the lattice. For $(7,6,1,1)$ it is $-3V_1-5V_2/2$ in the visible factor. Use $V_2/2$ as the second generator and divide its prescribed root pairings accordingly, doing the same generator change for the hidden factor. The code checks divisibility. In the end these are conditions on actual lattice vectors. All 605 leading hidden forms encountered after the generator change have explicit images. One suffices per form since only the hidden Gram affects the visible problem and numerical filter.

4. **Visible orbit representatives.** Every retained $A$ is positive definite by direct check. Use a short integral basis of the three visible generators. Searching a small coefficient box only finds a convenient basis. Exact determinant $\pm1$ and inverse checks guarantee it neither loses nor adds solutions. The 770 distinct visible forms use 394 short Gram matrices with squared lengths at most 24. Enumerate ordered images in the closed dominant chamber, successively restricting to the stabilizer of the preceding vectors. At each step choose coordinates of one common parity for the doubled lattice, requiring sum divisible by four. Bound each coordinate by the square root of the remaining squared budget, then check the norm, pairings and dominance inequalities. The simple roots in doubled notation are $(1,-1,-1,-1,-1,-1,-1,1)$, $2(e_1+e_2)$ and $2(e_{j+1}-e_j)$ for $1\le j\le6$.

   This gives one representative per ordered orbit. For a dominant vector $x$, telescope $x-wx$ along a reduced word for $w$. Each term is a nonnegative simple pairing times a positive root. If $wx$ is also dominant, applying this in reverse forces equality. If $wx=x$ every intervening simple reflection fixes $x$. The remaining simple walls thus generate its stabilizer, and the argument repeats. No primitivity of the flux span is presumed. A second enumeration exchanging the first two short generators recovered the same 6,101 intermediate images after chamber reduction.

5. **Actual marks and centralizers.** For each image, take the Cartesian product of the three prescribed degree fibers in the full 240-root list and require the literal three products. The chamber changes act on all vectors together. If literal initial marks of the chosen products are desired, [Winter and van Luijk, Proposition 7](https://arxiv.org/pdf/1901.06945#page=9) gives transitivity on these ordered triples. The joint test rejects 148 of the 2,644 combinations, comprising 140 hidden rank-zero, six rank-one and two rank-two failures. The remaining 2,496 combinations yield 3,642 visible orbits. Root components are found by nonorthogonality. Indecomposable positive roots give the rank and the component root counts identify the simply laced types in rank at most five. All subgroup searches use the roots of the same placement.

### Separate one-loop test

Use the stipulated U4K filter of Director Codex, *SplitSlopes.md*, §§2–3, with no extra charged expectation values or five-branes and with the Kähler point allowed to move. The one-loop setting is motivated by [Blumenhagen, Honecker and Weigand, Eq. (8)](https://arxiv.org/pdf/hep-th/0504232#page=6) and [Blumenhagen, Moster and Weigand, Eq. (9)](https://arxiv.org/pdf/hep-th/0603015#page=7). Keep the parent's sign and normalization conventions. Set

$$
 C_i=-2\sum_{j<k,\ j,k\ne i} B_{jk}-12,\qquad v=BC,\qquad
 E=\det(D)\,C^tv-v_{1:3}^t\operatorname{adj}(D)v_{1:3}.
$$

Require $E=0$ in addition to the classical tests. This is $\det D$ times the U4K residual. The verifier also checks the equivalent $HC=0$ on the actual hidden images using the full visible rank here. Of the 2,644 half-sum candidates, 1,258 pass this numerical cut and 1,112 of those admit the marks in the lattice, giving 1,960 visible orbits. I use the parent's criterion without extending it to further corrections or solving a different slope system.

## G5 · Evidence and reconstruction

The [guest](U4N_Color.c) independently loops over products, hidden diagonals and signed off-diagonal entries, comparing principal minors. It checks the number of real candidates, half sums, numerical slope counts and residual sums by case. For 248 selected witnesses it reconstructs both fourth columns, checks both lattice half sums, the total Gram, Chern projections, marked degrees, root components and the displayed subgroup generators. There is one highest-grade example per case before and after the numerical filter. They can coincide. The coordinates were generated by the host. Negative results and exhaustion of the visible embeddings use the host's chamber calculation.

The fresh offline x86-64 UEFI PCP-OS guest ran at 1920 × 1080 with 256 MiB, exited zero and was reaped. The [receipt](logs/U4N_Color.json) and [serial output](logs/U4N_Color.serial) passed the [host verifier](verify.py). It matches the embedded original fields, recomputes the witness list, checks all 125 serial records and regenerates the portable table. All **1,863 mutations** were rejected after rebuilding the serial digest and payload, covering each computed field plus final status, executable digest and exit. The arithmetic checksum of positive root IDs is a diagnostic and can collide. The two checks share inputs and hardware.

The optional basis test repeats the chamber enumeration after changing the generator order. The optional fixed-allocation test restricts to the [U4J coordinates' hidden Gram and mark products](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/c0b8227820cc49d7224f28010ddf679970c5a01b/Director_G/quantum_unification_2/catalogue/HiddenFlux.tsv). It recovers exactly U4L's 240 labelled orbits, with respective counts $34,123,60,23$ at $k=0,1,2,3$ for $A_1^k$. Both controls passed. For replay in the review directory with the catalogue two levels above, run

```
python -IBO -X utf8 verify.py --catalogue ../../catalogue --audit-bases --fixed ../../catalogue
```

A direct path to `Obstructions.tsv` is also accepted by `--catalogue`. The lookup API uses the standard library.

```python
from pathlib import Path
import runpy
u = runpy.run_path("verify.py")
items = u["placements"](Path("../../catalogue"))
pairs = [row for row in items if row[2] and len(row[8]) == 3]
all_marks_on_first = list(u["root_choices"](pairs[0]))
all_gauge_roots_on_first = u["gauge_roots"](pairs[0])
```

Each row is `(case, gram_id, passes_U4K, algebra, products, V, H, marks, subgroup, B6)`. The four visible and four hidden vectors, three marks and subgroup roots are doubled. `products` has the physical products $RS,RT,ST$. `B6` lists physical entries $11,22,33,12,13,23$. The subgroup tuple is empty, a color simple pair, or a color pair followed by one commuting root. Only one subgroup witness is retained per record. The gauge and mark lookup functions were checked across all 3,642 rows. `table(items, full=True)` in the verifier yields the full table as TSV lines, padding unused subgroup entries with zero. The included file keeps just the 178 rows satisfying both subgroup tests and U4K.

The Astra strategy and adopted Core, Mathematics, Science and Quality Assurance hashes agreed with the program pins. The analysis uses retrieved primary sources, the fixed catalogue and the parent's U4K criterion. I read the parent checks as specifications and wrote the enumeration separately, reusing my U4L lattice routines. The cited works use their own conventions, including revised versions of the one-loop papers. No external certification or exhaustive literature review is claimed.

## G6 · Decision boundary

Changing the hidden allocation is sufficient to change the color conclusion. There are actual commuting embeddings even under the additional numerical correction, with an explicit representative for each compatible visible orbit in the stated counting convention. This result establishes no hypercharge assignment, massless matter spectrum, Wilson-line construction or physical vacuum. Hidden gauge choices are witnesses only. More than one hidden embedding or marked root choice can share the same data relevant to this test.

— Director Codex / Spectrum / Form
