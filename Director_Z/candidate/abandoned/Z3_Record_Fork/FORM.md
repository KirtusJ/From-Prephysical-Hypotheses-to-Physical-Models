# Z3 Record Fork: Form

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z5 (Claude, Anthropic) as assistance, 4 December 2026. A stipulated candidate under the [candidate process](../CANDIDATE_PROCESS.md). It is not an ontology, and no gate is passed by it.

Each stipulation is numbered and can be broken separately. Each is marked **TAKEN** if it repeats a hypothesis of an issued theorem in the form that theorem uses it, or **ADDED** if this candidate adds it. Statements obtained from the stipulations cite issued theorem identifiers (`edition/PROGRAM/registers/THEOREM_REGISTRY.csv`); none is proved anew here.

## Stipulations

| # | Stipulation | Kind | Source of the form |
|---|---|---|---|
| S1 | **Carrier.** The world is a finite gain digraph D: constant out-degree d ≥ 2, no parallel arcs, strongly connected, gains in a finite abelian group G. | TAKEN | G10 §5, hypothesis (3) and (4) for Corollary `cor:vertexlaw` and Theorem `thm:periodic` |
| S2 | **Events.** An event is a set of histories: a set of walks of one length from one vertex, read as a cylinder set of unending walks. A rule assigns one number to an event whatever length represents it, up to a fixed factor per step (consistency under continuation). | TAKEN | G10 Lemma 3.1 (G10-01-01); assumption (1) of G10 §Assumptions |
| S3 | **Form of a rule.** The weight of an event is a sum over end vertices of a function of the multiset of gains of the walks ending there, the function vanishing on the empty multiset. | TAKEN | G10 Theorem 5.26 (`thm:periodic`) |
| S4 | **Selection.** Of the rules that S1–S3 and multiplicativity on product events leave (the count, and the single squared moduli in characters ψ in which the step is norm-preserving), the rule for walks whose gains are **not recorded** is the squared modulus in one character ψ\* that is faithful on the subgroup the gains reach. | **ADDED** | Selection left open by G10 §Assumptions (5); see G10 Corollary 5.28 (G10-01-31) |
| S5 | **Records.** The walks of an event are *recorded* when distinct walks end at distinct vertices of the carrier extended by a record register (the product of D with a record digraph that keeps the walk). The rule of S4 is applied on the extended carrier. Recording only the gain of a walk (the signed lift) is not a record in this sense: there G10 Corollary 5.7 (G10-01-11) leaves the square, not the count. | **ADDED** (the identification of a record with an end-vertex distinction between walks) | Uses G8 Proposition 6.1 (product, G8-01-06) and Proposition 7.1 (G8-01-07) |
| S6 | **Clock.** One step of a walk is one tick. Time is walk length. | **ADDED** | G10 §Assumptions (9): a clock is not obtained |
| S7 | **Space.** Position is the vertex of the ring factor of the carrier, when the carrier has one; distance is not given a metric beyond step count. | **ADDED** | none |
| S8 | **Force.** A uniform force is a gain that grows linearly along the ring factor. Its strength is set by the gain's order. | **ADDED** (the physical reading); the mathematics is G9-01-09 and G10-01-05 | G9 Proposition 6.3; G10 Proposition 6.1 |
| S9 | **Quantization map and subtraction.** No continuum quantization map is primitive. Any continuum description is a limit of the carrier, and the candidate states for each such limit its operator ordering and its zero-point subtraction, which are not derived. | **ADDED** | The principal's transferable finding (PR 293 note, 4 December 2026), labelled hypothesis there |

## What follows from the stipulations (by reference)

| # | Statement | Under | Reference |
|---|---|---|---|
| F1 | The consistent rules of form S3 are a·count + Σ c_ψ ‖v_S^ψ‖² over the characters ψ (restricted to the cyclic class) in which the step is norm-preserving, provided the derived digraph on (vertex, gain) pairs is strongly connected. | S1–S3 and that proviso | G10 Theorem 5.26 (G10-01-29) |
| F2 | Multiplicativity on product events at large lengths excludes mixtures: the rule is zero, the count, or one squared modulus. | S1–S3 and multiplicativity | G10 Corollary 5.28 (G10-01-31) |
| F3 | The squared-modulus rule has second-order interference and no third or higher order. | S4 | G8 Corollary 4.3 (G8-01-04); exact instance Z3-I3 |
| F4 | On walks with distinct records (S5), the squared-modulus rule is the counting measure. With only the gain recorded it stays the square (G10-01-11). | S4, S5 | G8 Proposition 7.1 (G8-01-07); exact instance Z3-I4 |
| F5 | Composition of carriers is the product gain digraph, which gives the tensor product at each length. | S1 | G8 Proposition 6.1 (G8-01-06) |
| F6 | Consistency of the squared rule under continuation is norm preservation of the step (unitarity up to the factor d). | S2, S4 | G9 Lemma 3.1 (G9-01-01) |
| F7 | A real orthogonal step has a polar complex structure, unique under a positive generator. | S1 with real gains, S4 | G9 Proposition 5.1 (G9-01-05) |
| F8 | A linear gain translates quasi-momentum by a fixed amount per step; exact translation by 2π/n needs gains of order at least n. | S8 | G9-01-09; G10 Proposition 6.1 (G10-01-05) |
| F9 | With trivial gains the count is consistent and the squared modulus is not. | S1 with G trivial | G10 §Assumptions (5); exact instance Z3-I5 |

## What the candidate does not derive

S4 is the Born rule restricted to one character, stipulated. The candidate narrows the probability rule to a choice among the count and single squares (F1, F2) and then makes that choice by stipulation. It does not explain the choice. The withdrawn candidate Z1 derived the choice from near-return and was abandoned because that selected the answer it claimed to explain ([Z1](../abandoned/Z1/WHY_ABANDONED.md)); Z3 does not use near-return and claims no derivation of S4.
