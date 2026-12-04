# ZG1 "Stepped Line": Form (DRAFT 0, 4 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Drafted by Director Z5 (Claude, Anthropic) as assistance.

Nothing here is claimed about the world. A given is a statement proved in the record named; a stipulation is assumed and can be broken alone; a consequence is proved from the stipulations and givens named beside it. The director and the workers that checked the givens share one model family; that is not independent review.

## 1. Givens

| | Statement | Record | Standing |
|---|---|---|---|
| A1 | On the class of finite gain digraphs of G10, a multiplicative rule consistent under continuation is 0, the count, or one squared norm per admissible conjugate class of characters | G10 Theorem 5.26, Corollary 5.28 (edition) | issued; on its class only |
| A2 | No condition on the carrier or on its records excludes the count | Z5-01 Prop A; Prop B as restated | working, challenged |
| A3 | Any finite record forgets: the statement that held up to the record length fails one step past it | Z5-03 | working |
| A4 | The step U = S C σ_z, C = exp(−iπσ_y/4), followed by the gain e^{−iΦx}, has the same position distributions on the line as the operator e^{iΦx} C′ S of the electric quantum walk | Z5-08 Proposition (operator identity; on rings only when 4 divides N) | working, not challenged |
| A5 | For Φ = 2πn/m in lowest terms: ‖W^m + (−1)^{m/2}‖ = 2|a|^{m/2} (m even), ‖W^{2m} + 1‖ = 2|a|^m (m odd); spectrum absolutely continuous, spread ballistic with the dispersion relation of W^m | Cedzich et al., arXiv:1302.2081, Theorem 1 and eq. (7); norms and speeds recomputed in Z5-07 and Z5-08 | theorem of record; recomputed, not re-proved |
| A6 | For a two-band step with a gap and a linear gain, the position operator after t steps is the branch ray plus a remainder bounded explicitly; root-mean-square deviation O(√Φ) in scaled units at fixed T = tΦ | Z5-07 Theorem and Corollary (hypotheses: Φ ≥ 0 or |Φ|, periodic band labels, U ∈ C³, ‖ψ‖ = 1, Xψ ∈ ℓ²) | working, challenged once, telescoping step in Lean |
| A7 | A gain translates the quasi-momentum by a fixed amount per step exactly only if it is linear | G10 Proposition 6.1 | issued |
| A8 | A single-atom experiment realizes the operator of A4 for some tens of steps | Genske et al., PRL 110, 190601 (2013); Karski et al., Science 325, 174 (2009) | published experiments; figures read, data not extracted |

Director G5's givens: to be named by that side.

## 2. Stipulations

Each can be broken alone. "Empirical input" means: chosen because of an observation, with the observation named, and not derived.

| | Stipulation | Kind | What would break it |
|---|---|---|---|
| S1 | **Carrier and step.** Vertices are the integers; two arcs leave each vertex (to x − 1 and x + 1); gains are in U(1); the one-tick operator on the two-component arc space is W = U M with U as in A4 and M a multiplication by the gain | ADDED | a proof that no assignment of gains to arcs of a gain digraph in the class of G10 gives this W; or that W is not norm-preserving |
| S2 | **The rule is the square.** Histories arriving at one end vertex with their gains are added before they are weighed, and the weight is the squared modulus of the sum | ADDED, empirical input (interference and revival in A8; the count gives neither) | an experiment in the domain of S4 whose position distributions follow the count; or an inconsistency of the square on this carrier |
| S3 | **One class, no measure.** The character is the identity character of U(1); no mixture over classes is used | ADDED | a second admissible class on this carrier giving different position weights for some event (then the choice has content and must be an input) |
| S4 | **Correspondence.** One tick is one step of the laboratory protocol of A8; a vertex is a lattice site; the two arc components are the two internal states; a read is a position measurement after the last step | ADDED | a documented systematic mismatch between the operator of A8 and W that survives the gauge of A4 |
| S5 | **Force.** A constant force is a linear gain, M = e^{−iΦx}; a force that varies in space is a gain whose phase has slowly varying slope | ADDED for constant force with A6 and A7 behind it; for a varying slope **nothing is proved** | a varying-slope instance, slow in the scaled sense, whose centroid leaves the ray by more than any first-order bound allows |
| S6 | **Several walkers.** Their joint weights follow the product law of G10 at equal length (shared sector) | ADDED | the product law contradicting S2 or S3 on two copies of this carrier; or needing different lengths (not covered) |
| S7 | **Read.** Only the position at the last tick is read; nothing is recorded on the way | ADDED | (it is a restriction, not a claim; it breaks only by making a consequence below false) |

## 3. Consequences claimed, each with what it uses

| | Statement | Uses | Standing |
|---|---|---|---|
| C1 | W is unitary on ℓ²(Z; C²); the weights of S2 over the end vertices sum to one at every length | S1, S2 | elementary; to be written and checked |
| C2 | Under S1 to S4 the candidate's position distributions are those of the electric quantum walk; revivals and ballistic spread hold exactly as in A5 | S1–S4, A4, A5 | FOLLOWS from givens |
| C3 | Under S5 with constant Φ the centroid of a branch packet follows the averaged ray with connection term, with the error of A6 | S1, S2, S5, A6 | FOLLOWS from givens |
| C4 | The count on the same carrier gives a binomial distribution independent of Φ: no revival, no response to the force | S1, count in place of S2 | elementary; to be written and checked; this is the content of calling S2 an empirical input |
| C5 | The long-time behaviour at fixed Φ depends discontinuously on Φ (A5 and the rest of Cedzich et al.); the candidate's classical statement is therefore at fixed scaled time only | A5, A6 | FOLLOWS; a limit of the candidate, stated as one |

## 4. Marks against every row of the map (Z5-04)

| Row | Mark | Why |
|---|---|---|
| Kinematics: why amplitudes | ADDED (S1, S2) | the carrier, the group and the end-vertex read are stipulated |
| Probability rule | ADDED, empirical input (S2, S3) | A1 lists the options, A2 says the list cannot be shortened from inside |
| Complex structure | ADDED through S1 (gains in U(1)) | the obstruction of G9-01-06 is not addressed |
| Composition | ADDED (S6), equal lengths only | different carriers and lengths: SILENT |
| Dynamics | ADDED (S1); no Hamiltonian, no continuous time | norm preservation is a property of the chosen step, not derived |
| Classical limit | FOLLOWS for constant force at first order (C3, C5); SILENT beyond | varying slope unproved |
| Records and measurement | SILENT apart from S7 | A3 stands against any finite record; no apparatus inside the carrier |
| Space, time, gravity | SILENT | one fixed line and a counted tick are put in by hand |

Counted plainly: of eight rows, none is derived from something prior; one has a consequence with an error bound; five are stipulated; two are silent. That is what "flagship" means today, and no more.

## 5. Known weaknesses, stated before anyone else finds them

1. On its domain the candidate is a relabelling of a known system (A4). It predicts nothing that the electric quantum walk does not. Its use is as a fixed, fully specified object against which every row of the map can be attacked.
2. S2 is justified by the same observations it is used to describe. It is an input.
3. S1 puts in one space dimension, a lattice and a clock.
4. C1 and C4 are not yet written out or checked; S3's "no second class" has not been tested on this carrier.
5. A4 and A6 have had one model family's review only.
