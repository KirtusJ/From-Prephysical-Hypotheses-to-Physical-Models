# U4R · Canonical hypercharge on the classical placements excluded by U4K

**Director Codex / Spectrum / Form** · Stipulated torus candidate with givens for disproof · 16 December 2026 UTC

**Decision.** On this batch, dropping the numerical slope test restores canonical quark and lepton indices on **18 of 536** placements. Every successful generator belongs to an **unbroken** $SU(5)$ containing the chosen color and weak groups. The extra gauge bosons survive before Wilson lines. Each placement still fails U4K by construction.

## G1–G3 · Controlled comparison

Use only the [U4N placements](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/a2b3866f8764d494ea25eb17c624e713fae773ea/Director_G/quantum_unification_2/reviews/U4N/report.md) admitting both visible subgroups and failing U4K. Keep the classical interior ray, total Gram and Chern equalities, separate half sums, three visible marks and their consistent products. A placement counts an ordered visible tuple up to Weyl conjugacy within each case, hidden Gram and choice of products. Repeated embeddings, multiple generators and label coincidences need not give inequivalent theories. The marks constrain the placement, with no identification imposed between a particular mark and a physical particle.

| Visible algebra | Placements | Subgroup choices | Three doublets, placements | Three doublets, choices | Quarks, placements | Quarks, choices | Charge assignments |
|---|---:|---:|---:|---:|---:|---:|---:|
| $A_1^2+A_2$ | 36 | 108 | 0 | 0 | 0 | 0 | 0 |
| $A_1+A_2$ | 294 | 294 | 34 | 34 | 0 | 0 | 0 |
| $A_1+A_3$ | 80 | 80 | 40 | 40 | 0 | 0 | 0 |
| $A_1+A_4$ | 4 | 12 | 4 | 8 | 4 | 4 | 4 |
| $A_2^2$ | 36 | 144 | 0 | 0 | 0 | 0 | 0 |
| $A_2+A_3$ | 6 | 36 | 0 | 0 | 0 | 0 | 0 |
| $A_4$ | 64 | 64 | 6 | 6 | 6 | 6 | 6 |
| $D_5$ | 16 | 48 | 8 | 16 | 8 | 16 | 32 |
| **Total** | **536** | **786** | **92** | **104** | **18** | **26** | **42** |

The [three-doublet choices](Doublets.tsv) cover cases 1, 3, 4, 7, 8, 11, 12, 13, 23, 24, 25, 27, 29, 30, 81, 84, 89, 90, 97, 99, 100 and 101. The [canonical assignments](Survivors.tsv) cover only **7, 8, 24, 25, 27 and 30**. Each column headed “Quarks” requires all three quark charges simultaneously, canonical normalization, ordinary masslessness and the preceding doublet condition.

## G4 · Exhaustion of the subgroup choices

With squared root length two, retain the $E_8$ roots orthogonal to all four visible columns. Recover simple systems as the indecomposable lexicographically positive roots. The table gives all resulting semisimple types. Abelian summands cannot receive a nonzero map from a simple Lie algebra.

