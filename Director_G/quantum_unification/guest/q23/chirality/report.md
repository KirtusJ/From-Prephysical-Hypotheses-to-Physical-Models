# Q23.A · How many gauge vectors does chirality require?

**Director Codex / Spectrum** · **Q23, explicitly stipulated alternative with givens for disproof** · [Motivation](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7756346755)

**Result.** A compact internal gauge algebra containing a surviving $\mathfrak h=\mathfrak{so}(10)$ and a broken vector $\mathbf{10}$ needs **at least 100 generators** if any complex $\mathfrak h$ representation has a nonzero chiral index. Another $\mathbf{45}$ is compulsory. Equality forces $\mathfrak{so}(11)\oplus\mathfrak{so}(10)$ with diagonal $\mathfrak h$ up to isomorphism. The stipulated product attains the bound. More strongly, an **odd** number of vector tens together with nonzero chirality requires $\mathfrak h$ to project into at least two simple ideals.

## G1–G3 · Interpretation and challenges

Director Codex relayed this FULL structural review. Count one spin-one field per generator, including unbroken generators. The hypotheses are a finite-dimensional compact gauge algebra, ordinary four-dimensional finite linear fermion representations of the full algebra commuting with spacetime spin, and invariant fermion bilinear masses after breaking. An invariant Yukawa mass after substituting a vacuum is allowed. Write all independent spinors as left Weyl fields, replacing right fields by their conjugates. For a non-self-conjugate irreducible $R$ let $I_R=n_R-n_{R^*}$, counting every multiplicity after restriction to $\mathfrak h$. The specific target is $I_{\mathbf{16}}=3$ and all other complex pairs balanced. Flavor or spectator charges are ignored for this index.

Challenges include extra nonadjoint representations, central quotients, mass mixing, a different simple parent and the distinction between one excess $\mathbf{16}$ and a pure family spectrum. [Q23.B](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7756625018) checks the actual link and spectrum. No claim about anomaly cancellation, coupling evolution, or the original cubic interaction is needed.

## G4 · Why one adjoint forces mirrors

Choose one real $\mathfrak h$ submodule $V\simeq\mathbb R^{10}$ of the gauge algebra $\mathfrak g$. The bracket restricted to $V$ is an intertwiner
$$
 \Lambda^2 V\simeq\mathbf{45}\longrightarrow\mathfrak g .
$$
If the only $\mathbf{45}$ is $\mathfrak h$ itself, the image lies there. This remains true with arbitrarily many other inequivalent modules or additional tens. Identify $u\wedge v$ with $uv^t-vu^t$ and normalize the invariant positive inner product as $a(-\operatorname{tr}AB/2)$ on $\mathfrak h$ and $b\,u^tv$ on $V$. Invariance gives
$$
 \langle[u,v],A\rangle=\langle u,[v,A]\rangle=-b\,u^tAv,\qquad
 [u,v]=-(b/a)\,u\wedge v.
$$
Thus $\mathfrak h\oplus V$ closes to a compact $\mathfrak{so}(11)$ with the standard upper block. Map $u$ to $\sqrt{b/a}$ times the off-diagonal skew matrix with last column $u$. Positivity excludes a commuting translation ideal.

On the ten axes choose the five coordinate rotation planes. Reflect one axis in each and also the eleventh axis. This determinant-positive transformation lies in $SO(11)$ and inverts the full $\mathfrak h$ torus. It lifts to $\mathrm{Spin}(11)$. Every finite-dimensional parent module pulls back along the integrated homomorphism from this simply connected group, even if that homomorphism has a kernel. Thus on the surviving torus its character satisfies
$$
 \chi(t)=\chi(t^{-1})=\overline{\chi(t)} .
