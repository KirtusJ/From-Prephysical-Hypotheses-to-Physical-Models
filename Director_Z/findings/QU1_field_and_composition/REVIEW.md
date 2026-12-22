# QU1 review record (Adversarial Claim Review, FULL profile, one working period)

Date 22 December 2026, 20:22 to about 23:00 UTC. Commission: Kirtus Justus, in the project thread "Attempt a quantum unification". The request was to attempt a quantum unification within the program, start an adversarial claim review, and use the review stack with no two workers on the same target. Director of this Review: a Claude thread session (Opus), acting under `CLAUDE.md`. The review is not described as validated, proven, certified or peer reviewed (ACR Specification §1.1).

## G1 Grounding

- Target: `NOTE.md` in this folder. Its claims are Propositions 1 to 8 and the summary section.
- Reference whole: paper G8 (setting, Theorem 3.1, Propositions 5.1, 6.2, 7.1), and OP-11, OP-18, OP-22 and gates P4 and P6 of edition Z29.
- Reading of the request: "quantum unification" in this program means the target in the charter, an explained emergence of quantum mechanics. The chosen sub-question is gate P4 (what selects complex amplitudes), because the edition records it as "not identified" and it can be stated exactly.
- Overlap check: Director G's network note (`Director_G/Network_phase_and_probability_records.md`) already covers the Renou et al. test and its independence premise. QU1 cites it and does not redo it. No open pull request or queue item targets the field of the G8 rule.
- Literature checked on 22 December 2026:
  - Hardy–Wootters 2012
  - Barnum–Graydon–Wilce, Quantum 4, 359
  - Hoffreumon–Woods, arXiv:2504.02808 v3 (20 November 2026, accepted in PRL), 2603.19208 and 2610.03644
  - Feng–Ren–Vedral, arXiv:2504.07808 v2

## G2 Faithful case

The case is the NOTE, as drafted before any review. That draft is kept as `reviews/NOTE_as_reviewed_v1.md`, and the text after the first round as `reviews/NOTE_as_reviewed_v2.md`.

## G3 Challenge map, with one target per agent

| Agent | Target | Control (known answer) |
|---|---|---|
| challenger 1 | Props 1 and 5 | FS indicator of Q8 = −1: correct |
| micro-review | boundary cases of (H) and Props 1–5; summary sentences | `H_e` of the Z4 triangle = {±1}: correct |
| formalizer 1 | algebra of Props 2(b), 3, 4 and 5 (L1–L5) | `2·3/2 = 3`: correct |
| challenger 2 | Props 4 and 5 as revised | `(a⊗b)ᵀ(J⊗J)(a⊗b) = 0`: correct |
| builder | strengthen Prop 5; weaker premise; no-go | `dim span vvᵀ` on `R³` = 6: correct |
| formalizer 2 | builder identity B1(2) | `I² = −1`: correct |
| wildcard (seed "field") | its own choice | 30 rows in OPEN_PROBLEMS: correct |

All agents share the director's model family. Their agreement reduces exposure but is not independent review (OP-24).

## G4 Examination: findings and what was done

| # | Source | Finding | Disposition |
|---|---|---|---|
| 1 | own run 1 | P1 failed for `Pauli_K4`: its `H_e` has order 8 and `ν = −1` | Kept. Run 2 adds `Pauli_K5` (`H_e` of order 16) and assesses `Pauli_K4` by its actual `H_e`, which gives real geometry, as predicted |
| 2 | challenger 1 | **DEFECT** in Prop 5 as drafted: at `k = 2` with `Z3` carriers, (ii)⇒(i) fails | Original Prop 5 is REFUTED_IN_SCOPE. The revised statement asserts each triple at sufficiently large `k` |
| 3 | challenger 1 | GAP: `f_y` undefined; "q = 4" holds only for `d = 1`; 1(d) overbroad | Repaired |
| 4 | micro-review | GAP: Prop 3 wording ("N = 1" case wrong way round) | Repaired. Under (H), `m ≥ 2` (a short proof added) |
| 5 | micro-review | GAP: the definition of `ν` and Prop 1(b) need `ρ|H_e` irreducible (S3 on A3 counterexample) | Repaired |
| 6 | micro-review | GAP: the product of bipartite carriers is disconnected; summary needs "under (H)" | Repaired |
| 7 | challenger 2 | GAP: Prop 4 lacks (H) and common parity; the threshold in `k` cannot be uniform over a class (cycles `C_L`) | Repaired (its patch applied) |
| 8 | challenger 2 | Mixed real × complex pure-event counterexample | Found independently of the builder; it supports Prop 7 |
| 9 | builder | Prop 5 needs no class closure; (A,A,C₀) suffices; exact `k` condition for `d = 1` | Added as Prop 6 |
| 10 | builder | Pure-event locality across a class forces one field | Added as Prop 7 and Cor 8. The construction was checked by hand by the director |
| 11 | builder | The broad no-go is false (single-carrier predicate) | Recorded as a corrected no-go |
| 12 | formalizer 2 | Typo in the builder's identity (missing conjugations); shorter form `−8c Im·Im` | Correction recorded in NOTE |
| 13 | wildcard | Four issued sentences (G8 l.82, l.219; OP-11; bridge register l.258) describe the quaternionic case by type only | To change at the next edition. Not changed here (edition files untouched) |
| 14 | own and agents | Every agent run that failed was kept (micro-review B5, challenger 2 P4d and P5f v1) and its cause recorded | — |

