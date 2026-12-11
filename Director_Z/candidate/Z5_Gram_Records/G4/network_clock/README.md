# Z5 G4 continuation: a finite clocked network witness

**SUPPORTED_IN_SCOPE - mathematical construction, not candidate standing.** One explicitly defined homogeneous finite gain carrier implements the complete ideal independent-source network: eighth-root gains, in/out degree 16, a sharp initial vertex, and a six-tick end read. Every one of its 288 joint probabilities agrees exactly with a separate Bell-projector calculation. The network score is `6 sqrt(2)`.

This fills the particular homogeneous-carrier construction gap in Z5 G4 O1. Source and setting independence, the square rule, and the rival's composition law remain declared premises. The result does not exclude every real representation, assign a single realized outcome, or identify laboratory hardware.

## Start here

- [Complete carrier definition and proof](network_builder/proof.md): the vertex set, every arc including unsynchronized clocks, local gate schedule, source cut and probability formula.
- [Separate construction challenge](network_challenge/construction_challenge.md): source-aware review of the global definition and finite-protocol locality.
- [Handoff and remaining obligations](HANDOFF.md): what this changes in G4 and what it leaves open.
- [Primary-source review](network_challenge/memo.md) and [source ledger](network_challenge/source_ledger.json): operative equations, recent 2026 papers, correction/access limits.
- [Conservative analytic bound](network_challenge/analytic_network_bound.md) and [separate proof challenge](network_challenge/global_bound_challenge.md): a loose positive real-model gap, derived here without an SDP or uniform Bob-weight assumption.
- [Recurrence clarification](recurrence/proof.md): a two-vertex eighth-root carrier without an exact positive return, despite approximate recurrence.

## The precise construction

The fixed operator has conserved local setting labels, four local seven-state clocks, four data qubits and four private padding qubits. It has **11,063,808 vertices**, or **614,656** in each setting sector. This is an explicit sparse arc rule; no dense matrix of that size was materialized. Dimension, degree and root order are not claimed minimal.

Each local operation branches into two equal-modulus arcs. A data phase or identity is paired with a private padding Hadamard; a data Hadamard leaves its padding untouched. Four local factors give sixteen arcs. Controlled CNOT permutations and a bijective clock shift preserve their degree and orthogonality. For `A=4U`, the general block proof gives `A* A=16I` on every vertex and clock tuple.

At tick two the whole state factors into two Bell sources and local pure auxiliaries, independently of the settings. Alice and Charlie then use only their own settings and systems; Bob acts on his two source halves. At tick six, the end read includes every Bob outcome and sums over every padding outcome. There is no selected herald or success branch. This local network interpretation is claimed for the declared six-tick protocol, not arbitrary later cycles or unsynchronized starts.

The main real-model comparison uses the published analytic Proposition 1 of Renou et al., because the **whole ideal distribution** is reproduced. It does not depend on freshly certifying the published numerical bound 7.6605. The real rival has positive real states/effects, ordinary tensor composition, local analyzers, and sources conditionally product given setting-independent shared classical randomness.

The optional audit-derived inequality is

\[
T\le6\sqrt2-\frac1{476+387\sqrt2}<6\sqrt2-\frac1{1100}.
\]

Its proof and separate challenge are included. It is deliberately loose, not optimal, and **does not certify separation of the older 24th-root score 7.706742...**. The exact ideal eighth-root witness exceeds it. A shared real quantum-source control reaches the ideal score and violates the real-separability premise, showing why that premise cannot be dropped.

## Reproduce

Use Python 3 with SymPy, with assertions enabled. The principal exact checkers do not import repository research code or require a numerical solver. From this directory:

```sh
python -IB REPLAY.py /absolute/path/to/new-replay-directory
```

The runner copies the mathematical inputs to the new directory before execution, preserving the published receipts. It runs the carrier calculation, separate Bell-projector calculation, symbolic algebra checks, premise-removal controls, complete-table comparison, and recurrence algebra. It then compares the newly generated probability tables with the archived hashes. Ordinary runtime durations are not mathematical predicates.

The original executions passed 91 carrier predicates, 24 source-network predicates, 12 algebra predicates, 18 premise controls, an exact 288-entry comparison and 11 recurrence controls. These counts describe program checks, not independent theorems. Perturbing an outcome probability, removing a source gate, dropping required padding, correlating the two preparations, and double-counting Bob weights fail the intended conditions.

The two limited Lean proofs use Lean 4.19.0 and the pinned Mathlib version; see [formal/README.md](formal/README.md). Only block-column orthogonality and a noncommutative polynomial identity are formalized. The full network and analytic inequality are not formalized. The rejected first clock proof attempt is retained alongside the accepted attempt.

## Credit and provenance

Kirtus Justus directs the research program and commissioned this continuation. G6 supplied the H/S/T/CNOT route and private-padding proposal at `285e12927eb9f2381c4f621a842a9227e474812d`; Z6 specified the candidate and open construction task. Renou et al. supply the ideal network and published separation theorem. This continuation supplies the explicit homogeneous carrier, exact arc replay, additional analytic scope work and research handoff.

Prepared by OpenAI ChatGPT, GPT-6 Astra Pro, under the operational review label **GPTAuditor1**, with separate tasks in the same model family. The checks are source-aware; they are not blinded, independent-family or human replication. No novelty claim or laboratory result is made. This work does not merge, amend or issue the seven-part candidate.

Initial Z source: `18400a70b5c2f58aa58d236be4c0bb00deb5e8ef`. Branch base: `308fe42657fea2ace420e4bbbfb11b2e6face479`, which already contains Z6's separated challenge of the 24th-root witness. That prior challenge is credited and is not replaced by a claim that it never occurred.


## Incoming fourth-root construction: verified addition and limits

The user-relayed Neon matrices also give an exact **T=8** network. A separate
full homogeneous implementation is now supplied: fourth-root gains, degree 48,
eight ticks and 241,864,704 vertices defined by a sparse arc rule. Its 288 rational
probabilities match a separate five-qubit calculation. The twelve-vertex,
two-tick degree-three clock in the incoming note implements only the local read.
Neither implementation is claimed minimal. See the [complete additional proof](fourth_root_math/scope.md)
and [separate construction challenge](fourth_root_literature/challenge.md).

This achieved score does not replace the ideal witness above: separation at
eight uses the reported numerical real-model bound, which these computations
do not independently certify. The finite fourth-root sharp-start score is
necessarily rational, so exact six-times-square-root-two is unattainable at a
finite terminal vertex read; universality supports a supremum instead.

An exact adverse control realifies the local clock to a signed-real carrier of
the same degree and twice the dimension. The network distinction therefore
depends on the conjunction of local measurements and the specified product-source
preparation, as well as the real state/effect and tensor-composition rules.
The March operational-independence model keeps the ordinary Kronecker product
while enlarging allowed source states. The [primary literature audit](fourth_root_literature/memo.md)
records this distinction and checks the recent flag-state comment.

For both carrier constructions, setting independence concerns the prepared
source systems and private auxiliaries after factoring out the exogenous,
conserved setting registers. Those labels themselves differ between runs.

The additional executions passed 140 local/full-circuit predicates, 78 carrier
predicates, 12 literature-algebra controls and 6 source/flag challenge controls.
These are source-aware same-family checks. The additions grant no candidate
standing or physical identification and do not classify all root alphabets.

The current REPLAY.py runs all ten computations and checks all four probability-table hashes. The copied-package execution receipt and logs are in `portable_replay_fourth/`; the initial six-script receipt remains preserved separately.
