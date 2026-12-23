# QU2 review record (Adversarial Claim Review, FULL profile, one working period)

23 December 2026, 23:10 UTC, to 24 December 2026 UTC. Commission: Kirtus Justus, project thread "Attempt quantum unification again". Director of this Review: a Claude thread session (Opus). ACR Core 1.0 (acr-protocol `532032d`). Calibration Record: NONE for every participant. This review does not validate, prove or certify the note, and it is not peer review (Specification §1.1).

G1 to G3, the claims as commissioned and the predicates are in [COMMISSION.md](COMMISSION.md). That file was committed before the first run, and each addendum before the run it governs. The faithful case (G2) is the note as first drafted, `reviews/NOTE_as_reviewed_v1.md`.

## G4 Examination

One target per agent. All agents share the director's model family, so their agreement reduces exposure and is not independent review (OP-24). Each answered a control with a known answer correctly.

| Agent | Target | Text |
|---|---|---|
| challenger 1 | one system: Lemma 0, Theorem 1, Propositions 2 and 3 | v1 |
| challenger 2 | several systems: Theorem 4, Proposition 5, summary | v1 |
| formalizer | algebra L1 to L6 | statements given in the brief |
| challenger 3 | the revised statements only | v2 |
| builder | a reason for the common orientation, or a no-go | v2 |
| micro-review | checker against predicates, run records, boundary cases | v2 |
| challenger 4 | Propositions 6 to 8 and the final section | v3 |

| # | Source | Finding | Disposition |
|---|---|---|---|
| 1 | own run 1 | P1 (N = 9, 11) and P9 failed: the solver met its equalities only to about 1e-7 | Kept. The clock is corrected by a least-norm step; predicates and tolerance unchanged |
| 2 | own run 2 | P9 stopped with an exception (window too short) | Kept. Longer windows are tried |
| 3 | challenger 1 | **DEFECT**: the effects can be a proper subset, so "exactly the statistics" is false (phases `d, 2d`) | Remark added; claim narrowed |
| 4 | challenger 1 | The bound of Proposition 2 holds with a factor 1/2 | Adopted (P10) |
| 5 | challenger 1 | **DEFECT**: "the gap selects between the signings" | Corrected |
| 6 | challenger 2 | **DEFECT**: "cannot read `K`"; an entanglement witness bounds `K` | Corrected |
| 7 | challenger 2 | **DEFECT**: weak coupling alone does not protect `K` (modulated coupling; three parts at `c = π/2`) | Fixed map required; (b′) for `m` parts added (P12, P13) |
| 8 | challenger 2 | **DEFECT**: the network inference used one strategy's score, not a bound | The published bound 7.6605 is used |
| 9 | challenger 2 | GAP: intermediate records; skew parts in Theorem 4(a); example for the common clock | Premise 4 added; proof completed; example replaced |
| 10 | challenger 3 | **DEFECT**: narrow band called necessary; modulation only at twice the eigenphase excluded | Corrected |
| 11 | challenger 3 | GAP: (b′) protects `K`, not `J`; band against `min |sin jc|`; wording of 5(c), 5(d) | Repaired |
| 12 | builder | No-go for local means; herald; contact protocol | Added as Propositions 6 to 8, checked by hand and by separate code (P15 to P17) |
| 13 | micro-review | `δ_3 = 0`, not `< 0`, in the control of P12; GAPs in P2, P3, P7, P14 (see below); run notes | Note corrected; run notes corrected |
| 14 | challenger 4 | **DEFECT**: chord, not arc, in Proposition 7; the failure at `c = π/2` is that of isometry; linearity not needed | Corrected; the proof of (b) is simpler |
| 15 | challenger 4 | GAP: for `n > 1` a matched phase is not enough; premises omitted the reflection and the empty carrier | Condition (I) stated; premise 5 rewritten |

