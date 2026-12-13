# How many loop traversals identify a mixture of S₃ gauge fields?

**Disposition.** For three independent based loops on a graph, a panel of 48 standard-character expectations identifies an arbitrary distribution on the 49 simultaneous-conjugacy orbits. The longest word uses six generator traversals. Both numbers are minimal when each setting returns the mean of a single word from a newly prepared field. The [earlier three-loop discriminator](loop_orientation.md) assumed a repeatable definite orbit. Averaging over fresh samples changes the inverse problem.

**Stipulations.** The same classical distribution supplies each preparation. During one interrogation its configuration is fixed, including repeated visits to a loop. The three loops share a base point; inverses are available. Each letter counts a traversal of one entire generator loop, regardless of its geometric length. With maximally mixed standard-representation color, a balanced calibrated reference at analyzer phase zero gives P=½+E[χ(w)]/4. The populations can also describe the diagonal of a quantum state in the pure-gauge orbit basis. These reads cannot recover off-diagonal coherence. [Finite-group gauge-invariant Hilbert space](https://arxiv.org/abs/2301.12224)

## Why five traversals can fail

Draw three independent uniform elements a,b,c of S₃. Prepare one ensemble conditioned on the product of their permutation signs being positive and the other conditioned on its being negative. Both occupy 108 labeled triples. Conjugation preserves parity, so their orbit distributions have disjoint support.

In any word of length at most five, some generator occurs at most once. If it is absent, summing its sign gives zero. If it occurs once, even as an inverse, its signed standard-representation matrix average is zero. This follows because the average rotation matrix over the three even elements is zero, as is the average reflection matrix over the three odd elements. The other matrices in the word can stand on either side without affecting the cancellation. Therefore the two ensembles agree on every such character mean.

Squaring a uniform odd element always gives identity. Squaring a uniform even element leaves it uniform on the three rotations, whose standard matrices average to zero. Conditional on the three parity labels, the variables are independent. Hence the only contribution to E[χ(a²b²c²)] comes from three odd labels. Their weight is zero in the positive ensemble and ¼ in the negative ensemble, where χ(e)=2. **The bright-port probabilities are ½ and ⅝.**

The same construction on n independent generators rules out any universal length cutoff below 2n for arbitrary mixtures. For the product of n squares, only the all-odd pattern contributes. Its conditional probability is 2^(1−n) in one ensemble and zero in the other, making the bright-port contrast 2^(−n). This gives a lower bound for general n; the matching upper bound below was checked for n=3.

## Reconstructing the full distribution

Form the integer matrix with one row per word and one column per gauge orbit. Each entry is the standard character for that orbit's representative. The constant row is known from normalization. Exact elimination gives the following cumulative ranks.

| Maximum generator traversals | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Rank including normalization | 1 | 4 | 13 | 26 | 44 | 48 | 49 |

At length five there is exactly one missing population contrast, witnessed by the parity-conditioned ensembles. A panel with 47 shorter settings and just one length-six setting, aabbcc, suffices. The distribution simplex has dimension 48, so fewer than 48 scalar linear measurements leave a nonzero direction of ambiguity around its interior. The [measurement list and inversion](mixture_panel.py) run on exact rational inputs. As a positive control they recover all 49 entries of a distribution with weights proportional to 1,…,49. The independently evaluated character matrix has nonzero determinant 137192441912324400667298764161024 in the specified ordering. This is exact identifiability; the number of repetitions required at finite precision depends on sampling error and inversion conditioning.

**Sensitivity.** For the stated panel and exact normalization, the maximum absolute row sum of the inverse map from bright probabilities to populations is 1765/18. If every bright rate is within ε of its exact value, the raw linear reconstruction can therefore err by up to about 98.06ε on an individual population. This bound concerns this panel and inversion method. It exposes a practical cost even though identifiability is exact.

**Replay.** The [enumeration](mixture_audit/ranks.py) retains one representative of each distinct group-valued evaluation across all gauge orbits; identical evaluations have identical continuations. It checks integer nullspace witnesses against all character rows at each depth. [Lean](mixture_audit/S3Mixture.lean) proves the zero signed sum for a scarce generator in every short signed word, and verifies both sector sizes and the length-six readout. Group-character orthogonality provides the general representation-theoretic context. [Etingof et al., §4](https://math.mit.edu/~etingof/reprbook.pdf)

PCP-OS independently enumerated all 9,331 literal words through length five, including the empty word. Both parity ensembles had identical averages for every one. All 48 displayed probabilities for the length-six phase scan agreed with an integer-matrix host replay to the displayed part per million. [Guest code and measured receipt](mixture_plot)

![Parity-conditioned ensembles under the six-traversal loop measurement](mixture_plot/product_mixture.svg)
