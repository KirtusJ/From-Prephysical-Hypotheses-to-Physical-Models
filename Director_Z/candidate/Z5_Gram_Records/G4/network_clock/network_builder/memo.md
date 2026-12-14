# Builder result: the clocked independent-source network exists inside the stipulated class

**Result.** The explicit construction in `proof.md` and `check_network_carrier.py` fills the finite homogeneous-carrier gap in the pinned Z5 O1 network route. With eighth-root gains and constant degree sixteen, one fixed operator prepares two independent Bell sources and implements the three Alice observables, Bob's Bell read and six Charlie bisectors. At tick six, its complete end distribution equals Renou et al.'s ideal distribution for all **eighteen settings and sixteen outcomes**. The score is exactly **T=6√2**.

The result does not require the numerical real-network bound 7.6605 for its qualitative comparison: it realizes the **full ideal distribution**, to which Renou's analytic Proposition 1 applies under its source-composition and measurement assumptions. That source theorem is being reviewed in the separate challenger lane; this builder does not silently substitute it with the scalar score alone.

## What was constructed

Each of four data qubits has a private padding qubit and a local seven-state deterministic clock. A degree-one phase or identity data operation is padded by a Hadamard on that private qubit. A data Hadamard leaves its padding qubit alone. Four such disjoint local blocks give degree sixteen. An ordered product of conditional CNOT permutations then performs the two source preparations and Bob's later Bell read. The clock increment is a permutation.

The full step includes conserved local setting labels initialized externally. It is therefore **one fixed U for all eighteen settings**, with A=4U and A†A=16I. The graph contains 11,063,808 vertices, or 614,656 per fixed-setting sector. An exact arc formula defines it on all vertices and all clock tuples; no enormous dense matrix is materialized. Its class membership is proved blockwise for every clock tuple, not inferred from the sharp-start orbit or sampled columns.

The source cut is after two ticks. The complete state factors into Bell_AB1, Bell_B2C, and local pure clocks/padding, independently of both setting labels. Bob's source-connecting CNOT occurs only after that cut. Subsequent operations are local to Alice, Bob and Charlie through the specified end time. All Bob outcomes and all padding outcomes are retained. The clock endpoint has probability one, so no clock-success filter is used.

## Exact verification

The fresh program passed **91 predicates**. It imports no repository executable. It verifies the gate words and local blocks exactly and propagates the carrier arcs using integer coefficients in Z[ζ₈]. The output file `all_288_probabilities.json` contains every probability, represented as a rational plus a rational multiple of √2.

Each Bob outcome has probability 1/4. The four **unnormalized** Eq. (E3) contributions are 3√2/2 each. Nearby adverse constructions fail as intended:

- Remove the right Bell-source CNOT: T=0.
- Remove the eighth-root rotations: T=6.
- Add a cross-source CNOT before the cut: source-cut Schmidt rank changes from one to two.
- Remove required padding: the equal-degree normalization fails.
- Multiply by Bob's probability a second time: the functional is wrong.

There was no failed mathematical predicate in this run. A mistaken initial source-file path returned GitHub 404; the corrected source path and event are retained. Other lanes' failures or results are not relabeled as this builder's executions.

## Scope that must accompany adoption

This establishes an **in-class existence result under the stipulated square rule**. It does not derive the square, source independence, measurement independence or a physical tensor-composition law. It does not exclude a real rival allowed an unrestricted joint source. It supplies no laboratory correspondence or claim about a single realized outcome. Dimension, degree and root order are not claimed minimal.

The finite clock has period seven, but the full unitary is not asserted to have that period or any exact projective period. The network interpretation is the declared first six ticks from the sharp start. Later cycles may operate on the data again. Recurrence and record lifetime remain separate questions.

Credit belongs to G6 for the H/S/T/CNOT route and private-padding proposal, to Z6 for the candidate class and network target, and to the cited primary paper for the ideal distribution and real-network theorem. This builder adds the explicit finite local-clock carrier, membership proof and complete arc-based replay. The work is source-aware and from the same model family as the root reviewer; a separated challenger is not independent human or independent-family replication. The proof is pinned to the inspected Z and G revisions and makes no claim that later Z revisions have received no challenge.

## Files

- `proof.md`: complete definition, schedule, all-clock-tuples proof, source cut, output formula and scope.
- `check_network_carrier.py`: portable exact implementation; run `python -IB check_network_carrier.py` with SymPy installed.
- `results.json`: 91-predicate receipt, score and adverse controls.
- `all_288_probabilities.json`: complete ideal distribution from direct carrier propagation.
- `run1.stdout`, `run1.stderr`: observed first execution.
- `source_ledger.json`, `manifest.json`, `inputs/`, `failures/`: source identities and provenance.
