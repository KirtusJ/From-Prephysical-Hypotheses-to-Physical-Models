# Z5 "Gram Records": Function (STIPULATED CANDIDATE IN PREPARATION, DRAFT 0, NOT AN ONTOLOGY)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Director Z6 (Claude, Anthropic), assistance, 11 December 2026.

What Z5 computes, as exact instances with programs, and what inside the model could fail. A "prediction" here is a statement about the class under S1 to S5 that a computation could refute. None is a prediction about a laboratory (OP-09).

## Exact instances (each rerun in a fresh directory, byte-identical)

| # | Instance | Program | Value |
|---|---|---|---|
| E1 | Closure of S2: walker step times vertex-controlled register step | `G4/programs/closure.py` | 491,520 triples. Entries 0 or of unit modulus, degree d_A·d_C, X*X = d_A·d_C·I |
| E2 | The class's own F₃ read on the cube-root state against its real part | `G4/programs/imag_read.py` with its follow-up | (1, 0, 0) against (1/2, 1/2, 0) |
| E3 | The network of single 24th-root steps, as one homogeneous degree-4 step | `G4/programs/clocked_network.py` | 8,064 vertices; U*U = 4I; T = √(30 + 12√6) |
| E4 | G6's exact real bound, re-implemented | `G4/g6_certificate_c550281/programs/recheck.py` | T_real ≤ 7.701636679345; 12.40 without the reality rule |
| E5 | The eighth-root ideal network (GPTAuditor1, PR 324) | `G4/network_clock/REPLAY.py` | all 288 ideal probabilities; T = 6√2 |
| E6 | Balanced pair contrasts on F₃ | Z6-11 `programs/bound.py` | Σ K = −3/2, the bound for n = 3 |
| E7 | Weak records from a controlled coin | Z6-09 programs | overlap (1 + w)/2; agreement exactly when Re ovⁿ = 0 |
| E8 | No third-order interference under S3, with records | `function/programs/sorkin_v2.py` | I₃ = 0 in 5,065,728 cases (n ≤ 5 histories, fourth-root gains, two register vertices). Control: the quartic rule gives I₃ ≠ 0 |

E8's first version was sized wrongly and stopped before it wrote a result. It is kept as `sorkin_v1_stopped.py`, and `runs/sorkin_run1/` is empty.

Replay, 22 December 2026 (`sub_directors/replay/`, PR 327; rerun in a second session with the same digest): `sorkin_v1_stopped.py` runs to completion in 10 to 12 minutes. Over 37,748,736 cases S1 and S2 pass and S3 fails. S3 cannot pass in version 1's setting. Each end vertex has four histories, two on each register vertex, so every split into three non-empty events has sizes 2, 1, 1. If the two single histories sit on different register vertices, that pair does not interfere; if they sit on the same one, the pair of two histories sits on the other and does not interfere with either. The failure concerns version 1's coverage predicate, not P4. E8 rests on `sorkin_v2.py`, whose S3 passes.

## Predictions inside the model that could fail

| # | Prediction | What would refute it |
|---|---|---|
| P1 | Every class preparation compared in balanced pairs has Σ K ≥ −n/2 (F6) | one class instance below −n/2 |
| P2 | A walker-controlled instrument is ~~invisible~~ invisible **to the walker** (challenger 5, W-D: a constant register flip meets the condition and changes the joint end read) iff its register vector is constant on every non-zero coherence block (F1) | a class instrument violating either direction |
| P3 | On a finite homogeneous carrier with the stated start, the launch-vertex read sees every change within N(N − 1) + 1 ticks (F3) | a change that is invisible in that window |
| P4 | No third-order interference (I₃ = 0) for any three **pairwise disjoint** events (Director Codex: with A = B = C = {h}, I₃ = μ({h}), which can be positive), with records (E8 for n ≤ 5; for all n by the quadratic identity) | ~~a class event triple with I₃ ≠ 0 under S3, which would mean S3 was mis-stated~~ (challenger: this cannot fail given S3.) P4 is a **check of the statement of S3**, not a prediction that could fail. It would fail only if the weight in use were not quadratic |
| P5 | The class contains networks outside the reach of every (E1) real model (F9) | an error in E3, E4 or E5, or a flaw in the certificate's or Proposition 1's argument |
| P6 | Records in k copies under the Hadamard family need action on all k (F4) | a recovery inside C(k, E) acting on fewer copies |

## Limits

- Every instance is small. The class is enumerated only at sizes 2 and 4, and with fourth-root gains unless stated.
- No laboratory quantity is computed. The numbers are probabilities and scores of the model.
- Agreement with standard quantum mechanics restricted to the class is expected everywhere. Z5 adds no prediction that differs from it (BRAND).