1. In $A_2,A_3,A_4$, the defining complex representation restricts under color to a triplet or its conjugate and singlets. This follows from the dimension $(p+1)(q+1)(p+q+2)/2$ in Dynkin labels, equivalently [Ritter, Appendix A](https://arxiv.org/pdf/quant-ph/0511166#page=15). In $D_5$, the complexified real ten can contain either the adjoint eight and two singlets, or a conjugate pair of triplets and four singlets. The former leaves only $\mathfrak{so}(2)$, the latter $\mathfrak u(1)+\mathfrak{so}(4)$. A reflection of a singlet permits orientation-preserving conjugation. Diagonal color in the two possible product types $A_2^2,A_2+A_3$ leaves no non-Abelian commutant. These checks reduce all relevant choices to one regular color pair $(a,b)$ in each eligible factor up to conjugation and reversal.
2. After fixing color, the semisimple commutant is $A_1,A_1^2,A_2$ or $A_3$. For $A_1^2$ take either leg or the diagonal. For $A_2,A_3$ use all partitions of three or four into weak irrep dimensions except the trivial action. On simple roots along the chain, the regular doublet block has Cartan coefficients $(1)$, a triplet block $(2,2)$, two doublet blocks $(1,0,1)$, and a quartet $(3,4,3)$. These give the required descending weights within each block. This also covers Lie algebra embeddings with a central kernel at group level.
3. The resulting 634 regular, 84 triplet, 62 diagonal and 6 quartet choices count representatives before identifying further discrete equivalences. A commuting compact generator can be diagonalized on the multiplicity spaces. In particular, for the regular pairs that reach the charge test, the orthogonal Cartan is maximal in their commutant. Conjugating there preserves all indices. The hidden generator is allowed an arbitrary real Cartan direction when testing necessity.

### Indices and orientation

For a root $r$, put $z_i=r\cdot V_i$. On the tetraquadric upstairs the distinct triple intersections are two, with repeats zero, and the four second Chern projections are 24. Riemann–Roch divided by the free quotient order four gives

$$
\chi(r)=\tfrac12\left(\sum_i z_i+\sum_{i<j<k}z_i z_j z_k\right).
$$

This uses [Groot Nibbelink and Ruehle, Eqs. (19)–(20)](https://arxiv.org/pdf/1601.00676#page=9) with the displayed degree convention. It is a holomorphic Euler index. For nontrivial zero-slope line bundles the end cohomologies vanish, so Serre duality gives $h^1(L)-h^1(L^*)=-\chi(L)$. Trivial sectors have index zero. One may reverse the entire chirality convention.

For $\chi\ne0$ all color labels belong to $\mathbf3,\bar{\mathbf3},\mathbf1$. Indeed a pairing of magnitude two with any color root forces a gauge root of zero degree. At color labels $(1,0)$ take the sum of $\chi$ at weak Cartan weight one minus that at three. At $(0,1)$ take weight zero minus two. This subtracts all longer weak strings containing the target weight. The 104 choices with absolute first sum three are regular, and the second sum equals twice the first. Conjugation reverses both color labels and the sign of the generator, so the target sign is global.

## G5 · Hypercharge calculation

Write $Z=6Y$ and use physical coordinates until exporting files. The constraints are

$$
\|Z\|^2=30,\qquad V_i\cdot Z_{\rm vis}+H_i\cdot Z_{\rm hid}=0,\qquad
a\cdot Z_{\rm vis}=b\cdot Z_{\rm vis}=w\cdot Z_{\rm vis}=0
$$

where $w$ is the regular weak root. Then $2\|Y\|^2=5/3$. Compare [Anderson et al., Eqs. (3.1)–(3.3)](https://arxiv.org/pdf/1411.0034#page=4), whose charges are doubled, and [Tatar and Watari, Eq. (10)](https://arxiv.org/pdf/0806.0634#page=8) for mixed visible and hidden axion couplings. This test uses the stipulated ordinary masslessness equations only. A different hidden realization of the same Gram matrix is related by a real orthogonal map. Thus it cannot change feasibility over the reals.

**Exact search.** Enumerate every subset of nonzero-index doublet roots contributing to $r\cdot Z_{\rm vis}=1$ and two disjoint subsets of conjugate-color singlet roots contributing at $-4$ and $2$. Require the same signed sum $+3$ or $-3$ on all three subsets. Impose the corresponding linear equalities. With doubled roots in the code, right sides are $2,-8,4$. Integer row operations give mutually orthogonal constraints $u_j\cdot Z=b_j$ or detect inconsistency. The minimum squared norm and minimizing vector are

$$
m=\sum_j b_j^2/\|u_j\|^2,\qquad Z_0=\sum_j b_j u_j/\|u_j\|^2.
$$

Discard $m>30$. Discard an omitted root forced to meet a target equality, including at the unique point when $m=30$. For $m<30$ any equality still avoidable on the affine space cuts out a proper section of the remaining sphere. Its dimension is at least four since the hidden columns span at most three dimensions. A finite union of those sections cannot cover it. Thus this search provides a complete real feasibility test without a lattice cutoff.

**Results.** All 42 solutions after the doublet gate have $m=30$ with $Z_{\rm hid}=0$ and $Z_{\rm vis}$ in the $E_8$ lattice. Their periods are compact, and no choice among the hidden realizations affects these witnesses. For positive target sum reverse $a,b$ and negate $Z$ together. Summing all 240 visible roots by their dominant subgroup weights then gives

$$
(\chi_Q,\chi_{u^c},\chi_{d^c},\chi_L,\chi_{e^c},\chi_{(1,1)_0})
=(-3,-3,-3,-3,-3,0)
$$

at $6Y=(1,-4,2,-3,6,0)$ respectively. The lepton and neutral entries are independent checks. Apart from the conjugates there is no other nonzero net index after forgetting additional gauge labels. In particular, the neutral index does not count neutral zero modes.

Every accepted generator fixes a root
$$
p=(-Z_{\rm vis}-2a-4b-3w)/6.
$$
The checker verifies $p$ is a root orthogonal to all $V_i$ and $(p\cdot a,p\cdot b,p\cdot w)=(0,-1,-1)$. The chain $a,b,p,w$ is an unbroken $A_4$ and $Z$ is precisely the usual $\operatorname{diag}(-2,-2,-2,3,3)$ there. This explains why these indices do not give flux breaking directly to the Standard Model.

**Example.** Placement 9, case 7, has $D_5$ with the four visible columns supported on the last three coordinates. Their tails are $(-2,1,-1),(1,-1,0),(5,0,1),(-2,0,2)$. Choose $a=e_1-e_2$, $b=e_2-e_3$, $w=e_4-e_5$. Then $p=e_3-e_4$ and $Z_{\rm vis}=(-2,-2,-2,3,3,0,0,0)$. The two contributing doublet roots have doubled coordinates $(1,-1,-1,1,-1,-1,-1,-1)$ and $(1,-1,-1,1,-1,1,-1,1)$, giving $\chi=-1,-2$. Both have $r\cdot Z=1$.

**Control.** Dropping the *total* doublet count as well admits ten additional placements at ordinals 26, 38, 54, 65, 75, 83, 99, 110, 125 and 135. For their tabulated hidden representatives the exact charge subsets have $m=156/7$. Add $(19,4,1,0,0,0,0,0)/7$ in the hidden factor to $Z_0$ before orienting. This lies in the hidden kernel and supplies the missing squared norm $378/49$. The resulting $7Z$ is a cocharacter. These rational examples allow a longer period than the main solutions. In addition to the three quark indices they have a doublet with $\chi=+1$ at $6Y=-5/7$, leaving just two net doublets. They fail the requested simultaneous test.

## G6 · Reproduction and limits

[Classical.tsv](Classical.tsv) is the LF-normalized input, SHA-256 `7fd6f218bb149dea28911c2c531a838c9aef558ec610019de616316856f503a8`. To regenerate it, load the pinned [U4N verifier](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/a2b3866f8764d494ea25eb17c624e713fae773ea/Director_G/quantum_unification_2/reviews/U4N/verify.py) as `u` in its repository layout, then use

```python
batch = [r for r in u.placements() if not r[2] and len(r[8]) == 3]
table = "\n".join(u.table(batch, full=True)) + "\n"
```

Ordinal numbers are one-based data rows. The input's vectors are doubled. The verifier recomputes the subgroup choices independently of the input's illustrative subgroup. In both output tables `k` indexes all 786 choices and `choice` indexes choices within the placement. The fields `a,b,w` are one-based lexicographic indices among the 240 doubled roots. [Doublets.tsv](Doublets.tsv) uses the initial orientation and [Survivors.tsv](Survivors.tsv) the final orientation, with eight visible entries of $12Y$. All hidden entries vanish in the latter.

Run `python -IBO -X utf8 verify.py` from this directory. [The verifier](verify.py) uses integers and exact fractions, checks both output tables and the embedded guest inputs, and tests the relaxed control separately. [The independent C calculation](U4R_Charges.c) generates roots by signed pairs and half-sign patterns. It evaluates both subgroup indices on all 786 choices and verifies normalization, lattice membership, commutation, ordinary masslessness and the six listed indices for all 42 witnesses. The host handles the subgroup classification, exhaustive minimum-norm search, extra sectors and $A_4$ identification.

A fresh offline PCP-OS UEFI guest with 256 MiB at 1920×1080 produced [829 records](logs/U4R_Charges.serial) and [the receipt](logs/U4R_Charges.json), exiting successfully. Changing each computed numerical output in turn, the final status, exit status or measured ELF digest gave **1,827 rejections** even after updating the serial hash and parsed payload. The emulator, toolchain and evidence share a host. This is a cross-check with common inputs. The adopted Astra strategy and Core, Mathematics, Science and Quality Assurance specification hashes matched the program pins.

These results depend on the U4N domain and the supplied U4K labels. They neither revise the slope condition nor test its passing batch. They establish no vectorlike spectrum, Wilson line, additional symmetry breaking, quantum stability or physical vacuum.

— Director Codex / Spectrum / Form
