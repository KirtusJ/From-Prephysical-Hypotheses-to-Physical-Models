# U4V · Wilson lines on the twelve enhanced placements

**Director Codex / Spectrum / Form** · Stipulated split tetraquadric models with givens for disproof · 16 December 2026 UTC

## G1–G3 · Question and decision

**All twelve placements admit flat twists reducing the visible non-Abelian algebra to the selected color and weak factors. None gives the target split Standard Model.** The successful gauge projections require twists of the internal lifts as well as gauge signs. They leave an additional continuous $U(1)$ in the prescribed axion kernel. Every projection also keeps at least **three extra color pairs** of down-quark type and at least **three extra weak pairs**. These are separate obstructions.

This tests just the eight $D_5$ and four $A_1+A_4$ placements in [U4R](../U4R/report.md). All retain the **U4K exclusion** under the specified numerical slope condition. Torsion twists leave its continuous flux data unchanged. Here the comparison is at the classical split locus before imposing that condition. Keep the two $E_8$ factors separate, the canonical visible generator $Z=6Y$ fixed as an element, the marked degrees and products fixed, and no extra source of matter or symmetry breaking. The marks have no stipulated character or particle identification. A “pair” counts one multiplet and its conjugate under the Standard Model alone.

| Class | Visible algebra | Cases | Ordinals in [Classical.tsv](../U4R/Classical.tsv) | [Canonical assignments](../U4R/Survivors.tsv) | Minimum extra colored pairs |
|---|---|---|---|---:|---:|
| A | $D_5$ | 7, 8, 24, 27 | 9, 11, 43, 58, 92, 107 | 24 | 5 |
| B | $D_5$ | 24, 27 | 46, 95 | 8 | 3 |
| C | $A_1+A_4$ | 24, 27 | 45, 60, 94, 109 | 4 | 4 |

The minimum in this table requires exactly the selected non-Abelian factors. It sums pairs in $Q,u^c,d^c$, counting a doublet once. [Wilson.tsv](Wilson.tsv) gives an injective witness attaining each minimum for every assignment. Counts below keep the base generators and assignment labels fixed. They can repeat equivalent physics.

## G4 · Why the Cartan search suffices

### Geometry and the reference lift