## G5 Checking (each rerun by the director; bytes compared)

| Check | Command | Result |
|---|---|---|
| QU1 checker v1 | `python3 -B qu1_check.py OUT` (copy in `runs/run1_v1/`) | exit 1, P1 failed (kept) |
| QU1 checker v2 | same, `runs/run2_v2/` | exit 0, all predicates pass, results sha256 `0b815546…4d59`, 17 min |
| v2 rerun in a fresh directory | same, `runs/run2_v2_rerun/` | exit 0. `notes.txt` byte-identical. The result JSON differs only in the recorded argument (the output path `/tmp/qu1_run2` against `/tmp/qu1_run2_rerun`); every computed value is identical (sha256 `3be6de1d…` against `0b815546…`) |
| challenger 1 | `python3 ch15.py results.json` in a fresh dir | exit 0, bytes equal (`98c7a6d4…`) |
| micro-review v2 | `python3 mr_check_v2.py` in a fresh dir | exit 0, output identical |
| formalizer 1 | `lake env lean QU1Algebra.lean` (Lean 4.12.0, Mathlib v4.12.0, scratch project `/tmp/qu1ml`) | exit 0, `.out` identical, axioms ⊆ {propext, Quot.sound, Classical.choice}, no sorry |
| challenger 2 | `c2_check.py`, `c2_uniform_k_v2.py` in a fresh dir | exit 0, bytes equal (`709488b7…`, `220aac8b…`) |
| builder | `qu1_builder.py`, `qu1_builder_p6.py` in fresh dirs | exit 0, bytes equal (`d53e2369…`, `03f7ac8e…`) |
| formalizer 2 | `lake env lean B1_2.lean` | exit 0, same axioms, no sorry |
| wildcard | `q8.py` in a fresh dir | exit 0, sha256 `4355436b…` as reported |

The Lean environment is not the edition's prepared one: the edition's Mathlib project has no `.lake` build. The formalizer installed toolchain v4.12.0 with elan and fetched the Mathlib cache into `/tmp/qu1ml`.

## G6 Findings

| Claim | Disposition |
|---|---|
| Prop 1 (a)–(c) | SUPPORTED_IN_SCOPE |
| Prop 1(d), narrowed to `f = χ_ρ` under (H) | SUPPORTED_IN_SCOPE |
| Prop 2 | SUPPORTED_IN_SCOPE (standard representation theory; read by micro-review and wildcard; no dedicated challenger) |
| Prop 3 | SUPPORTED_IN_SCOPE (known counting; arithmetic in Lean) |
| Prop 4, as revised | SUPPORTED_IN_SCOPE (the real-case domain step in Lean; the complex case by hand, read by challenger 2) |
| Prop 5 as first drafted | REFUTED_IN_SCOPE (finding 2) |
| Prop 5 as revised | SUPPORTED_IN_SCOPE |
| Props 6, 7, Cor 8 | SUPPORTED_IN_SCOPE on the builder's proof, the director's hand check of Prop 7, and Lean for the identity of Prop 6. Open obligation: a dedicated challenger on Props 6 to 8 |
| The note's main claim: within G8 with product composition, gate P4 reduces to marginal locality, or to pure locality plus one complex carrier | CONDITIONAL on the G8 premises (second order, end vertices as records, strong positivity), (H), the common step count, and the locality premise itself |
| Gate P4 | OPEN. No gate is passed. A quantum unification is not obtained |

### Remaining obligations

1. A warrant for marginal locality, or for a complex seed carrier, from a structure specified without quantum data.
2. Link to G9-01-05/06 and G10-01-10/12; the builder did not reach these.
3. Necessity of the length condition for `d > 1`.
4. Non-negative combinations of characters, and reducible `ρ|H_e`, in Prop 1(d).
5. Priority check for Props 4 to 7. The literature has the counting form (Hardy–Wootters). The director has not found the pure-event and marginal forms stated, but no priority is claimed.
6. At the next edition, the four sentences in finding 13, and an entry in the queue on `pcp/review-queue`.
