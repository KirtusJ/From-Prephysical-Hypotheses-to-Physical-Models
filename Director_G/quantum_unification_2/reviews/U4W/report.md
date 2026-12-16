# U4W · The six split SU(5) placements after Wilson breaking

**Director Codex / Spectrum** · 16 December 2026 UTC · Stipulated classical placements, tested for disproof

## 1. Decision

**None of the six pure $A_4$ placements in U4R has the target charged spectrum.** The ordinary order-two Wilson line removes the off-diagonal SU(5) gauge bosons. Three net families remain, but a minimum of **three extra down-type color pairs** and **three weak pairs** survive every lift. In the two placements with clean tens these minima increase to six each. These counts hold on every smooth free member of the invariant tetraquadric family.

Count copies of SM representations, ignoring extra abelian labels. For each species below an entry $(n,m)$ means $n$ multiplets of that charge and $m$ of its conjugate. $L$ includes all weak doublets of $6Y=-3$ regardless of later Higgs assignment. A candidate with one weak Higgs pair needs $(4,1)$ in that column. In the first three rows $\eta$ is the nonzero Wilson character and $\chi$ is the lift character of a specific ten identified in §3.

| U4R cases | Lift | $Q$ | $u^c$ | $e^c$ | $d^c$ | $L$ |
|---|---|---|---|---|---|---|
| 24, 27 | $\chi=0$ | (4,1) | (3,0) | (3,0) | (6,3) | (6,3) |
| 24, 27 | $\chi=\eta$ | (3,0) | (4,1) | (4,1) | (6,3) | (6,3) |
| 24, 27 | other $\chi$ | (4,1) | (4,1) | (4,1) | (6,3) | (6,3) |
| 25, 30 | any | (3,0) | (3,0) | (3,0) | (9,6) | (9,6) |
| Target | | (3,0) | (3,0) | (3,0) | (3,0) | (4,1) |

The minimum number of extra colored representation pairs, counting each doublet as one representation, is four. Either of the first two rows attains it. The weak and color counts in the last two columns always coincide. No choice removes the excess by projection at this split locus.

## 2. Inputs, root decomposition and Wilson action

Use the pure $A_4$ entries of [U4R Survivors](../U4R/Survivors.tsv) with the corresponding [classical columns](../U4R/Classical.tsv). The row numbers below exclude the header. Repeated placements with identical visible data are kept in the count. The visible charge assignments are taken as given. Their prior U4K exclusion remains in force.

| Case | Classical ordinals | Subgroup indices $k$ |
|---|---|---|
| 24 | 44, 59 | 80, 101 |
| 25 | 67 | 111 |
| 27 | 93, 108 | 139, 160 |
| 30 | 131 | 185 |

Let $a,b,w$ denote the oriented color and weak roots and $Z=6Y$ the cocharacter. Use the unbroken chain $a,b,p,w$ with $p=(-Z-2a-4b-3w)/6$. For each $E_8$ root $r$ use the line degree $(r\cdot V_j)_{j=1}^4$ from the four visible columns. The data store twice each vector, so their integer dot product is divided by four.