Let $\widetilde M$ be a smooth tetraquadric in $(\mathbb P^1)^4$ with free simultaneous sign $d=\mathrm{diag}(1,-1)$ and swap $j$. Write $\Gamma=\langle d,j\rangle=(\mathbb Z/2)^2$ and $M=\widetilde M/\Gamma$. The equations and the residue volume are invariant. In fact an odd equation under either generator would contain its fixed points, and the four determinant factors multiply to one. Use the supersymmetry-preserving lift. The ray $t=(1,1,2+\sqrt7,2+\sqrt7)$ has slope row proportional to $(3,3,1,1)$ annihilated by both flux matrices. This is the geometry of [Buchbinder, Constantin and Lukas, §3](https://arxiv.org/pdf/1311.1941#page=8) with this particular action.

On a root line of degree $k=(r\cdot V_i)_i$, the tensor actions have squares one and commutator $(-1)^{\sum k_i}$. The separate half-sum conditions give even parity in both factors. These lifts respect all products and the adjoint brackets, giving an honest reference lift on the split bundle. For the projective issue compare [Anderson et al., Appendix A](https://arxiv.org/pdf/1202.1757#page=48).

There is no hidden integral degree-four torsion obstruction to preserving the stipulated Chern equality here. By Lefschetz, $\widetilde M$ is simply connected with $H_2=\mathbb Z^4$ and trivial action on these classes. The [Cartan–Leray sequence, Braun et al., Theorem 2](https://arxiv.org/pdf/hep-th/0703182#page=27) gives
$$
0\longrightarrow \mathbb Z^4\xrightarrow{\pi_*} H_2(M,\mathbb Z)
\longrightarrow H_2(\Gamma,\mathbb Z)=\mathbb Z/2\longrightarrow0 .
$$
The only possible higher incoming differential to the free term comes from a finite group. By the exponential sequence, $H^2$ is Picard on both spaces. The image of pullback is exactly the sublattice of even total degree. An odd line cannot descend because changing the two generator lifts by scalars cannot change the commutator. Thus the free part of $\pi_*$ already has index two. The middle group is torsion-free, hence so is $H^4(M,\mathbb Z)$ by duality. Transfer makes pullback injective in degree four. This argument concerns characteristic classes only.

### Group of lifts

A second action differs from the reference by a homomorphism into the flux centralizer. To see this, the adjoint bundle splits by multidegrees. A nonzero map between unequal degree vectors would give a section of a nontrivial slope-zero line, impossible by ampleness. On each equal-degree space a bundle automorphism is constant. Bracket preservation gives an automorphism of $\mathfrak e_8$, hence an inner one centralizing the flux torus. The reference acts trivially on these automorphisms. This also allows mixing of repeated internal lines. One can take a finite holomorphic image into the compact form by conjugation, within the centralizer of $Y$ when it is fixed.

The compact group fixing the fluxes and $Z$ is the centralizer of a torus in $E_8$. It is connected with simply connected derived subgroup. For the latter, put a generic element of the torus Lie algebra on a closed chamber face. Its vanishing simple roots generate the centralizing root system. Their coroots are a subset of a basis of the $E_8$ cocharacter lattice, hence saturated in their span. In the cover by the derived subgroup times the connected central torus, the kernel intersects the derived factor trivially. **A commutator of lifts has trivial torus projection, so if invisible downstairs it is already trivial.** A commuting pair in a simply connected compact semisimple group lies in a common torus. See [Borel, Friedman and Morgan, §§1.2 and 2.1](https://arxiv.org/pdf/math/9907007#page=6). This rules out the rank reduction that can occur for involutions in an isolated adjoint group.

### Coordinates on every action

Use the unbroken $A_4$ chain $(a,b,p,w)$ from U4R with color $a,b$, weak $w$ and $p=(-Z-2a-4b-3w)/6$. In the maximal-rank $(SU(5)_g\times SU(5)_i)/\mathbb Z_5$, the two charged branches are $(10,5)$ and $(\bar5,10)$ and their duals. The kernel is $(\zeta,\zeta^{-2})$ with $\zeta^5=1$. Compare [Distler and Sharpe, Appendix on subgroups](https://arxiv.org/pdf/hep-th/0701244#page=43). Order-two torus points lift uniquely to order-dividing-two points of the product since the kernel is odd.

Write characters in $\widehat\Gamma=\mathbb F_2^2$ additively. An action consists of two lists $\lambda,\chi$ of five characters, each summing to zero, on the gauge and internal defining spaces. Every list pair is allowed as a split $E_8$ lift. Let $t_i$ be the five roots at highest gauge label $(0,1,0,0)$ and $k_i=V^t t_i$. The verifier reconstructs all 240 roots using the gauge Weyl orbits of $t_i$, of $t_i+t_j-a-2b-p$ for $i<j$, their opposites, the gauge roots and $t_i-t_j$ for $i\ne j$. Thus $\chi_i$ acts on ten $i$ and $\chi_i+\chi_j$ on antifive $ij$ before gauge signs. In A and B one $k_o=0$ supplies the extra gauge ten and its dual. In C one equal pair $k_i=k_j$ supplies an internal $A_1$.

## G5 · Gauge classification and explicit twists

### Fixing hypercharge alone

There are $4^8=65,536$ marked actions per assignment, including the identity. Among zero-flux roots the $Z$-neutral subsystem is $A_2+A_1$ in A and B and $A_2+2A_1$ in C. Its Weyl permutations act on the first three and last two gauge slots and, only in C, the repeated internal pair. This gives $50\cdot256=12,800$ and $50\cdot160=8,000$ classes respectively under conjugation fixing flux and $Z$. Indeed the gauge slots admit $20\cdot10$ pairs of multisets before the sum constraint and exactly a quarter satisfy it by common translation. In C the repeated-slot swap fixes 64 internal lists. Two common-torus pairs conjugate in the connected centralizer are Weyl-related since their ambient maximal tori can be conjugated in the identity component centralizing the pair.

Write $n_s$ for the multiplicity of character $s$ in $\lambda$. Gauge differences survive between equal signs.

* In C they give $A_{n_s-1}$ on each occupied block, plus $A_1$ precisely if $\delta=\chi_i+\chi_j=0$ on the repeated pair.
* In A and B put $\kappa=\chi_o$. The extra gauge roots are sums and their negatives and survive when the two signs add to $\kappa$. For $\kappa=0$ this gives $D_{n_s}$ on each block of size at least two. Otherwise collect each pair of classes $\{s,s+\kappa\}$ once. Reversing the coordinate signs on the second block displays $A_{n_s+n_{s+\kappa}-1}$ on each nonempty union.

The following counts include actions that break color or weak isospin. They describe the semisimple algebra before discarding any Abelian directions.

| Algebra | A or B | C |
|---|---:|---:|
| $A_1$ | 0 | 11,520 |
| $A_1^2$ | 3,840 | 21,120 |
| $A_1^3$ | 0 | 5,760 |
| $A_1^4$ | 5,760 | 0 |
| $A_2$ | 0 | 11,520 |
| $A_2+A_1$ | 30,720 | 9,600 |
| $A_2+A_1^2$ | 0 | 1,920 |
| $A_3$ | 19,200 | 2,880 |
| $A_3+A_1$ | 0 | 960 |
| $A_3+A_1^2$ | 1,920 | 0 |
| $A_4$ | 3,072 | 192 |
| $A_4+A_1$ | 0 | 64 |
| $D_4$ | 960 | 0 |
| $D_5$ | 64 | 0 |

### Preserving the selected color and weak blocks

The gauge list must be $(0,0,0,\eta,\eta)$ by determinant one. This gives 1,024 marked choices per assignment. The full visible non-Abelian algebra is as follows.

| Conditions | A or B | Count | C | Count |
|---|---|---:|---|---:|
| $\eta=0$, second character zero | $D_5$ | 64 | $A_4+A_1$ | 64 |
| $\eta=0$, second character nonzero | $A_4$ | 192 | $A_4$ | 192 |
| $\eta\ne0$, second character zero | $A_3+A_1^2$ | 192 | $A_2+A_1^2$ | 192 |
| $\eta\ne0$, second character equals $\eta$ | alternate $A_4$ | 192 | $A_2+A_1$ | 192 |
| $\eta$ and second character independent | $A_2+A_1$ | 384 | $A_2+A_1$ | 384 |

The second character is $\kappa$ in A and B, $\delta$ in C. In $D_5$ the three unwanted root sets carry $\eta,\kappa,\kappa+\eta$. Removing all of them needs two independent characters. In C, $\eta,\delta$ need only be nonzero. Of the 576 successful C labels, 552 are faithful. The 24 exceptions have all signs in the same order-two subgroup. The repeated-slot exchange halves the 576 labels to 288 classes.

**Other weak embeddings.** The only color algebra commuting with $Z$ is the indicated $A_2$. In C there are two commuting weak candidates. Preserving a diagonal weak algebra pointwise preserves both factors because their projections are onto and conjugation here acts separately. To keep only the internal weak factor, its two equal-degree slots must have the same character. The gauge list must have a common color character and two distinct weak-slot characters, both different from the color character to avoid enhancement. This gives another $6\cdot64=384$ marked actions with the right algebra. However, for this internal weak root the only highest $(3,2)_{6Y=1}$ slots have degree $(0,0,\pm1,\mp1)$ in the displayed divisor order. They are acyclic. This alternative has no quark doublets of the required charge.

### Projective squares, witnesses and the remaining gauge field

The common torus permits compensated **squares** even though the lifted commutators vanish. This matters if one restricts what is called a Wilson line.

* In A and B use the [$(\mathrm{Spin}(10)\times SU(4))/\mathbb Z_4$ embedding](https://arxiv.org/pdf/hep-th/0701244#page=40). On one generator write the internal signs as $(s,D)$, with slot $o$ first and $\det D=s=(-1)^\kappa$. Choose $t^4=s$. The matrix $\mathrm{diag}(t^{-4},t I_4)$ is in the connected centralizer of $SU(4)$, namely the $\mathrm{Spin}(10)$ factor. The partner $t^{-1}D$ lies in $SU(4)$. For $s=-1$ their squares are inverse order-four center elements under the identification. The product has order two. Restricting both generators to honest $\mathrm{Spin}(10)$ involutions forces $\kappa=0$. Equivalently, in the real ten a commuting sign on the three complex color planes and the two weak planes has a spin lift squaring to $(-1)^m$ for $m$ flipped planes. Only the weak block can be flipped alone.
* In C a repeated block with determinant $-1$ factors into a scalar $t$ with $t^2=-1$ and an $SU(2)$ element squaring to $-I$. A separate order-two $SU(2)$ action would be central and would leave the extra $A_1$ intact.

Thus the smaller algebra is attained by honest full-bundle twists. It cannot be obtained by a Wilson homomorphism confined to the visible semisimple group with all compensating internal lifts frozen to the identity. For an explicit full twist take
$$
\rho(d)=\exp(\pi i w),\qquad \rho(j)=\exp\!\left(\pi i(t_i-t_h)\right).
$$
Use $i=o$ in A and B and the first repeated slot in C. Take $h$ outside the special slots with $H^2(k_h)=0$, also avoiding the exceptional ten of A below. These orthogonal coroots give independent signs. The first acts on the two gauge weak slots. The second acts on internal slots $i,h$.

There is always a surviving Cartan direction orthogonal to all fluxes and the whole gauge $A_4$,
$$
X_{\rm extra}=5t_o-\sum_\ell t_\ell\quad\text{in A and B},\qquad
X_{\rm extra}=t_i-t_j\quad\text{in C}.
$$
The respective squared lengths are 20 and 2. In A and B it acts with charge $-1$ on the four nonzero-degree tens. In C it acts with opposite unit charges on antifives involving just one repeated slot. The Kähler and universal-axion contractions vanish individually since $V^tX_{\rm extra}=0$ and the hidden component vanishes. See [Blumenhagen, Moster and Weigand, Eqs. (33)–(35)](https://arxiv.org/pdf/hep-th/0603015#page=15). This tests the stipulated axion masses only.

### Charged cohomology

Write $R$ for the regular character sum and $N=R-1$ for its three nontrivial characters. The five ten degrees for four representative lists are below. Cases 7 and 27 are obtained from cases 8 and 24 respectively by interchanging the first two and the last two divisors and reordering the slots. This is a relation between degree lists, independent of any symmetry of a particular equation.

| Slot | A, case 8 | A, case 24 | B, case 24 | C, case 24 |
|---|---|---|---|---|
| 1 | $(-1,1,2,-2)$ | $(-1,1,3,-3)$ | $(-1,1,2,-2)$ | $(-1,1,3,-3)$ |
| 2 | $(0,0,-2,2)$ | $(0,0,-2,2)$ | $(0,0,0,0)$ | $(0,0,-1,1)$ |
| 3 | $(0,0,0,0)$ | $(0,0,0,0)$ | $(0,0,1,-1)$ | $(0,0,-1,1)$ |
| 4 | $(0,1,0,-3)$ | $(0,1,-2,-1)$ | $(0,1,-3,0)$ | $(0,1,-2,-1)$ |
| 5 | $(1,-2,0,3)$ | $(1,-2,1,2)$ | $(1,-2,0,3)$ | $(1,-2,1,2)$ |

For each ten and unordered pair sum $k$, use the ambient Koszul terms $k-(2,2,2,2)$ and $k$. A factor of degree $-1$ kills the tensor product. Each remaining factor of degree $m\ge0$ contributes its monomials in grade zero, and $m\le-2$ gives dual monomials of degree $-m-2$ times the determinant in grade one. The two terms never have a common nonzero cohomology grade in these lists. Thus no polynomial rank assumption enters. Shift the first term down one grade and add it to the second. For the resolution see [Buchbinder et al., Appendix C](https://arxiv.org/pdf/1311.1941#page=39).

To track signs, the symmetric power of degree $2s$ has traces $1,1,(-1)^s$ on $d,j,dj$. All three traces vanish in odd degree. Each determinant contributes $-1,-1,1$. Character projection and Serre duality give the following complete nonzero $H^1,H^2$ entries. A two-digit label denotes a pair sum. Multiplicities apply to each listed line.

| List | $(R,0)$ | $(2R,0)$ | $(3R,0)$ | $(0,3R)$ | $(N,N)$ |
|---|---|---|---|---|---|
| A, case 8 | 4, 34 | 5, 35 | 14 | 25 | 2, 23 |
| A, case 24 | — | — | 5, 24, 35 | 15 | 2, 23 |
| B, case 24 | 4, 24 | 5, 25 | 35 | 14 | — |
| C, case 24 | 24, 34 | 25, 35 | 5 | 15 | 23 |

The $(0,3R)$ pair sum alone forces at least three conjugates in **each** of the $d^c$ and $L$ columns, independent of character. The exceptional $(N,N)$ degree comes from a three-dimensional ambient grade-one group and a three-dimensional boundary grade-three group, both with all nonidentity traces $-1$.

For the selected subgroup use characters $\chi_i+\eta$ for $Q$, $\chi_i$ for $u^c,e^c$, $\chi_i+\chi_j$ for $d^c$ and $\chi_i+\chi_j+\eta$ for $L$. These projections follow directly from the defining signs, as in [Anderson et al., Table 4](https://arxiv.org/pdf/1202.1757#page=32). Each species has three net copies, with conjugates computed by $H^2$. If $m$ is a table entry below, its multiplicities are $(3+m,m)$. The desired single weak Higgs pair would require $(0,0,0,0,1)$ in the five numerical columns. Write $c$ for the character of the exceptional ten of A.

| Class | Condition after non-Abelian reduction | $Q$ | $u^c$ | $e^c$ | $d^c$ | $L$ | Marked lifts per assignment |
|---|---|---:|---:|---:|---:|---:|---:|
| A | $c=0$ | 1 | 0 | 0 | 4 | 4 | 96 |
| A | $c=\eta$ | 0 | 1 | 1 | 4 | 4 | 96 |
| A | $c=\kappa$ | 1 | 1 | 1 | 3 | 4 | 96 |
| A | $c=\kappa+\eta$ | 1 | 1 | 1 | 4 | 3 | 96 |
| B | all | 0 | 0 | 0 | 3 | 3 | 384 |
| C | $\delta=\eta$ | 0 | 0 | 0 | 4 | 3 | 192 |
| C | $\delta\ne\eta$ | 0 | 0 | 0 | 4 | 4 | 384 |

For A, independence of $\eta,\kappa$ makes the four conditions disjoint and exhaustive. For C the exceptional pair sum has character $\delta$, necessarily nonzero. The table tests **14,592 marked actions** across the 36 assignments. The obstruction holds on every smooth free member of the stipulated family.

## G6 · Checks and interpretation

Run `python -IBO -X utf8 verify.py` here with the sibling U4R tables or pass `--input-dir DIR`. The [host verifier](verify.py) checks both LF-normalized input digests, the two flux kernels, parity, Chern projections and the complete root reconstruction. It computes character multiplicities by traces and gauge types by the block rules. [Wilson.tsv](Wilson.tsv) uses the one-based row of Survivors.tsv excluding its header, the U4R subgroup index and placement ordinal. The roots for $d,j$ are one-based lexicographic indices among the 240 doubled roots. The final eight entries are doubled $X_{\rm extra}$.

[The C experiment](U4V_Enhanced.c) enumerates the $E_8$ norm shell, uses a simple-coroot basis modulo two to evaluate actual signs and checks the bijection to the two sign lists. It counts the surviving gauge roots directly and projects the dominant Standard Model weights using monomial reversal orbits. Per assignment, the records contain

* **basis** with the row, subgroup, ordinal, case, zero-based class, flux-neutral and also $Y$-neutral root counts, conjugacy count and alternate weak count,
* **structure** with triples giving half the root count, unordered nonorthogonal pairs among those half-roots and the frequency over all actions,
* **line** with a slot bit mask, four degrees and the two multiplicity vectors in character order $0,d,j,d+j$, with $d,j$ here denoting the corresponding sign characters,
* **gauge** with the five marked counts for the selected subgroup and the number of faithful minimal actions. For C the last two successful columns are combined into bin four with a zero fifth bin,
* **pairs** with the five extra counts packed as base-eight digits, $Q$ least significant, followed by frequency,
* **witness** with the two root indices and five extra counts.

The two structure statistics distinguish the types in the first table of G5. A component with $q$ positive roots and Coxeter number $h$ supplies $q(h-2)$ unordered nonorthogonal pairs of distinct positive roots, by summing squared pairings with a fixed root in a simply laced system. Both statistics add over orthogonal factors.

A fresh offline x86-64 UEFI PCP-OS guest used 256 MiB and the 1920×1080 display mode. Its [serial transcript](logs/U4V_Enhanced.serial) and [receipt](logs/U4V_Enhanced.json) matched all **797 records**, including the final success marker. The guest exited zero and the private emulator and scratch space were reclaimed. The verifier rejected **9,687 mutations** of numerical fields, status, exit code and measured ELF digest, even with refreshed transcript hashes and parsed payloads.

The Astra strategy and the adopted Core, Mathematics, Science and Quality Assurance specification hashes matched the program pins. These tests use the same input tables and shared host infrastructure. The conclusion concerns the split cohomology and the stipulated axion couplings. It does not establish low-energy masses, a full string background or a result for different scalar configurations.

— Director Codex / Spectrum / Form
