# QU3 review record (Adversarial Claim Review, FULL profile, one working period)

24 December 2026. Commission: Kirtus Justus, project thread "Derive the shared rotation direction". Director of this Review: a Claude thread session (Opus). ACR Core 1.0 (acr-protocol `532032d`). Calibration Record: NONE for every participant. This review does not validate, prove or certify the note, and it is not peer review (Specification §1.1).

G1 to G3, the claims as commissioned and the predicates are in [COMMISSION.md](COMMISSION.md), committed before the first run; each addendum was committed before the run it governs. The faithful case (G2) is the note as first drafted, `reviews/NOTE_as_reviewed_v1.md`.

## G4 Examination

One target per agent. All agents share the director's model family, so their agreement reduces exposure and is not independent review (OP-24). Each answered a control with a known answer correctly. They saw the note and the cited paper; only the micro-review also saw the checker.

| Agent | Target | Version |
|---|---|---|
| challenger 1 | Propositions 1 and 2, their remarks and summary | v1 |
| challenger 2 | Proposition 3, Theorems 4 and 6, Corollary 5, final section; carrier rebuilt from the table | v1 |
| micro-review | checker against predicates, numbers in the note, boundary cases | v1 |
| challenger 3 | the repaired text; both carriers rebuilt | v2 |

| # | Source | Finding | Disposition |
|---|---|---|---|
| 1 | own hand check, before run 1 | One control value in E3 was wrong (`1/2` for `3/8`) | Corrected in the commission before the run |
| 2 | challenger 1 | **DEFECT**: insensitivity to the time of application does not imply the hypothesis of Proposition 1; a random wait and a reflection align two parts | The class is defined by commutation and renamed; the example is in the note and tested (P8). My argument that a reflection conflicts with unresolved records was wrong and is withdrawn |
| 3 | challenger 1 | **DEFECT**: Proposition 1(d) needs a finite-dimensional ancilla | Added |
| 4 | challenger 1 | GAP: Proposition 2 did not state its preparation | Stated |
| 5 | challenger 2 | **DEFECT**: "three parts are the least number" fails for the property alone; 128-vertex carrier for two parts | Restricted to conserving processes; the carrier became Theorem 7 and claim C6, tested by separate code (E5) |
| 6 | challenger 2 | **DEFECT**: `3/8` holds for messenger a only, `1/4` for b | Corrected (E3) |
| 7 | challenger 2 | **DEFECT**: "no reflection", though each single waiting tick is one | Corrected |
| 8 | challenger 2 | GAP: the stage is a clock and an input; alignment is lost when the stage returns; 5′ incomplete | Stated |
| 9 | micro-review | **DEFECT**: "still falling" for R1; ring too small | Replaced by a larger ring (R2) |
| 10 | micro-review | GAP: solo pass untested; E4 tested one tick; P7 rounding; `1/s²` is the bound's scaling | P4, E4, P7 repaired; wording corrected |
| 11 | challenger 3 | **DEFECT**: the balance of orientations is conserved only for flat or narrow-band parts at generic `c`; on the four-site ring it is not | Restricted in both places |
| 12 | challenger 3 | **DEFECT**: "a process that contains a reflection" is too wide; "flat parts" for the carriers should be `π/4` | Corrected |
| 13 | challenger 3 | GAP: start stage, uniform wait, copies, reflecting map, reuse, tuned carriers | Stated |

The changes for findings 11 to 13 were checked by the director by hand. They have not had a further challenger.

Limits of the checker left as they are: in P2 only the cases (4,3) and (5,4) could fail beyond what P1 implies, and random maps come nowhere near the bound; 294 of the 600 bounds in P5 are above 1 and vacuous; in R1 the product start is held at exactly `1/2` by a sublattice symmetry, which R2 avoids.

## G5 Checking

Rerun by the director in fresh directories, with bytes compared. Challenger programs write to fixed paths under `/tmp`; for the reruns only the output path was changed.

| Check | Command | Result |
|---|---|---|
| checker, final | `python3 -B qu3_check.py runs/run3` | exit 0, P1 to P8 and E1 to E5 pass; second run byte-identical |
| checker, earlier | `runs/run1`, `runs/run2` | exit 0 both; E3 differs between them only by rounding, because P7 was inserted before it in the random stream |
| challenger 1 | `python3 chal.py`; `python3 scat.py` | exit 0, identical |
| challenger 2 | `python3 chk.py r1.txt`; `python3 p7.py r2.txt` | exit 0, identical |
| challenger 3 | `python3 chk.py` | exit 0, identical |
| Lean | `lake env lean QU3Algebra.lean` (Lean 4.12.0, Mathlib v4.12.0) | exit 0, no `sorry`, axioms within `propext`, `Quot.sound`, `Classical.choice` |

Lean covers the majority count and its sharpness, the routing of three parts, the midpoint rule and its stability, and conservation of a commuting weight. The spectral step of Proposition 1, Hoeffding's inequality and the carriers are not in Lean. The carriers are checked in exact integer arithmetic by three separate programs for Theorem 6 and by two for Theorem 7 (`n = 2, 3`).

## G6 Findings

| Claim as commissioned | Disposition |
|---|---|
| C1, conservation and bound | SUPPORTED_IN_SCOPE (Proposition 1). Its extension in the first draft to every process that does not know the step is REFUTED_IN_SCOPE (finding 2) |
| C2, the bound is attained | SUPPORTED_IN_SCOPE (Proposition 2) |
| C3, the step alone decides `K` | SUPPORTED_IN_SCOPE (Theorem 4) |
| C4, program carrier for three parts | SUPPORTED_IN_SCOPE (Theorem 6), as a digraph with a stage register that satisfies the norm condition of G9 |
| C5, premise 5 removed with nothing in its place | REFUTED_IN_SCOPE. It is exchanged for premise 5′ |
| C6 (added in review), carrier for two parts; Theorem 7 for `n` parts | SUPPORTED_IN_SCOPE |
| Complex quantum theory for composites from a real walk | CONDITIONAL on premises 1 to 4 of QU2 and 5′ |
| Gates P4 and P6 | OPEN. No gate is passed. A quantum unification is not obtained |

### Opening to closing

QU2 left the shared orientation as a premise with a protocol and no carrier. QU3 gives exact carriers at eigenphase `π/4`, a way to read the orientation from the step alone at any eigenphase, and a conservation law that says when a source of phase is needed.

### Remaining obligations

1. What supplies the phase, or the schedule, in a program without a designed stage register. A stage-free carrier, in which position along a path plays the part of the stage, is the natural next target.
2. A waiting contact that is local for a walker spread over many sites; a routing tick split into two-body contacts.
3. An exact or efficient carrier at eigenphases other than `π/4`, and the reflecting map for general carriers.
4. Completeness of the wave operators in the remark on meetings.
5. Premises 1 to 4 of QU2, in particular a reason why records do not resolve the step.
6. A challenger from another model family, and a human reader. Codex has not reviewed this note.
7. A fuller priority search. Collins et al. and Buhrman et al. were read as abstracts, and Bang et al. through a summarizing tool. Gour and Spekkens could not be read.
8. The register `.pcp/register.jsonl`, the edition and the review queue were not changed.
