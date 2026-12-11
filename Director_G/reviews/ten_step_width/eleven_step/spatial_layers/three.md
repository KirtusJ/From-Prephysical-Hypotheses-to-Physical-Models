# Three unrestricted spatial layers

A seven-bit write-only XOR register that passes the eleven-tick B5 **vertex** test must vary spatially on at least **four temporal plaquette layers**. The argument covers the 56 choices of three layers from 2 through 9. A layer of index 1 contains only one plaquette. Any register with fewer than three nonuniform layers belongs to one of these classes as well. The [two-layer argument](README.md) remains independently replayable. The unrestricted minimum continues to be either seven or eight.

## Six independent time coordinates

Within each of the 56 classes, group the 16,690 signed Fourier equations by one parity bit at each uniform layer and the individual plaquette bits at each exceptional layer. Sign-definite row elimination excludes every one of the 63 nonzero signatures supported on the six uniform layers. The seven-bit map must therefore be injective on their span.

Choose an output basis so the six uniform-layer images are the first six unit vectors. For an exceptional-layer signature u, write its output as six low bits and one high bit h(u). Both parts are linear in u. Let D(u) contain each six-bit value a for which the combined signature (a,u) has survived sign peeling. Whenever h(u)=0, the low image of u must belong to D(u).

An empty D(u) requires h(u)=1. Whenever the pairwise XORs of D(u) and D(v) are disjoint from D(u XOR v), at least one of h(u), h(v) must be 1. The checker solves these necessary conditions by branching on individual affine equations over GF(2) and reducing each branch by Gaussian elimination. They already rule out 44 layer triples. The same decision procedure agrees with exhaustive enumeration on all 16,384 subsets of the seven single-vector and seven line conditions in three input bits.

## Twelve finite refutations

For the twelve surviving high-bit queries, encode each exceptional signature as seven Boolean output bits. XOR clauses tie its value to the values on the exceptional plaquettes that form it. For each forbidden signature (a,u), forbid the seven-bit value (a,0) for the image of u. For each remaining signed equation involving at most five distinct signatures, introduce indicators equivalent to their respective images equaling (a,0) and forbid every indicator assignment with nonzero signed sum. Omitting longer equations weakens the necessary conditions. An unsatisfiable instance still refutes the full model. The number of variables ranges from 2,147 to 4,521 and each of the twelve instances has fewer than 38,000 clauses.

Each archived proof derives the empty clause by reverse unit propagation. To check a proposed clause, the program assumes its negation and follows the listed clause indices. Each referenced clause must give a new forced literal or end with a contradiction. The twelve proofs contain 16,538 verified additions in total and occupy 1,128,938 gzip-compressed bytes. Producing them used CaDiCaL 1.9.5 from python-sat 1.9.dev25, followed by drat-trim in strict RUP mode to elaborate explicit LRAT hints. The standard-library replay regenerates the clauses and checks all twelve proofs directly from those hints. [LRAT format](https://arxiv.org/abs/1612.02353) · [Independent LRAT checker](https://github.com/marijnheule/drat-trim/blob/2e3b2dc0ecf938addbd779d42877b6ed69d9a985/lrat-check.c)

## Replay

Run from this directory with Python 3.10 or later. The first command verifies the two physical path constructions coefficient by coefficient. The second performs all 56 three-layer checks and validates the stored proof hints.

~~~sh
python -IB check.py
python -IB check_three.py
~~~

To independently check an individual proof using the upstream lrat-check executable, emit the exact CNF, decompress its archived proof, then run the external checker. The following example uses layers 3, 5 and 7.

~~~sh
python -IB check_three.py --case 3 5 7 --emit-cnf replay
python -c "import gzip, pathlib; p=pathlib.Path('replay/3-5-7.lrat'); p.write_bytes(gzip.decompress(pathlib.Path('three_layer_proofs/3-5-7.lrat.gz').read_bytes()))"
lrat-check replay/3-5-7.cnf replay/3-5-7.lrat
~~~

The same command with other individual layer indices checks another case. The affine cases require no CNF. [Portable verifier](check_three.py) · [Recorded output](three_replay.txt) · [Twelve certificates](three_layer_proofs/)

The upstream checker at commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985` independently accepted all twelve archived proof chains. Truncating the 3,5,7 proof immediately before the empty clause made that checker reject it. [Upstream checker output](upstream_lrat.txt)