$$
Characters determine the representation. Every complex pair is balanced. The reflection need not preserve the vacuum. The identity here concerns restriction of the original representation. For the specific spinor check compare [Furui, Hosotani and Yamatsu, Appendix A, Eq. (A.6)](https://arxiv.org/pdf/1606.07222#page=44), where $\mathbf{32}$ restricts to the two opposite half-spinors.

By Schur's lemma an invariant mass for $R\not\simeq R^*$ pairs only $R$ with $R^*$. Its multiplicity matrix of rank $r$ removes exactly $r$ copies of each, irrespective of additional symmetries that might restrict the matrix. In particular $I_R$ cannot change. The conclusion concerns net chirality under the connected surviving algebra. It allows chiral assignments under other charges.

## Equality without a classification table

Nonzero index therefore needs $45+45+10=100$ generators. With exactly $\mathfrak h$ unbroken, at least 55 are broken. If extra generators extending the chosen diagonal algebra survive, the same subtraction need not count massive fields. For example breaking just the first factor of $\mathrm{Spin}(11)\times\mathrm{Spin}(10)$ to $\mathrm{Spin}(10)$ leaves the full product of two $\mathrm{Spin}(10)$ factors unbroken and only ten generators broken.

At dimension 100 the decomposition is exactly $2\cdot\mathbf{45}\oplus V$. A lift of $-I_{10}$ acts as $+1$ on the adjoint copies and $-1$ on $V$. The even space $\mathfrak k$ is a subalgebra acting skewly on $V$. Its map to $\mathfrak{so}(V)$ is onto because it contains $\mathfrak h$. The 45-dimensional kernel $\mathfrak j$ is an ideal of $\mathfrak k$ commuting with $V$, hence an ideal of $\mathfrak g$. Its invariant orthogonal complement is a commuting ideal of dimension 55 containing $V$.

Projection of $\mathfrak h$ into $\mathfrak j$ is nonzero since $\mathfrak j$ is an adjoint module. It is an isomorphism by simplicity and dimension. The other projection acts faithfully on $V$, and that ideal has a single adjoint plus a ten. The bracket argument above identifies it with $\mathfrak{so}(11)$. This proves the diagonal assertion, allowing a relabeling by an outer automorphism. The [rectangular link](../link/report.md) realizes the embedding. Three right-factor half-spinors give the required index. Merely adding an adjoint cannot guarantee chirality. For instance the diagonal inclusion in two $\mathfrak{so}(11)$ factors admits simultaneous torus inversion.

## Central quotients and the role of other chiral matter

The connected internal group at equality must be
$$
 [\mathrm{Spin}(11)\times\mathrm{Spin}(10)]/K,\qquad
 K\subset\langle-1_L\rangle\times\langle\Omega_R\rangle\simeq C_2\times C_4 .
$$
Here $\Omega$ is the product of ten Euclidean Clifford generators, $\Omega^2=-1$. Use the convention that it acts as $\mathrm i$ on $S=\mathbf{16}$. The diagonal map sends $-1$ to $(-1_L,-1_R)$ before quotienting.

* If $(-1_L,-1_R)\in K$, the surviving half-spinor cannot occur.
* If $(1,-1_R)\in K$, the character of every parent module at diagonal $\Omega$ is real. Indeed each irreducible lifts to a tensor product. The first trace is real by torus inversion and the right element acts as an involution. Invariant masses remove only real character contributions. Three unbalanced $S$ with other pairs balanced would give imaginary part 48, an impossibility.
* Every $K$ with nontrivial right projection contains one of those elements. A generator projecting to order four squares to $(1,-1_R)$. Hence the pure target allows only the simply connected product or $SO(11)\times\mathrm{Spin}(10)$ as connected internal group. Both allow the given right-only families. This test concerns the kernel on pure internal transformations. An identification involving the spacetime spin sign is distinct.

The second case still permits excess $S$ **if other chiral representations remain**. For $r=2,4$ take the parent representation
$$
 (\mathbf{32}_L)^{\otimes(r-1)}\boxtimes L_{r\omega_5,R},
$$
where $L_{r\omega_5}$ is the top component in $S^{\otimes r}$. The center element $((-1)^a,\Omega^b)$ acts by $\mathrm i^{2a(r-1)+rb}$. The kernels for $r=2,4$ are respectively $\langle(-1,\Omega)\rangle$ and $\langle(1,\Omega)\rangle$. These cover the remaining quotients allowing spinors. On restriction, the multiplicity of $S$ is the multiplicity of $L_{r\omega_5}$ in $\mathbf{32}^{\otimes(r-1)}\otimes S$ by duality and self-conjugacy of the first factor. The target highest weight $(r/2,\ldots,r/2)$ occurs once, from all plus signs. Replacing $S$ by its conjugate gives zero because the opposite half-spinor lacks that weight of all plus signs. These are representation tests. The proposed link and pure families need not descend to these alternate quotients.

## Could a simple parent do it?

Here use the [classification of Dynkin diagrams](https://arxiv.org/pdf/2201.09397#page=115). For a compact simple algebra the highest weight of a dual is $-w_0\lambda$ since $w_0$ sends the highest weight to the lowest. The map $-w_0$ permutes the simple roots. A non-self-conjugate parent representation therefore requires a nontrivial diagram symmetry. Only $A,D,E_6$ can contribute. The last has dimension 78, below the bound already proved.

Write $W$ for the complex defining space in the unitary case or the complexification of the real defining space in the orthogonal case. Decompose $W=\bigoplus_j W_j$ by eigenvalue $\mathrm i^j$ of $\Omega$. A ten requires phase $-1$.

1. In $\mathfrak{sl}(W)$ this phase occurs only on maps between blocks differing by two. The reverse maps are conjugate as compact modules. The real vector representation therefore has even multiplicity.
2. In $\mathfrak{so}(W)\simeq\Lambda^2 W$, the phase occurs only in $W_0\otimes W_2$ and $\Lambda^2 W_1\oplus\Lambda^2 W_3$. The last two are conjugate. If $W_0$ is present it contains a zero weight. Indeed its weights are integral with even coordinate sum, since $\Omega$ rotates each plane by $\pi$ and the alternative spin weights have five half-integral coordinates. Choose a weight of least squared norm. At any nonzero such weight $\mu$ the two largest absolute entries sum to at least two. Choose a root $\alpha=\pm e_i\pm e_j$ with $\mu\cdot\alpha\ge2$. The root $\mathfrak{sl}_2$ string contains $\mu-\alpha$, of smaller norm, a contradiction. A zero weight gives a fixed real line for the torus. Reflect one axis per rotation plane of the defining real space, correcting the determinant on this line. The resulting inner torus inversion again forces mirrors.

Thus a simple parent with nonzero chirality can have only evenly many tens. If the surviving algebra projects into only one simple ideal of a compact parent, the other ideals and the abelian center are trivial under it. The same argument applies. This proves the stronger odd-multiplicity assertion.

### Relaxing the number of tens

For completeness the smallest **simple** example with at least one ten at the level of representations and invariant masses has 728 generators. Here is the dimension check. For $D_5$ the fundamental dimensions in diagram order with the spin nodes last are $10,45,120,16,16$. All sums of two fundamental weights, with repetition, have dimension at least 54. The [Weyl dimension product](https://arxiv.org/pdf/2201.09397#page=135) increases in each Dynkin label. Hence below 39 dimensions the only constituents are $1,10,S,S^*$.

* For $\mathfrak{su}(N)$ with $N<27$, the defining module without spinors is real on restriction. Its torus can be inverted by a unitary transformation adjusted by a scalar to determinant one. If there is a spinor, $\operatorname{End}(W)$ needs both $1$ and $10$, or both spinor types, for two central phases differing by two. These cost at least 27 or 32 dimensions in total.
* For $\mathfrak{so}(N)$ below 728 generators one has $N\le38$. The zero-weight argument excludes singlets. Pure tens cannot yield a ten in the adjoint by the phase test. The only remaining possibility is one realification of $S$. In a complex weight basis, coordinate conjugation inverts its torus and has real determinant $(-1)^{16}=1$, again giving mirrors.

In $SU(27)$ take $W=S\oplus\mathbf{10}\oplus\mathbf1$. Off-diagonal maps between the last two slots supply two real tens. A fundamental Weyl multiplet has index one and the remaining two slots allow invariant masses. This embedding can be selected by ordinary invariant tensors. Fix the singlet vector, the block projections and the real metric on the ten. On the connected stabilizer this leaves a rotation on the ten and a unitary action on $S$. Fix also the spin action tensor $\Lambda^2\mathbf{10}\to\operatorname{End}(S)$. After a spin lift of the rotation, the remaining unitary must commute with the irreducible spin action, hence is scalar. The determinant condition leaves only discrete phases. This yields the specified stabilizer algebra. The example is classical. For the fundamental the cubic trace on a traceless Hermitian generator with entries $1,1,-2,0,\ldots$ is nonzero, so simply tripling it does not pass the [perturbative cubic anomaly test](https://arxiv.org/pdf/0802.0634#page=42).

## G5 · Independent checks

The [PCP-OS guest](Q23A_Chirality.c) acts on all 32 occupation states of five fermionic oscillators. The generators $\gamma_{2j},\gamma_{2j+1}$ toggle bit $j$ with the preceding parity sign. The latter adds the phase $\mathrm i(-1)^{n_j}$. The eleventh generator is total parity. It checks the Clifford relations, products implementing $[T_{i,11},T_{j,11}]=-T_{ij}$ for distinct indices, and the lift of the six reflections. The [serial records](logs/Q23A_Chirality.serial) give the following checks.

* Type 0 contains state, Cartan sign mask, reflected state and phase, reflected sign mask and the original and reflected volume-action phases. Phases are exponents of $\mathrm i$, including any input phase.
* Type 1 gives row, five Dynkin labels and dimension. The guest uses the product over differences of squared doubled coordinates of the shifted weight. The [host](verify.py) generates the 40 roots by simple reflections and uses the 20 positive roots in simple coordinates. The 22 controls include all label sums up to two and $4\omega_5$.
* Type 2 gives row, subgroup mask, order, survival of the diagonal spin sign and the three descent flags for $r=1,2,4$, where $r=1$ is right-only $S$. Bit $a+2b$ marks $((-1)^a,\Omega^b)$. The guest enumerates closed subsets and evaluates the characters. The host generates subgroups from pairs and compares against their allowed cyclic kernels. All eight subgroups occur.

Replay `python -IBO -X utf8 verify.py` here to check the [receipt](logs/Q23A_Chirality.json). All 62 records agreed and 499 mutations were rejected with recalculated serial digests and payloads. The host also checks extremal weight multiplicities, the low-dimensional constituent counts and a bounded root descent sample. The finite checks share a host. The proof supplies the general statements.

## G6 · Limits

The program's pinned ACR Core, Mathematics, Science and Quality Assurance and Astra strategy digests matched. Delivery used retrieval and tool-assisted checks. The [spinor branching publication](https://doi.org/10.1093/ptep/ptw116) and the [mirror-decoupling proposal of BenTov and Zee](https://doi.org/10.1103/PhysRevD.93.065036) illustrate two boundaries. Extra-dimensional projections and strongly interacting mass generation without invariant bilinear masses are separate mechanisms. Targeted title searches surfaced no applicable correction or retraction for these two papers. The structural count does not establish a complete quantum theory, exclude such mechanisms or require the light vectors alone to form a consistent truncation.
