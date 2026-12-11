# What changes when the walker keeps a color partner at the root?

**Candidate model.** The background is a classical distribution on three independent, rooted S₃ holonomies. It remains fixed during a shot. The probes carry the two-dimensional real standard representation. An ordinary color-trace interferometer needs a word of length six to identify all 49 orbit populations. This review adds a specified gauge-invariant preparation and compares three detector designs. A traversal is one use of an entire generator loop. These are model controls; access to a quantum memory and the joint measurements is a separate physical assumption. [Baseline and six-traversal obstruction](mixture_reconstruction.md) · [Finite-group gauge Hilbert space](https://arxiv.org/abs/2301.12224)

| Record retained from one preparation | Settings in the indicated panel | Longest sequence of generator traversals per shot for full reconstruction |
|---|---:|---:|
| Mean standard character of one word | 48 binary settings | 6 |
| Conjugacy-class probabilities of one word, inferred from one color pair | 41 three-outcome settings | 5 |
| One pair per generator, with a joint orbit-valued readout | 1 setting, 49 outcomes | 3 total |

The setting counts compare ideal probability distributions. In all three protocols, estimating populations requires repeated preparations. The final row trades two additional pairs and a joint measurement for shorter paths.

## A three-traversal parity measurement

Prepare the invariant state |I⟩⟩/√2 of a traveling color and a dual color held at the root. After a word with holonomy g, their normalized state is the vectorized matrix ρ(g)/√2. Root gauge changes act by conjugation on that matrix. The Hilbert–Schmidt inner product splits the four-dimensional space into three invariant subspaces: the identity line, the antisymmetric line spanned by a quarter-turn matrix J, and the two-dimensional symmetric traceless subspace. In the stated order, the projection probabilities are

| Holonomy class | Identity line | Antisymmetric line | Symmetric traceless |
|---|---:|---:|---:|
| Identity | 1 | 0 | 0 |
| Nontrivial rotation | ¼ | ¾ | 0 |
| Reflection | 0 | 0 | 1 |

In particular, measuring the final word abc detects the product of the three permutation signs exactly in one ideal shot. It separates the two parity-conditioned ensembles for which every ordinary word of length five or less has identical mean standard character. The identity and a nontrivial rotation have overlapping outcomes, but their ensemble proportions can be recovered by linear inversion. The probe does not require an externally oriented color axis. [Lean check of the three projectors and their probabilities](partner_audit/S3Color.lean) · [Entangled probes for discriminating operations](https://doi.org/10.1103/PhysRevLett.87.270404)

For the one-pair protocol, exact ranks of the full-class word data through successive length cutoffs 0 through 5 are 1, 7, 16, 30, 45 and 49, including normalization. The sign of any word is one of eight subset parity functions, and these span only eight dimensions including the constant. Even granting all eight in advance leaves at least 41 independent standard-character settings to collect. An explicit 41-word panel attains the bound. A length-four obstruction different from the original parity example is given by two densities relative to uniform triples, 1 ± sgn(a)sgn(b)χ(c)/2. All sign-word means coincide. In a standard word of length at most four, either c is absent or a or b occurs at most once, giving zero contrast by the signed-matrix cancellation. The length-five word a²b²c separates the two standard means by ¼. [Exact panel and rank replay](partner_audit/ranks.py)

## Noise and single-shot limits

**Preparation noise control.** Mix the ideal pair with the maximally mixed four-dimensional state, with ideal fraction v. At equal prior odds, classifying the two total-parity ensembles from the returned pair now succeeds with probability (1+v)/2. The earlier six-traversal binary bright-port experiment succeeds with probability 9/16 at ideal path visibility. Thus v>1/8 is sufficient for the partner protocol to win this specific single-shot comparison. The assumed noise acts on pair preparation only. PCP-OS computed the class sectors and success rates; independent four-dimensional density matrices reproduced all 136 reported numbers to the displayed part per million. [Guest source and receipt](partner_plot)

![Single-shot success as the stored color pair loses purity](partner_plot/partner_success.svg)

**Single-shot limit.** Even with an arbitrary ancilla, one unconditional use of the standard representation cannot perfectly separate identity from a rotation: the Hermitian part of a nontrivial rotation is −I/2, so the real overlap of their output vectors is fixed at −1/2. With two coherent uses of the same holonomy, the tensor square contains trivial, sign and standard representations. Purify a probe with sector weights 1/6, 1/6 and 4/6 and a maximally mixed marginal within each sector. The normalized overlap for a relative label k is [1+sgn(k)+2χ(k)]/6, which vanishes for k≠e. Grouping the six orthogonal output labels by conjugacy class gives an invariant one-shot detector. This two-query control serves a different task than recovering ensemble frequencies by inversion.

## Reconstructing all orbit populations from three traversals

Use three invariant pairs on the **same** field preparation, and send one traveling partner through each generator once. For one returned pair define six positive effects E_h=(2/3)|h⟩⟨h|, where |h⟩ denotes the normalized vectorization of ρ(h). The three even vectors occupy the identity/antisymmetric plane; the three odd vectors occupy the symmetric traceless plane. In each plane, the three rank-one projectors sum to 3I/2 (three equally spaced real directions). Thus the effects form a measurement. The conditional probabilities for an outcome h given the true label g are 2/3 if h=g, 1/6 for the other two elements of the same parity, and zero otherwise. This also follows from |⟨h|g⟩|²=χ(h⁻¹g)²/4.

Individual h labels depend on the choice of root frame. For the physical readout **sum the tensor-product effects over each simultaneous-conjugacy orbit of outcome tuples**. These summed effects are positive, add to the identity and are invariant under one common root gauge transformation. Summing over conjugacy independently for each generator would discard their relative reflection labels. The resulting 49-outcome measurement is specified mathematically; implementing it with native controls remains open.

Within each parity block the one-pair confusion matrix is T=I/2+ones(3,3)/6, with inverse 2I−ones(3,3)/3. At n loops the joint channel is its tensor power, including both parity blocks. It commutes with simultaneous conjugation, as does its inverse. Consequently it is invertible on conjugation-invariant distributions for every n. Lifting orbit probabilities uniformly to labeled tuples, applying the inverse, and summing back over orbits reconstructs the distribution. The [exact rational replay](root_partner.py) verifies the orbit-level inverses at n=1,2,3. Total absolute probability error in this inversion is bounded by (7/3)^n times the total absolute outcome error, since 7/3 is the maximum absolute column sum of T⁻¹. This bound uses a different error norm and a different detector from the earlier binary panel.

For fixed routes that interrogate individual generators, three traversals are necessary to distinguish all distributions on three loops: every strict subset has identical joint marginals in the two total-parity ensembles. This bound does not cover coherent superpositions of query addresses or additional access to the field. For arbitrary n the construction uses n traversals and n retained pairs; the detector outcomes grow with the number of gauge orbits. Coherence between distinct field configurations remains invisible to these magnetic measurements.
