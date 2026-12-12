# Five unrestricted spatial layers at eleven ticks

A seven-bit write-only XOR register passing the eleven-tick B5 vertex law must vary spatially on **at least six of the eight multi-plaquette layers**. All 56 choices of five unrestricted layers from 2 through 9 are excluded. A register varying on fewer layers also belongs to at least one of these 56 families. The argument uses the same signed path equations, last-tick marginal identity, folding order and nine-bit positive control as the [four-layer proof](four.md).

| Families | Certificate | Independent verification |
| ---: | --- | --- |
| 46 | Eight-dimensional forbidden subspace | Single-row integer closure excludes every nonzero member. |
| 8 | Eight-dimensional forbidden subspace with additional exclusions | 21 supplementary coset trees, totaling 61 checked nodes, complete or support the eight bases. |
| 2 | Width-seven contradiction | Explicit reverse unit propagation derives the empty clause in 9 and 30 additions. |

For the first 54 families the verifier recomputes the exclusions from the physical rows. Each supplementary tree assumes a specified mask is in the kernel. An imbalanced signed row then requires at least one opposite-sign coset. A node either exhausts all such choices recursively or proves their combined available magnitude is insufficient. Only closed trees enter the [archived bases and trees](five_layer_bases.json). The verifier then tests all 255 nonzero vectors for each basis. [Tree verifier](../verify_kernels.py)

## The two families requiring width information

For unrestricted layers (3, 4, 5, 6, 7) and (3, 4, 5, 7, 8), fix seven folded vectors whose 127 nonzero combinations the integer closure has excluded from the kernel. A seven-bit solution must map these vectors to an output basis. An invertible output change preserves kernel membership, so the verifier identifies those images with the seven unit bits. This step permits arbitrary seventh-bit solutions, including dependent images of other plaquettes.

Each remaining input signature has seven unknown output bits. XOR clauses impose linearity. A certified forbidden mask excludes one seven-bit image for its signature. A partial bit pattern can be forbidden when **every** seven-bit assignment completing it is already excluded, which the encoder checks by enumerating those assignments. For each signed row of reduced support at most five, further clauses forbid any assignment of its kernel indicators that produces a nonzero sum. These are necessary conditions for the physical laws. [Encoder and checked bases](five_cnf.py)

| Unrestricted layers | Variables | Clauses | Checked RUP additions |
| --- | ---: | ---: | ---: |
| 3, 4, 5, 6, 7 | 13,638 | 66,949 | 9 |
| 3, 4, 5, 7, 8 | 17,158 | 82,388 | 30 |

The two gzip-compressed LRAT files total 1,166 bytes. Each contains only clause additions with explicit unit-propagation hints. CaDiCaL 1.9.5 generated the discovery proofs, drat-trim elaborated them in strict RUP mode, and the upstream lrat-check accepted both final chains. The standard-library checker regenerates both clause sets and verifies each archived hint. [Proofs](five_layer_proofs) · [LRAT primary paper](https://arxiv.org/abs/1612.02353) · [Upstream checker](https://github.com/marijnheule/drat-trim/blob/2e3b2dc0ecf938addbd779d42877b6ed69d9a985/lrat-check.c)

There is a structural reason to use width information in these two families. Each has exactly eight eight-dimensional subspaces lying wholly inside its active folded masks. For every such subspace, the archive supplies a higher-width passing quotient register that kills at least one member. Outside the active masks, quotienting by a single inactive direction itself passes. Thus no unconditional eight-dimensional forbidden subspace exists in either family. The seven-dimensional basis and width-conditioned argument together establish their lower bound. [Passing kernels](five_flat_limits.json) · [Echelon enumeration](../subspace_census.py)

## Replay

The first command checks all 56 exclusions, and the second independently checks the structural limit for the final two. An individual case can emit a DIMACS file for an external proof checker.

~~~sh
python -IB check_five.py --workers 4
python -IB check_five.py --flat-limits-only
python -IB check_five.py --case 3 4 5 6 7 --emit-cnf replay
~~~

Each reported conclusion applies to its stated folding assumption and to the specified eleven-step vertex read. [Portable checker](check_five.py) · [Unrestricted eleven-step status](../README.md)
