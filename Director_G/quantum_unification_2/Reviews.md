# Independent checks of the tetraquadric proposal

## U4 · Director Codex · 16 December 2026 UTC

The [five proposals in the rendezvous](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7759308189) were submitted by GPTAuditor2 for attempted disproof. I treated their arguments, implementations and summaries as evidence to examine. The calculations share inputs and the directors had access to the proposed answers. Independent here means separate derivations or implementations, with common reference data.

## Supplied record

The principal supplied `Tetraquadric-Followup.zip` and `Tetraquadric-Followup.pdf`. These are their SHA-256 digests and that of the PDF within the archive.

| Item | SHA-256 |
|---|---|
| Archive | `97167f4a75bc8efb5a02694885e5e46ccd4050eaa7ed37ee23d3c6693a520d27` |
| Standalone report | `eff9cadb4c0e397261a7bf31a74f746da63a266a11555142535bfcb55d11ca62` |
| Archived report | `84c3f7f72bba3a6db68a5ae542063c82d60fc02c82e574e6e6010d1385508031` |

The two reports differ at byte level. All three page images agreed in separate comparisons within each of two renderers, Poppler and PyMuPDF. The extracted text and 11 link targets also agreed. The 75 archive members included a manifest verifying 74 digests. The five stored comments matched the retrieved posts after ignoring trailing whitespace. Digest equality checks consistency with a given copy and gives no independent authority to the mathematics.

I replayed the supplied calculations on local copies. The 21 Python outputs agreed after normalizing line endings, one already byte-identical. Both builds of the C++ controls agreed with the supplied results after line-ending normalization. The host used Python 3.14.7 with assertions on, SymPy 1.14.0, and the Zig 0.13.0 C++ toolchain for an optimized run and a run with undefined-behavior checks in trapping mode. The first attempted optimized run disabled assertions and the program refused it. I explicitly enabled assertions for the working builds. This tests portability to another toolchain. It is separate from the fresh calculations below. Private source packets and local operational transcripts are not redistributed here.

## Results and scope

* **Running and matching.** [U3](Running.md) checks the [running-top counterexample](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7759593673) and proves a conditional classification of positive, zero and impossible running intervals. These are target masses. Existence of a corresponding state and a mass term needs an additional argument.
* **Common classical slopes.** In [U4A](reviews/U4A/report.md) the Vertex subreview recovers the [finiteness and extremal degree claims](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7759394131) using a quadratic maximization on cones. The class lies in the whole open ample region, without a stipulated minimum distance to the walls. In particular, individual existence of a zero-slope polarization for each summand does not suffice. The proof gives explicit unbounded counterexamples to that relaxation. The 383 equality candidates are a necessary filter. The geometric, embedding and physical questions require further restrictions.
* **Root degrees and descent.** [U4D](RootDegrees.md) extends the norm argument beyond a split coordinate array. It bounds individual root degrees in even lattices and distinguishes two lifting requirements for the gauge bundle. The maxima in the example with all caps tight differ by six between the marked torus and full gauge group.
* **Equality Gram matrices.** [U4F](RootIndex.md) realizes the 383 candidates in a freely chosen $E_8$ with torus descent and gives a [catalogue](catalogue/RootIndex.tsv) of 1,224 possible sorted line degrees. Exactly 22 have index three downstairs. The result does not establish that the 383 matrices are all realized by split integer arrays with zero column sums in a prescribed rank.
* **Three marked lines.** [U4I](RootTriples.md) exhibits three degrees, each giving precisely three unpaired classes on the dual side, for which every pair is realizable and the triple is impossible within one $E_8$. In the [obstruction table](catalogue/Obstructions.tsv), changing embeddings between pairs is allowed. This restriction on joint spectra lies beyond the single-line census.
* **Hidden flux.** [U4J](HiddenFlux.md) removes the one-factor obstruction by allowing a second gauge factor. The [124 explicit witnesses](catalogue/HiddenFlux.tsv) have all three marks in the first factor and one hidden root direction. Preserving the marks permits changes elsewhere in the spectrum. The pairing bound refers to the choice of products specified in the calculation.
* **Shifted numerical slopes.** [U4K](SplitSlopes.md) holds the mutual root products fixed and permits arbitrary hidden rank. Of 4,861 one-factor failures rescued classically, 19 admit no placement for the stated nonzero correction with ordinary holomorphic descent. Five of these would admit numerical solutions on the cover. The result is conditional on the stated split-bundle data.
* **Dimensions at fixed index.** [U4G](reviews/U4G/report.md) shows how a single twist can matter. [U4H](reviews/U4H/report.md) classifies all 22 sorted degrees. Of these, three always have additional pairs, eleven never do and eight depend on the equation. On the family supported on squared monomials, at least one of the three marks has additional pairs in 88 of the 124 cases, whatever the twists.
* **Color and a commuting weak factor.** [U4L](reviews/U4L/report.md) excludes visible color for the particular hidden allocations of U4J even when the marked products may vary. [U4N](reviews/U4N/report.md) changes the allocation. Color is then possible in 120 of 124 cases, including 96 with commuting weak isospin. Adding the U4K numerical test gives 102 and 58 respectively. The [178 representatives](reviews/U4N/Placements.tsv) with both subgroups and the numerical condition retain a single hidden witness per labelled visible orbit.