Limits of the checker found by the micro-review and left as they are: P3 tests the fall of the least phase for each parity of `N` separately (it rises from N = 3 to 4); P7 uses a ring that already fails (NR), and the cleaner example in the note was tested by challenger 3; P14 uses symmetric clocks, and asymmetric ones were scanned by the micro-review; P2 would also pass if the solver returned no clock, which did not happen; P8 and P12 sample the later steps.

The changes made after challenger 4 (condition (I), premise 5, the proof outline of Proposition 8) were checked by the director by hand against its report and programs. They have not had a further challenger.

## G5 Checking

Rerun by the director in fresh directories, with bytes compared.

| Check | Command | Result |
|---|---|---|
| checker, final | `python3 -B qu2_check.py runs/run6` | exit 0, P1 to P17 pass |
| checker, earlier | `runs/run1` to `runs/run5` | run 1 exit 1, run 2 exit 1, runs 3 to 5 exit 0; run 5 byte-identical to run 4 |
| challenger 1 | `python3 chal.py result1.txt` | exit 0, identical |
| challenger 2 | `python3 chk.py result_1.txt 11` | exit 0, identical |
| challenger 3 | `python3 chk.py result_1.txt` | exit 0, identical |
| builder | `python3 orient.py run2.json`; `python3 bound.py bound1.json` | exit 0, identical |
| challenger 4 | `python3 chal.py run1.txt`; `python3 extra.py extra1.txt` | exit 0, identical |
| formalizer | `lake env lean QU2Algebra.lean` (Lean 4.12.0, Mathlib v4.12.0) | exit 0, output identical, no `sorry`, axioms within `propext`, `Quot.sound`, `Classical.choice` |

Lean covers the algebra only: the splitting into linear and antilinear parts, `L² + A² = L`, the trace identities, the properties of `K`, and `L² = L/2` in rank one. The clocks, the perturbation bounds and Propositions 6 to 8 are proved by hand.

## G6 Findings

| Claim as commissioned | Disposition | What is supported instead |
|---|---|---|
| C1, exactly the statistics of complex quantum theory iff (NR) | REFUTED_IN_SCOPE (finding 3) | Theorem 1: exactly the state space, and the span of the effects, iff (NR): SUPPORTED_IN_SCOPE |
| C2, explicit error on a band | SUPPORTED_IN_SCOPE | Proposition 2, with a better constant |
| C3, the two signings | SUPPORTED_IN_SCOPE | Proposition 3 |
| C4, tensor product with a label that product records cannot read | REFUTED_IN_SCOPE in "cannot read" (finding 6) | Theorem 4: SUPPORTED_IN_SCOPE |
| C5, orientation preserved by weak couplings, fixed by a common parent, half and half otherwise | REFUTED_IN_SCOPE for "weak" alone (finding 7) | Proposition 5, for a fixed map and the stated bands: SUPPORTED_IN_SCOPE |
| C6, no further premise for composites | REFUTED_IN_SCOPE (Propositions 5(a) and 6) | The five premises of the note: CONDITIONAL |
| Propositions 6 and 7 (added during the review) | SUPPORTED_IN_SCOPE | |
| Proposition 8 (added during the review) | SUPPORTED_IN_SCOPE under condition (I) | |
| Gates P4 and P6 | OPEN. No gate is passed. A quantum unification is not obtained | |

### Opening to closing

QU1 left P4 resting on one premise, locality of marginals, with no warrant. QU2 replaces it by five premises about a real carrier, its timing and its history, none of which mentions complex numbers. The locality premise becomes a consequence of them.

### Remaining obligations

1. A carrier of the program that realizes premise 5: a pair of walks that can fuse into one, with matched phase and condition (I).
2. A reason for premise 2, that records do not resolve the step, independently for each part.
3. Carriers without a gap.
4. An explicit protection bound for `J` in Proposition 5(b′), and Lean for the perturbation argument.
5. A challenger from another model family, and a human reader. Codex has not reviewed this note.
6. A wider priority search. The full text of Gibbons and Pohle, of Else, Bauer and Nayak, and of arXiv:2610.03644 was not read; only abstracts were.
7. The register `.pcp/register.jsonl`, the edition and the review queue were not changed.