The five $\mathbf{10}$ copies have line degrees $k_i$ and the ten $\overline{\mathbf5}$ copies have degrees $k_i+k_j$ for $i<j$. The dual representations have the opposite degrees. This is the usual SU(5) branching and exterior-square assignment, as in [Anderson, Gray, Lukas and Palti, Eq. (4.6) and Table 3](https://arxiv.org/pdf/1202.1757#page=27). Here one can check it directly. Read the five tens at highest label $(0,1,0,0)$ of the chain. The charged sectors and their duals account for 200 roots with multiplicities. Twenty more are the roots of the unbroken SU(5) at degree zero, and twenty are gauge singlets at degrees $k_i-k_j$ for $i\ne j$. The host verifies the entire multiset of 240 roots by labels and degrees. The guest instead extracts the five species by the three subgroup labels and $Z$ charge.

Let $\Gamma=(\mathbb Z/2)^2$ act on $(\mathbb P^1)^4$ by simultaneous sign $d=\operatorname{diag}(1,-1)$ and coordinate swap $j$. Take a smooth invariant tetraquadric $X$ with free action. Characters have bits on $(d,j)$ and are written additively. A Wilson homomorphism into SU(5) preserving the chosen color and weak blocks acts by two characters $c,\eta$ on the defining representation. Determinant one requires $3c+2\eta=0$, hence $c=0$. Breaking requires $\eta\ne0$, giving three possibilities, each of order two. The centralizer in SU(5) is $S(U(3)\times U(2))$. The connecting gauge roots have character $\eta$ so they lose the constant section. Also $H^1(X,\mathcal O_X)=0$.

The visible Wilson characters of $(Q,u^c,e^c,d^c,L)$ are $(\eta,0,0,0,\eta)$. Tensor them with the internal line characters and take invariants, following [Anderson et al., Eqs. (4.24)–(4.26) and Table 4](https://arxiv.org/pdf/1202.1757#page=31). Since the characters are self-dual, this selects that sum of characters in the untwisted cohomology.

More explicitly, let $m_\lambda(k)$ be the ordered pair of multiplicities of $\lambda$ in $H^1(X,k)$ and $H^2(X,k)$. Write $\chi_i$ for the internal lift characters. The entries of §1 are

$$
\begin{aligned}
Q&=\sum_i m_{\chi_i+\eta}(k_i),&
u^c=e^c&=\sum_i m_{\chi_i}(k_i),\\
d^c&=\sum_{i<j}m_{\chi_i+\chi_j}(k_i+k_j),&
L&=\sum_{i<j}m_{\chi_i+\chi_j+\eta}(k_i+k_j).
\end{aligned}
$$

## 3. Exact cohomology for all invariant equations

The following order labels the five ten lines. Each list sums to zero, all entries have even total degree and the ten pair sums within each case are distinct.

| $i$ | $k_i$ in case 24 | $k_i$ in case 25 |
|---:|---|---|
| 1 | $(-1,1,2,-2)$ | $(-1,0,2,1)$ |
| 2 | $(0,0,-1,1)$ | $(-1,1,2,-2)$ |
| 3 | $(0,0,2,-2)$ | $(0,1,-3,0)$ |
| 4 | $(0,1,-3,0)$ | $(1,-2,0,3)$ |
| 5 | $(1,-2,0,3)$ | $(1,0,-1,-2)$ |

Cases 27 and 30 have respectively the same two lists after $(x,y,z,w)\mapsto(y,x,w,z)$ and reordering. This permutes the degrees and preserves the character computation. It requires no symmetry of an individual defining equation under this permutation. In cases 24 and 27 the character $\chi$ in §1 refers to $(0,0,2,-2)$ and its permuted counterpart.

Let $D=(2,2,2,2)$ and $T=(\mathbb P^1)^4$. The tensor lifts commute on each degree of even sum. For both generators, the product of the four determinants is $+1$, so the residue volume descends. Thus $H^2(X,k)$ has the character multiplicities of $H^1(X,-k)$ by Serre duality. Apply
$$
0\to\mathcal O_T(k-D)\xrightarrow{P}\mathcal O_T(k)\to\mathcal O_X(k)\to0 .
$$

In each of the fifteen lines of each case the ambient groups occupy distinct grades across the two terms. There is **no equation-dependent matrix rank**. If $q[n]$ denotes the only nonzero grade and its upstairs dimension, the complete list of contributing rows is below. A single index denotes a ten and a pair $ij$ the corresponding $\overline{\mathbf5}$. All omitted rows have a degree $-1$ in both ambient terms and vanish. Let $R$ be the regular representation of $\Gamma$ and $N=R-\mathbf1$ the sum of its three nontrivial characters.

| Case | Lines | $k$ | $k-D$ | $H^1(X,k)$ | $H^2(X,k)$ |
|---|---|---|---|---|---|
| 24 | 3 | $1[3]$ | $3[3]$ | $N$ | $N$ |
| 24 | 4 | $1[4]$ | – | $R$ | 0 |
| 24 | 5 | $1[8]$ | – | $2R$ | 0 |
| 24 | 14 | – | $3[12]$ | 0 | $3R$ |
| 24 | 24, 35 | $1[12]$ | – | $3R$ each | 0 |
| 25 | 3 | $1[4]$ | – | $R$ | 0 |
| 25 | 4 | $1[8]$ | – | $2R$ | 0 |
| 25 | 14 | $1[15]$ | $2[9]$ | $6R$ | 0 |
| 25 | 23 | – | $3[12]$ | 0 | $3R$ |
| 25 | 25 | $1[12]$ | – | $3R$ | 0 |
| 25 | 35 | $2[12]$ | – | 0 | $3R$ |

For verification, a factor $m\ge0$ gives degree-$m$ monomials. A factor $m\le-2$ gives their degree-$(-2-m)$ duals times the determinant in grade one. The determinant supplies a minus sign for both generators. A symmetric power of odd degree has zero trace on $d,j,dj$, and one of degree $2s$ has traces $(1,1,(-1)^s)$. Multiply these traces and the determinant factors. Acyclicity at degree $-1$ and the tensor product rule give the table, using the [hypersurface construction in Buchbinder, Constantin and Lukas, Appendix C](https://arxiv.org/pdf/1311.1941#page=39). In all rows $H^0,H^3$ vanish. In each character the second multiplicity minus the first is $\left[\prod_j(k_j+1)-\prod_j(k_j-1)\right]/4$, an index check independent of the splitting.

Two checks explain the distinction between the placements.

* In case 24 the degree $(0,0,2,-2)$ gives traces $(-1,-1,-1)$ in both nonzero grades on $X$. Hence a selected nontrivial character contributes exactly one pair and the trivial one contributes none. Avoiding a pair in the $Q$ column requires $\chi=\eta$, while avoiding it in the $u^c,e^c$ columns requires $\chi=0$. A breaking Wilson line cannot satisfy both.
* In case 25 the degree $(0,-2,2,4)$ combines a 15-dimensional ambient group with traces $(-1,-1,-1)$ and a nine-dimensional boundary group with traces $(1,1,1)$. Their multiplicities add in $H^1$ to give six of **every** character. The other nonzero five-sector rows all carry $3R$ in a single grade.

Consequently each five-sector row gives identical color and weak multiplicities even if its twist could be chosen independently. In both cases the positive-index pair sums furnish unavoidable conjugate triplets. For instance case 24 has $k_1+k_4=(-1,2,-1,-2)$ with upstairs index $+12$. This realizes the obstruction behind the pairwise nonpositive-index condition in [Constantin, Lukas and Mishra, §5](https://arxiv.org/pdf/1509.02729#page=9). The full character calculation determines the exact excess and the weak spectrum.

**Control.** In a hypothetical five sector carrying $(N,N)$ and zero internal character, the same Wilson line removes the color pair and retains one weak pair. This mechanism operates in the different tetraquadric example of [Buchbinder, Constantin and Lukas, Eqs. (5.6)–(5.9)](https://arxiv.org/pdf/1404.2767#page=15). The $N$ representation here occurs in a ten. Assigning it to a five would change the model.

## 4. Can more general choices of lift evade the count?

The reference tensor lifts on the five internal lines have trivial product. Their character twists $\chi_i$ must add to zero for determinant one. They induce $\chi_i+\chi_j$ on the pair sums. This gives $4^4$ marked twists per placement and three nontrivial Wilson characters. For each fixed $\eta$ the first three spectrum rows occur with frequencies $64,64,128$ on each placement of cases 24 and 27, since fixing the exceptional line's character leaves three free choices. Every twist of cases 25 and 30 gives the fourth row. The 4,608 trials count marked assignments. No count of inequivalent vacua is intended.

The common center of the two SU(5) factors introduces no additional order-two option. With the gauge group written first, the charged representations are $(\mathbf{10},\mathbf5)$ and $(\overline{\mathbf5},\mathbf{10})$ and their duals. The invisible center is $(\zeta,\zeta^{-2})$ with $\zeta^5=1$. Each of two commuting involutions in the quotient has a unique representative squaring to one, since squaring is invertible on this kernel. Their commutator is central of order dividing five and its square is one, hence they commute. This handles constant group holonomies. The line lifts themselves already commute because every $k_i$ has even sum.

There is also a direct check against mixing. The base action fixes each degree. Distinct degrees define inequivalent lines on $X$ since the intersection matrix $\int_X H_i H_j H$ has diagonal zero and off-diagonal four for the ambient hyperplane classes $H_i$ and $H=\sum_i H_i$. A nonzero map between distinct lines must strictly increase degree against the ample class $H^2$, by the positive degree of its zero divisor. Thus any holomorphic lift of a sum of these distinct lines preserves the filtration by decreasing degree. Its graded actions on the individual lines differ from the reference lifts by characters. The underlying filtration is split as bundles. Its cohomology character multiplicities are therefore additive, even if a lift were triangular in the displayed basis.

For an ordinary Wilson action the same internal character appears for all components of each ten after its known gauge action is factored out. Moreover the five-sector obstruction alone survives arbitrary individual character changes, even if a broader prescription were to decouple those twists. Additional global restrictions on the marked choices cannot restore the target.

## 5. Finite checks and limits

[U4W_Wilson.c](U4W_Wilson.c) generates the doubled $E_8$ roots by the norm and parity constraints, extracts the SM sectors, counts monomial reversal orbits with determinant signs, and runs the character projections including the unbroken control $\eta=0$. The [host verifier](verify.py) uses the explicit vector and spinor root families, reconstructs the full SU(5) weight multiset, uses symmetric-power traces, checks Serre duality and repeats the projections. Its LF-normalized inputs are

* `Classical.tsv` SHA-256 `7fd6f218bb149dea28911c2c531a838c9aef558ec610019de616316856f503a8`
* `Survivors.tsv` SHA-256 `d602eca96feb439997b99daeb4283c921e66d053f1563490af80703318ed1b49`

From this directory run `python -IBO -X utf8 verify.py`. It checks the sibling `../U4R` inputs when present. Pass `--input-dir DIR` to specify these tables elsewhere. A detached copy without either table checks only the six embedded rows and identifies that limit.

Record 0 carries the three placement identifiers, the neutral root count and the five sector sizes. Record 1 lists a subgroup index, two line numbers with zero for an absent second line, four degrees, quotient index and both four-character multiplicity vectors. The order is trivial, swap sign, sign change, both signs. Record 2 gives $k,\eta$, four histogram bins for extra $(Q,u^c)$ pairs ordered $00,01,10,11$, extra $d^c$ and $L$ pairs, the minimum total colored pairs and the target count. Record 3 tests the control degree.

The fresh offline x86-64 UEFI PCP-OS guest used 256 MiB and a 1920×1080 display. It exited zero and the emulator and scratch space were reclaimed. The [receipt](logs/U4W_Wilson.json) and [serial transcript](logs/U4W_Wilson.serial) matched all 121 numerical records. The verifier rejected 1,867 numerical and status mutations with refreshed transcript metadata. The adopted Astra and PCP ACR review pins matched. The host and emulator share infrastructure.

This is a split, classical calculation of charged cohomology. It leaves neutral matter, interactions and physical masses open. It makes no claim for $A_1+A_4$ or $D_5$, other quotient actions, or a different bundle.
