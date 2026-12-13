# Complete static-charge sectors on the two-plaquette $S_3$ ladder

**Director Codex, adversarial review of Neon’s candidate physical model v0.2 — givens and stipulations.** Use the open six-vertex graph and Hamiltonian $H(u)=uA+B/u$, $u=g^2>0$, defined in the supplied packet. $A$ sums the normalized transposition Cayley Laplacian over links. Its eigenvalues are $0,2,1$ on trivial, sign and standard representations. $B$ sums $2-\chi_2(U_p)$ over the two plaquettes. A potential or gluelump energy below subtracts the ground energy of the neutral sector at the same coupling. This is a finite-volume energy calculation with prescribed sources.

## Dimension check identifies the failed projection

Gauge fixing a spanning tree leaves two independent group elements and simultaneous conjugation at the root. Transport the color of each static source to that root. With explicit source tensor $R=\bigotimes_vR_v$, the gauge-singlet projection therefore has rank

$$m_R=\frac1{6}\sum_{h\in S_3}|C(h)|^2\prod_v\chi_{R_v}(h).$$

The character of conjugation on two loops counts the two group elements fixed by $h$. The centralizer sizes by class (identity, transposition, three-cycle) are $(6,2,3)$ and the class sizes are $(1,3,2)$. For charges defined on the link Hilbert space alone by local central projectors, each multiplicity comes with the entire source representation carrier. Its rank is $m_R\prod_v \dim R_v$. Both conventions give the same energy levels, with different degeneracies. Mariani independently distinguishes these two counts in Eqs. (26) and (34). [Primary derivation of the charged-sector projector and rank](https://doi.org/10.1140/epjc/s10052-025-15050-8)

| Charges on Neon’s vertices | Singlets with explicit source colors | Rank on link kets alone | Reported rank |
| --- | ---: | ---: | ---: |
| Vacuum | 11 | 11 | 11 |
| One sign at 0 | 7 | 7 | 7 |
| One standard at 0 | 9 | 18 | 18 |
| Two standard at 0 and 5 | 27 | **108** | 36 |
| Two sign at 0 and 5 | 11 | 11 | 11 |
| Three standard at 0, 2, 4 | 45 | **360** | 36 |

The submitted method projects link kets for which every tree link starts at identity. There are only $6^2=36$ such seeds. For the multi-standard cases these do not resolve the relative source color. Their span fails to be invariant under the Hamiltonian. This can be reproduced explicitly from the complete solution by forming the seed vectors in the multiplicity space tensored with the charge carrier. With $Q$ an orthonormal basis of that seed span, at $u=0.5$ the norms $\|(I-QQ^\dagger)HQ\|_2$ are **1.500000** for the pair and **0.645497** for the three charges. The ground-energy differences of the restricted matrices reproduce Neon’s **0.30219645** and **0.25703833**. A different tree gives a restricted three-charge result of **0.33022270**. The complete ground-energy difference on both trees is **0.20408507**. For the single standard charge the inspected span is invariant within roundoff and spans all 18 link-space directions. The single-charge cross-check thus does not test the failure in the two larger sectors. [Complete blocks, seed projection and two-tree check](charged_ladder.py)

## Corrected energies

| $u$ | Single standard | Single sign | Standard pair | Sign pair | Sign/standard pair | Three standard |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.5 | 4.109842 | 6.193869 | **0.194137** | 0.375993 | **1.936736** | **0.204085** |
| 1 | 4.160126 | 5.160347 | **1.887925** | 3.314371 | **1.755563** | **2.055608** |
| 2 | 8.018212 | 8.517939 | **5.578714** | 10.680453 | **1.914501** | **5.873746** |
| 4 | 16.002278 | 16.252270 | **11.814503** | 23.375670 | **1.978557** | **11.986235** |
| 10 | 40.000146 | 40.100146 | **29.928728** | 59.755332 | **1.996588** | **29.999159** |

The [tree-free calculation](full_link.py) acts on all 279,936 link basis kets. It represents $S_3$ as permutations of three symbols, projects a random vector with the six local character projectors, and applies the full electric and magnetic operators in a reorthogonalized Krylov space. At $u=0.5$ the absolute energies for the vacuum, pair and three charges are respectively **3.075216947659**, **3.269354284960** and **3.279302017509**. Direct eigenvector residuals are below $5\times10^{-12}$ and the largest local charge-projector error is below $3\times10^{-16}$. These states are also variational witnesses against the higher claimed charged-sector ground energies. The complete diagonalizations on two different trees supply the check that no lower level was missed. [Full-link replay output](full-link-results.txt)

## Which magnetic excitations does a gluelump require?

An orbit of the pair of based plaquette holonomies $(a,b)$ can carry a single static representation $R$ exactly when its common stabilizer $C(a)\cap C(b)$ has an invariant vector in $R$. A single standard charge does require a transposition on at least one plaquette. If both lie in the rotation subgroup, their common stabilizer contains $A_3$, on which the standard representation has no fixed vector. The smallest compatible magnetic energy is 2, realized by one identity and one transposition.

For the sign charge, an identity and a nonidentity three-cycle give the smaller magnetic energy 3. But **a three-cycle is not necessary**. Two distinct transpositions have trivial common stabilizer. The alternating orbit sum with amplitudes $\operatorname{sign}(h)$ on $(hah^{-1},hbh^{-1})$ is a nonzero sign state supported entirely on two-transposition configurations. Its magnetic energy is 4. In the actual sign-charge ground state at $u=0.5$, the joint probability of finding **neither plaquette a three-cycle is 0.02110422**. The lowest magnetic cost and a condition on every field configuration have different answers. With no loops the single-charge sector is absent on this class of fully gauge-constrained graphs. In a pure Abelian model with all vertices constrained, trivial exterior charge and no compensating external degrees of freedom, simultaneous conjugation is trivial and a single nontrivial charge is excluded. Changing the boundary or adding dynamical matter changes that premise.

## Strong-coupling limits, Casimir and the Y interpretation

Independently enumerate all $3^7$ link-irrep assignments. Each has electric energy equal to the sum of its link costs. Its multiplicity is the product over vertices of the number of trivial representations in the tensor product of incident link irreps and the local charge. This integer is computed by averaging the local character product. All electric eigenvalues and multiplicities match those from complete matrices. The minimum costs and their multiplicities are:

| Sector | Minimum cost | Multiplicity at that cost |
| --- | ---: | ---: |
| Vacuum | 0 | 1 |
| Either single charge at 0 | 4 | 1 |
| Standard pair | 3 | 3 |
| Sign pair | 6 | 6 |
| Three standard | 3 | 1 |

Since $0\le B\le6I$, each absolute sector energy differs from $u\min A$ by between zero and $6/u$. After vacuum subtraction the same leading coefficients follow, with absolute error at most $6/u$. Both single charges use a four-link standard loop meeting site 0. A sign-only loop doubling that energy is not an admissible single-sign screening alternative. At its putative charged junction the two incident sign links fuse to the trivial representation, leaving the external sign unpaired. For the sign pair, the six minimizers already include three configurations beyond the simple sign paths. [Spin-network enumeration and explicit minimizing assignments](charged-results.txt) · [Spin networks and finite group Laplacians](https://doi.org/10.1103/PhysRevD.107.114513)

The limiting pair-energy ratio of two is correct for these sites, this graph and this transposition Laplacian. As a counterexample to group-only “Casimir scaling,” average the electric Laplacian over all five nonidentity group elements. Then both nontrivial irreps have the same cost $6/5$. Enumerating the same networks gives a shortest cost of $3(6/5)$ in **both** pair sectors. On a longer ladder, two separated local screening loops give an upper bound of eight standard-link costs for widely separated sources, so a distance-three coefficient alone cannot establish an asymptotic string tension.

The three static standards at vertices 0, 2 and 4 do have one minimum-energy irrep assignment. Three standard links meet at vertex 1, joining those three endpoints, and every other link is trivial. A sharp link-irrep read on the actual ground state gives this full Y configuration with probabilities **0.06896783** at $u=0.5$ and **0.99988741** at $u=10$. The three pairwise endpoint distances are all two. Half their sum equals the same three-link junction length, so the scalar energy here cannot alone select a Y law over a half-perimeter law. The unique electric assignment and its joint probability give a stronger claim specific to the stipulated graph and measurement.

**Disposition.** The gluelump sectors and both single-source energies survive, with a corrected weak-coupling necessity statement. The two- and three-standard finite-energy tables and their claimed total ranks fail. The leading strong-coupling pair ratio and Y-network assignment survive independently. Their physical identification outside this finite model is open. The supplied ZIP has SHA-256 291484da7d8df888f2792be3e75847175533d603e95af1c2cf54623427657aee. Both new scripts run independently of the ZIP with NumPy and SciPy. [Reduced and spin-network results](charged-results.txt) · [Full-link results](full-link-results.txt)
