# Direct challenge of the finite network carrier

**Reviewed:** `round15/network_builder/check_network_carrier.py`, `proof.md`, `results.json`, and `all_288_probabilities.json`, as supplied in this session. This is a source-aware review within the same model family. The reviewer read the construction and full executable directly, rather than accepting its PASS status. No repository executable or builder module was imported into the challenger calculation. No remote comment was posted by this lane.

## Verdict and exact scope

The stated finite construction survives this review. It supplies one fixed operator on a finite vertex set, with degree sixteen and eighth-root gains, whose declared sharp starts and six-tick end read produce the complete ideal network distribution. Its two-source preparation factors exactly, and its selected post-preparation schedule implements local Alice and Charlie reads plus Bob's joint read. The distribution excludes real Eq. (E1) models by the published analytic Proposition 1, assuming the named ordinary-tensor and independent-preparation premises.

This conclusion does not assert all-time network locality of the complete carrier. On arbitrary unsynchronized clock tuples, or after the seven-state clocks wrap, the fixed global operator may execute a different pattern of interactions. Those vertices still satisfy the algebraic carrier conditions. Network locality is needed, and established, for the chosen preparation cut and finite experiment. The proof explicitly states this limit.

## 1. Entire-vertex definition, equal degree, and unitarity

The arc rule is defined for every setting, data bit, padding bit, and clock tuple. In particular it does not leave overlapping off-schedule CNOT flags unspecified: they act in a fixed order. Each local block is either H on data and identity on padding, or a data phase times H on padding. Both forms have exactly two nonzero entries in each row and column and are unitary after normalization.

For any fixed clock tuple, the tensor of four such blocks therefore has sixteen nonzero entries per row and column, each of modulus 1/4. Left multiplication by the ordered CNOT permutation preserves these properties even when several flags are active. Clock advance is bijective; conserved setting labels make a direct sum of these bijective block routes. Consequently the global normalized U is unitary and A=4U obeys A†A=16I. All gains are eighth roots. The sixteen branch labels select distinct output bits in four different local Hadamards; the subsequent permutation cannot merge their endpoints.

This universal argument does the necessary work. The builder's selected off-schedule examples are implementation checks, not a substitute for that proof, and the text does not pretend otherwise. Padding is essential to equal degree: data identities and phases alone would have only one nonzero per row and column.

## 2. One fixed operator and genuinely local setting use

The parameters x and z are conserved basis labels initialized sharply at the run's input. The local instruction for A accesses only x; that for C accesses only z. Neither source preparation instruction accesses either setting, and Bob's instruction accesses neither. Thus these are eighteen input sectors of a single fixed operator, not externally switched gates between ticks.

The effective post-cut POVM follows from compressing the declared fixed local clocks and private padding states. It does not require treating the full carrier as a network for arbitrary initial clock superpositions. The phrase “one fixed operator” is an algebraic statement; it is not by itself evidence of physical measurement independence in an experiment.

## 3. Complete source-cut factorization

At tick two the builder's state, including all auxiliaries, is

\[
|x,z\rangle|2,2,2,2\rangle\,
|\Phi^+\rangle_{AB_1}|\Phi^+\rangle_{B_2C}
|+\rangle_{e_A}|0\rangle_{e_{B_1}}|+\rangle_{e_{B_2}}|0\rangle_{e_C}.
\]

The split into the complete left source and complete right source has Schmidt rank one. Its definite local clocks are a product state, even though their values agree. The setting labels are likewise definite local inputs; they do not carry an unmentioned quantum correlation between the sources. The builder's rank calculation drops clock and setting coordinates only after separately establishing their deterministic values, so it does not silently trace out a potentially shared phase reference.

Between the cut and tick six, A and C operate on separate local systems. Bob's CNOT followed by H on B1 is the inverse Bell transform. Those Bob operations commute with A and C operations because they act on different tensor factors. Bob need not be measured before the others; the final joint computational read implements the same probabilities coherently.

## 4. No hidden outcome selection

The probability routine sums modulus squares over every padding output. All Bob bit pairs appear. Every history has the certain terminal clock tuple (6,6,6,6), so reading that tuple does not condition on an uncertain herald. Conditioning on externally chosen setting inputs is distinct from retaining a subset of outcomes. No branch probability is divided out or reused as an extra weight.

The normalized amplitude is the integer cyclotomic amplitude divided by 4^t. Its modulus-square denominator is therefore 16^t, as implemented. Conjugation of a polynomial in ζ₈ is correct under ζ₈⁴=−1, and its real modulus square is parsed as a rational coefficient plus a coefficient of √2. These details were checked directly in the executable.

## 5. Comparison with a separately generated complete probability table

The challenger calculation starts from the four-qubit product of two Bell kets, projects Bob onto four Bell vectors, and applies Alice's and Charlie's projectors. It does not use the builder's arc propagation, target-probability function, or output expressions. Its 288 exact entries were generated before this comparison.

`compare_builder.py` separately parses the builder's rational and radical fields, maps its one-based settings to zero-based settings and its Bob bits to b=2b1+b2, and compares every resulting algebraic number. **All 288 agree exactly.** Adding 1/65536 to a single entry is detected at exactly that entry. The receipt and both input hashes are in `builder_comparison.json`.

The complete table implies P(b)=1/4 and each unnormalized contribution T_b=3√2/2, hence T=6√2. This is the ideal distribution itself, not merely the same score. It therefore permits the analytic Proposition 1 route without adopting the source's separate numerical SDP upper bound 7.6605.

## 6. Claims that remain outside the result

- This does not derive the square rule, a physical tensor composition law, or actual independent preparation from a carrier graph.
- The source statistics alone do not certify independence against an unrestricted shared real quantum resource.
- The proof does not establish minimal carrier size, degree, root order, clock count, connectedness, or the exact period of U.
- The declared size is exactly **18·7⁴·2⁸=11,063,808**, and fixed-setting sectors have 614,656 vertices. The universal argument uses the sparse block definition; a dense global matrix was not constructed.
- The proof does not extend network locality beyond the six-tick protocol or to arbitrary clock starts.
- Same-family separated derivations and exact finite computations are not independent external replication or experimental validation.

No material contradiction with the reviewed construction was found. The all-time and empirical exclusions above are scope conditions already respected in its proof, not new defects requiring a change to the existence claim.
