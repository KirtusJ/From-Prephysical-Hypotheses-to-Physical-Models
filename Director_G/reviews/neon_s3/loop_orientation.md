# Which based-loop measurements identify an S₃ field?

**Candidate model and scope.** Consider one reproducibly prepared, definite configuration (or one definite gauge orbit) on a connected graph. Fix a spanning tree and transport the labeled fundamental loops to one root. The remaining labels are group elements modulo one simultaneous conjugation. For nonfundamental loops with relations, apply the result just to the allowed tuples. A dynamical quantum gauge state requires an additional coherence test below. [Program's earlier tree-gauge analysis](single_source.md) · [Finite-group lattice gauge theory](https://arxiv.org/abs/2301.12224) · [Wilson-loop reconstruction background](https://doi.org/10.1103/PhysRevD.24.2160)

**Readout.** In the standard two-dimensional representation, the character χ is 2 on the identity, 0 on reflections, and −1 on nonidentity rotations. A balanced interferometer with color state I/2, a calibrated reference, and a word W in one arm gives bright-port probability 1/2 + cos(β) χ(W)/4, where β is the analyzer phase. A comparison of two paths gives χ(gᵢ⁻¹gⱼ). An ordered word uses group-matrix order, so the rightmost factor acts first. These are stipulated routing and reference controls.

## One additional ordered measurement suffices

The individual characters and all pair comparisons determine the labeled tuple up to simultaneous conjugation and componentwise inversion. **Exactly two gauge orbits remain if and only if there are two distinct reflections and at least one nonidentity rotation.** In that case select two such reflections a,b and any such rotation c. One reading of χ(abc) identifies the orbit.

To see this, the singles identify the types. Within either nonidentity type, pair comparisons distinguish equal from unequal elements. Cross-type pairs of a reflection and a rotation always yield a reflection. The data thus leave a permutation of the three reflection names and, independently, an exchange of the two rotation names. Conjugation acts as every permutation of the reflections, with odd permutations reversing the rotations. Componentwise inversion supplies the extra, independent reversal. With at most one observed reflection either parity can realize the required relabeling; with two distinct reflections the parity is fixed. If a rotation is also present, its two candidate orientations now matter. The product ab is a nonidentity rotation, so exactly one of abc and abc⁻¹ is the identity. The corresponding characters are 2 and −1. This is an exact-data identifiability statement; repeated measurements are needed to estimate an actual detector probability.

With three fundamental loops there are 49 gauge orbits and 46 single-and-pair signatures. With two loops the corresponding counts are 11 and 11. The three-loop witness therefore requires more independent loops than the earlier two-loop ladder; commuting flat torus windings also exclude its two distinct reflections. [Earlier torus calculation](torus.md)

## A falsifiable pair and order control

Take r³=s²=e and srs=r⁻¹. Compare the tuples A=(s,rs,r) and B=(s,rs,r⁻¹). At β=0:

| Probe | A | B |
|---|---:|---:|
| Single loops, in order | ½, ½, ¼ | ½, ½, ¼ |
| Differences for pairs (1,2), (1,3), (2,3) | ¼, ½, ½ | ¼, ½, ½ |
| abc | 1 | ¼ |
| bac | ¼ | 1 |

Reversing the order of the first two loops interchanges the outputs. At β=π/2 every entry is ½; that analyzer setting by itself loses the distinction. PCP-OS evaluated all eight words at 24 phases for both tuples. The [independent matrix simulation](loop_plot/reference.py) reproduced all 384 values to one displayed part per million. [Guest source and receipt](loop_plot)

![S3 single, pair and ordered loop readouts](loop_plot/s3_readouts.svg)

## What survives for quantum states

Let |A⟩ and |B⟩ be the normalized uniform sums over the two gauge orbits. Every magnetic word character acts diagonally on link configurations. Hence the normalized plus and minus superpositions of these orbit states and their equal incoherent mixture give the same statistics for every magnetic word, including abc. The triple-word test distinguishes the two *definite* configurations; it cannot measure the off-diagonal matrix element of their superposition.

A gauge-invariant electric operation can expose it. On the third fundamental link let L denote left translation and set Π=(I+Lᵣ+Lᵣ⁻¹)/3. This is the orthogonal projector onto invariants of the normal order-three subgroup, so I−2Π is a unitary reflection that commutes with the gauge actions at both ends. Apply it, then test whether the third rooted holonomy is the identity. In the basis formed by the orbit states A, B and C=(s,rs,e), the projector has all entries 1/3: at fixed first two reflections the translations cycle the three possible third entries. The identity-loop probabilities after the pulse are **8/9, 0 and 4/9** for the plus superposition, minus superposition and mixture respectively. This calculation assumes access to that electric pulse. A calibrated probability of this one observable suffices for these three hypotheses; arbitrary mixed-state tomography would require more information.

**Verification.** [Lean 4](S3Loops.lean) checks the character table comparisons, completion of partial reflection matchings, conjugation/inversion symmetries, and separation by the ordered triple. The classification for arbitrary list length follows from the relabeling argument above. The [independent permutation replay](loop_orientation.py) exhausts all labeled tuples through length four and computes the electric-pulse probabilities using exact rational arithmetic.