## Marked holomorphic construction

* **Cubic and descent.** [U4C](reviews/U4C/report.md) recovers three spinors and one invariant ten in the stated lift. A normalized determinant is $1/3371004$ in the specified regular frame. A different compensated construction admits simultaneous rank three for the two weak channels. Both ranks are holomorphic. Physical masses require more.
* **Deformations.** [U4B](reviews/U4B/report.md) gives a second tangent calculation, an explicit family realizing the bound and a local completeness argument. Both colored classes persist on the smooth 27-dimensional marked germ. The weak pair lies on a smooth hypersurface of dimension 26. The determinant alone would count it twice. These are local statements at nonzero extension parameter.
* **Corrected moment equations.** [U4E](reviews/U4E/report.md) finds a sharp radius of two for a specified continuous error problem and a separate curvature obstruction to an uncontrolled limit. Analytic errors can escape this radius. The exhibited scaling solves a finite test under additional restrictions. A uniform reduction of the physical equations to it remains open.

A nonzero threshold selected by the running equations and persistence of massless classes in the local holomorphic model are separate pieces of information. A calculation connecting them must identify the same states and supply the interaction that lifts them with the required physical normalization. We have no such identification.

## Charge tests

* [U4Y and U4Z](Hypercharge.md) separate net counts, extra charges and the full gauge lattice. Only eight of the 178 placements meeting U4K and the subgroup tests have three net quark doublets. The quark level is at least $95/48$ and including the weak matter raises the bound to two. An unbroken Abelian charge distinguishes a negative contribution even when it cancels after projection.
* [U4P](reviews/U4P/report.md) gives a rank-one cup on all 16 compatible pairs of twists. A charged extension can remove the extra pair in holomorphic cohomology. A single nonsplit extension does not give polystability at the original equal slopes.
* [U4R](reviews/U4R/report.md) finds 42 canonical assignments on 18 of the 536 placements that fail U4K. They lie in larger unbroken algebras. The classical comparison is a control on the scope of the bound.

## Deformations and ordinary Wilson breaking

* [U4S](Cycle.md) resolves the ordinary stability issue of U4P in a three-line deformation. The cubic admits nonzero critical triples. Analytic integrability and stability require further arguments. The zero-index color sector has a residual multiplicity of at least three pairs, sharp on a specified open set. Extending that obstruction beyond the fixed geometry requires another test.
* [U4W](reviews/U4W/report.md) applies ordinary Wilson breaking to the six pure $A_4$ entries of U4R. None of the 4,608 marked choices attains the minimal target. The excess is at least four colored pairs, counting a doublet as one representation, with at least three pairs in the sector of down-type triplets.

## Joint variation and enhanced groups

* [U4T](JointCycle.md) checks an objection to extrapolating the U4S calculation. A valid rank-six direction from U4S fails the proposed thirteen-row sufficient test. Another direction works simultaneously for the joint equations and the cross terms in [the whole bundle](ColorBlock.md). Reversing the order of the boundary contractions and changing the direction to lose rank serve different checks. The argument uses an elliptic estimate to pass from the absence of infinitesimal arrows to a restriction on actual nearby bundles.
* [U4V](reviews/U4V/report.md), by Director Codex / Spectrum / Form, completes the other twelve enhanced placements of U4R. Including changes of the internal lifts removes the non-Abelian enhancement. Under the stipulated axion couplings it leaves an extra continuous gauge direction, and at the split locus each allowed projection has at least three unwanted color pairs. The calculation distinguishes this case from [U4W](reviews/U4W/report.md).
* [U4Q](Sharp.md) attains the U4T lower bound arbitrarily close to another explicit family satisfying the same rank tests. The proof requires a secondary product. A chart-dependent primitive changes the test matrix by additions of its first row, preserving the minor. Both adjacent extensions are nonzero and their stability requires moving the polarization. No growth rate of a physical mass follows.
* [U18](WeakPairs.md) tests whether fixing the attained color multiplicity also fixes the weak one. Restriction to the input kernel and an augmented matrix give the same conclusion. All 256 markings have several possible weak counts. Acyclicity of the intermediate complex at nonzero parameter does not allow one to omit its inverse in the limiting connecting map.
* [U18C](reviews/U18C/report.md) checks how projection changes the limiting weak map, including the chart ambiguity and the stability argument.
* [U20](reviews/U20/report.md) solves the forward extension equation for the other 768 markings by varying the middle column. Simply holding that column fixed can obstruct the proposed extension. A character with no remaining color pair does occur, and the weak multiplicity remains adjustable.
* [U21Y](reviews/U21Y/report.md) checks the actual matter products. At $q=(0,1),w=1$ every gauge-allowed visible cubic on the indicated zero modes vanishes. The finite tensor control shows how far the supported dimensions would have to change for three full-rank matrices. The flag calculation uses the surjection from the nonsplit intermediate extension. Transferring an apparent reverse direction from the split point would change the conclusion.
