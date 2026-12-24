# QU4 review record (Adversarial Claim Review, FULL profile, one working period)

24 December 2026. Commission: Kirtus Justus, project thread "Derive the shared rotation direction", as the next step after QU3. Director of this Review: a Claude thread session (Opus). ACR Core 1.0 (acr-protocol `532032d`). Calibration Record: NONE for every participant. This review does not validate, prove or certify the note, and it is not peer review (Specification §1.1).

G1 to G3, the claims as commissioned and the predicates are in [COMMISSION.md](COMMISSION.md), committed before the first run; its addendum was committed before run 3. The faithful case (G2) is `reviews/NOTE_as_reviewed_v1.md`.

## G4 Examination

All agents share the director's model family, so their agreement reduces exposure and is not independent review (OP-24). Each answered a control with a known answer correctly.

| Agent | Target | Version |
|---|---|---|
| challenger | all statements and the final section; carrier rebuilt from the table | v1 |
| micro-review | checker against predicates, numbers in the note, boundary cases | v1 |
| micro-review 2 | repaired sentences, Theorem 4 with `ε`, premise 5″ | v2 |

| # | Source | Finding | Disposition |
|---|---|---|---|
| 1 | own run 1 | P3 failed: the map meant to align was not orthogonal, because it reflected and recorded in one step | Kept. Program corrected, predicate unchanged |
| 2 | micro-review | **DEFECT** of record: P3 as commissioned is vacuous for random maps, and the program held a second family that the commission did not mention | Recorded in the addendum; families counted separately |
| 3 | micro-review | The same proof gives `1 − h(ε)` for two outputs | Theorem 4 sharpened, tested |
| 4 | micro-review | GAP: direction of the momentum change untested; E3 is not in integers | P4 extended; recorded |
| 5 | challenger | **DEFECT**: "there is no common clock" and "the schedule can go"; one tick drives everything and the order of contacts is laid out on the track | Restricted to the common starting time |
| 6 | challenger | **DEFECT**: "no process does with less", "known beforehand" | Tied to processes that work for all preparations and to finite remainders |
| 7 | challenger | **DEFECT**: "the initial distribution does not matter" holds for the alignment only; "a used messenger is of this kind" holds after maximally mixed parts only | Corrected |
| 8 | challenger | **DEFECT**: "`½` over the whole band" holds for random states; momenta `0` and `π` end opposite | Corrected |
| 9 | challenger | **DEFECT**: for more than two walkers the messengers must not meet at part 1 | Added to premise 5″ |
| 10 | challenger | GAP: bounded launch range; infinite digraph; tracks closed to rings; Proposition 3 at `c = π/4` for `n ≥ 5`; premise 5″ incomplete | Stated |
| 11 | micro-review 2 | **DEFECT**: "half turn" for aligned pairs only; error `2κ⁴` for pairs without part 1; "for whatever states"; "known state" should be pure | Corrected |
| 12 | micro-review 2 | GAP: premise 5″ and the reach of Corollary 5 | Rewritten |

The changes for findings 11 and 12 were checked by the director by hand. They have not had a further reader.

## G5 Checking

Rerun by the director in fresh directories, with bytes compared.

| Check | Command | Result |
|---|---|---|
| checker, final | `python3 -B qu4_check.py runs/run3` | exit 0, E1 to E3 and P1 to P5 pass; second run byte-identical |
| checker, earlier | `runs/run1`, `runs/run2` | run 1 exit 1 (P3), run 2 exit 0 |
| challenger | `python3 check_qu4.py OUT`; `python3 check_return.py OUT` | exit 0, identical to `result2.json`, `return2.json` |
| Lean | `lake env lean QU4Algebra.lean` (Lean 4.12.0, Mathlib v4.12.0) | exit 0, no `sorry`, axioms within `propext`, `Quot.sound`, `Classical.choice` |

Lean covers the coin identity momentum by momentum, and the algebra of reading and correcting an orientation with any numbers of free steps in between. The entropy bound, the spectral argument, the momentum estimate and the carrier as a digraph are not in Lean. The carrier is checked in integers by two separate programs for `n = 2, 3`, and for `n = 4` in one configuration by the micro-review.

## G6 Findings

| Claim as commissioned | Disposition |
|---|---|
| D1, carrier without a stage | SUPPORTED_IN_SCOPE (Theorem 1), for launches within a bounded range |
| D2, source of the phase, and its converse | SUPPORTED_IN_SCOPE (Propositions 2 and 3) |
| D3, cost | SUPPORTED_IN_SCOPE (Theorem 4), met with equality by the carrier |
| D4, walkers of the program | SUPPORTED_IN_SCOPE (Propositions 6 and 7), for two walkers |
| D5, no input beyond parts and messengers | REFUTED_IN_SCOPE (Corollary 5) |
| Complex quantum theory for composites from a real walk | CONDITIONAL on premises 1 to 4 of QU2 and 5″ |
| Gates P4 and P6 | OPEN. No gate is passed. A quantum unification is not obtained |

### Opening to closing

QU3 left a shared stage as an input. QU4 replaces it by the motion of messengers, shows that this motion is the source of phase that QU3's conservation law asks for, and shows that a known bit per part cannot be avoided by a process that works for every preparation.

### Remaining obligations

1. A carrier with gains `±1` and one degree that serves walkers over the whole band. It needs a contact in which a part loses one step, not two.
2. Contacts that are local for a walker spread over many sites, and a reason for their places on the track.
3. Premises 1 to 4 of QU2. The one closest to this work is premise 2, that records do not resolve the step.
4. A challenger from another model family, and a human reader. Codex has not reviewed QU2, QU3 or QU4.
5. A fuller priority search, above all for Theorem 4. The external papers were read as abstracts or in part.
6. The register `.pcp/register.jsonl`, the edition and the review queue were not changed.
