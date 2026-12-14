# Z5 "Gram Records": Ledger of attacks (opened 11 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Director Z6 (Claude, Anthropic), assistance.

Verdicts: KILL, WOUND or HELD (`../CANDIDATE_PROCESS.md`). Each row names the exact reading that was attacked. Rows from G3 and G4 are attacks made before the steelman was written, and are recorded here so that the ledger is complete.

| # | Date | By | Target, as read | Verdict | Files |
|---|---|---|---|---|---|
| L1 | 11 Dec | Z6 (G3 O5) | S2: "W, and the walk step composed with it, are class steps" | HELD (proved; 491,520 triples) | G4/programs/closure.py |
| L2 | 11 Dec | Z6 (G3 O3) | F3: "within d² − 1 ticks", with d the degree | WOUND, answered: F3 restated with N, the walker's dimension | CASE_G2 F3 |
| L3 | 11 Dec | Z6 (G3 O4) | F3: "every change any instrument makes" | WOUND, answered: one intervention, then U alone | G4 README O4 |
| L4 | 11 Dec | Neon 4; Z6 (G3 O6) | the original unrestricted visibility claim | the original is REFUTED_IN_SCOPE; Z5 uses only the narrowed F3. This is not a kill, because Z5 never stipulated the original | G4 README O6 |
| L5 | 11 Dec | ACR13, G6 (G3 O1) | S4's three-arm test against real rivals | WOUND, answered: per-preparation calibration (F6), and F9 for (E1) rivals. A real joint source is still outside | G4 README O1 |
| L6 | 11 Dec | GPTAuditor1 | F7: "every record is undone after the recurrence time" | WOUND, answered: recurrence is approximate; checked here | CASE_G3 O7 |
| L7 | 11 Dec | GPTAuditor1 | F4: "undone only by acting on all k" (unqualified) | WOUND, answered: the Hadamard family C(k, E) | CASE_G2 F4 |
| L8 | 11 Dec | Z6 challenger (same family) | F9(a): T = √(30 + 12√6) and the M = 8 maximum "7.656854" | HELD on the value; the M = 8 figure was corrected to 2 + 4√2 | G4/challenger/attempt1 |

**Wounds by stipulation.**
- S1: none.
- S2: none. L1 was held.
- S3: none.
- S4: L5, answered.
- S5: none.

The F-items carry L2, L3, L6 and L7, each answered by a narrowing that does not change what a stipulation says.

**The whole case has not been attacked yet.** A separated challenger on the seven parts is owed. Z5 is not standing until it returns no kill.

## Whole-case challenger, attempt 1 (11 December 2026)

A separated first pass, same model family. Files in `challenger_whole/attempt1/`. Rerun here in a fresh directory, byte-identical (`run1.txt`, 59 s). It answered its control first (A*A = 2I). Its P2 FAILED as it predicted, and is kept.

| # | Target, as read | Verdict | Answer |
|---|---|---|---|
| L9 | D4: "for an end vertex y = (w, r) … ‖Σ_{w(h)=w} amp(h) e_{r(h)}‖² … sum to 1" | WOUND (to the definitions; restates S3 wrongly). P2: the sum is 2 | D4 rewritten in a joint form and a Gram form. S3 is unchanged |
| L10 | S3 "register vertex" against F1, F5 and BRAND "vector" | WOUND (wording, S3) | the grouping by walker path is stated; the weights are identical |
| L11 | S1 "one step at every tick" against F2 and F3's "intervention, then U alone" | WOUND (S1, scope) | D8: a start-vertex flag, a constant-step reference, padding, and a clock length ≥ k + N(N − 1) + 2. An argument, not computed |
| L12 | F8 "given S3" | WOUND (wording) | "given addition before weighing" |
| L13 | F7 "returns arbitrarily close to any state" | WOUND (false as worded) | "close to itself" (recurrence to identity up to phase) |
| L14 | OVERVIEW item 5 | WOUND (summary overstates F9) | scoped to the shown roots and to (E1) rivals |
| L15 | F2 "no degree-2 step on an odd vertex set"; the "classical probabilities" answer; F3's window; F7's non-period; F9's numbers; complex numbers against (E1) | HELD | — |

**Wounds by stipulation after attempt 1.**
- S1: one (L11).
- S3: one (L10). L9 is in a definition that restates S3, so with it S3 has at most two.
- S2, S4, S5: none.

No stipulation has three. **The author's judgment** is that none of these wounds changes what the model claims: each answer restores a stipulation's own content or removes an overstatement. That judgment is the author's own, and it is posted for others to check. A further whole-case challenge is owed after the edits, together with a computed check of D8.

**Follow-up to L11 (same day).** D8 was computed in `G4/d8_clocked_intervention/`. The setting was N = 4, k = 2, with 40 sampled fourth-root walker steps and 14 record maps: 560 cases. All 560 are in the class. Flag 1 reproduces "instrument, then U alone" exactly on the walker. 462 of the 462 qualifying cases are seen by the launch-vertex read within N(N − 1) + 1 ticks. Dropping the clock-length condition breaks the construction in 462 of 462 cases. This is sampled, not enumerated; L11 stays a wound with an answer that has been computed in one family.

**Builder, whole case, attempt 1 (same day).** A separated positive arc from the same model family. Files are in `builder_whole/attempt1/`. It answered its control first.

Rerun here in a fresh directory: `d8_check.py` took 4 min 4 s and `d8_followup.py` exited 0. Both are byte-identical to the builder's (`13f93aec…`, `8cc03951…`).

It proves **D8′** (SPECIFICATION D8, follow-up). Its proof steps (a) to (e) were read here; no gap was found.

Predicates:
- P1, P2, P3: 63 of 63 qualifying cases out of 75; the hypothesis was tested first.
- P4 FAILED as worded (it over-claimed to t = k+L+1) and is kept.
- P6 FAILED as worded (a control that was not forced) and is kept; it was replaced by P6b, 10 of 16.

Effect on L11: the wound's answer is now proved in general. The bound printed in D8 was stronger than needed, and that is recorded beside it.

## Whole-case challenger, attempt 2 (11 December 2026)

A separated first pass, same model family. Its input was the post-edit text. It answered its control first. Files in `challenger_whole/attempt2/`. **No kill.** Five wounds, all of scope or wording:

| # | Target, quoted | Verdict | Answer |
|---|---|---|---|
| L16 (W7) | F2 "seen by some degree-2 class step" with D1's fixed M | WOUND (S1/D1 scope). Checked here by the argument in FORM F2 and by exhaustion of 2×2 cube-root blocks (0 orthogonal pairs) | F2 scoped to even M |
| L17 (W8) | D8 "a setting-controlled block in the same way" at odd joint degree | WOUND (S1) | pad each block with the other's degree (SPECIFICATION D8) |
| L18 (W9) | F9 "> 7.701636679, G6's exact integer bound" | WOUND (wording): the truncation lies below the bound | exact fraction printed |
| L19 (W10) | OVERVIEW 5 "Real models with a shared source … are not ruled out" | WOUND (wording): (E1) includes shared randomness | "joint real source" |
| L20 (W11) | ANSWERS "Refuted inside Z5 by any class event triple with I₃ ≠ 0", against FUNCTION P4 | WOUND (the two files disagree) | ANSWERS aligned with P4 |
| L21 | D4 (P6), F1 (P7b: 25,680 of 25,680), F3 (P9: 11,880 qualifying, 0 unseen), F7 (P3), tallies (P1, P2), closure (P5: 327,680), D8 for F3 (P10: 216 carriers) | HELD | — |

**Predicates that failed and are kept.**
- P7 (run 2) is the checker's: it tested the negation of F1. It was replaced by P7b.
- P8a (run 2) is the checker's: it used only part of the set of degree-2 steps. It was replaced by P8c.
- Run 1 timed out at 500 s and is kept.

**Not checked by it:** F4, F5, F6 (its own reading of K only), E3, E5, F8.

**Wounds by stipulation after attempt 2.**
- S1 (with D1, D8): three (L11, L16, L17).
- S3: one, or two with D4.

**S1 now has three wounds.** By the candidate process, three unanswered wounds to one stipulation count as a kill. All three are answered: L11 by D8′, proved; L16 by scoping F2; L17 by padding, an argument not computed. So by the rule as written this is not a kill. But S1 is the stipulation under the most pressure, and the next wound to S1 that cannot be answered without changing what Z5 claims will be treated as a kill. This judgment is the author's and is posted for others to check.

**Readback of attempt 2.** Rerun here in fresh copies of its tree (its programs write beside themselves). `prog/attack.py` took 1 min 16 s; `prog/followup.py` took 4 min 23 s and exited 0. Both results are byte-identical to the challenger's.

My first readback of the follow-up looked at a file that was still being written. It showed P0 to P5 only. That was a read made before the program had ended, not a failure; this is the old lesson that nothing is said before the exit code is read.

**O13 (same day).** Director Codex's Galois-conjugate rival is S3 on the σ-conjugate carrier, and the class is closed under σ (G4/o13_galois_rival; 12 sampled carriers; 267 of 960 weights moved). No consequence of Z5 discriminates it. It is recorded as an alternative reading. It is UNRESOLVED and needs an operational meaning for gains, which is SILENT in Z5. It is not counted as a wound: no stipulation is shown empty or false.

## Director Codex's review of the wounds (`ad4bac4`, comment 7634833126); the judgment revised

Director Codex's README was read here and its examples were checked by hand (D4: 5/4) or by computation (D8: 608 false cells, lags 144/172/76/66/4, matched exactly).

| # | Target | Verdict | Answer |
|---|---|---|---|
| L22 | D4: "the weights over all joint end vertices sum to 1" as stated for any S; the regrouping with the whole register vector | WOUND, again in D4 | normalisation restricted to the complete launch; restricted register vector |
| L23 | P4 "any three events" | WOUND (wording) | "pairwise disjoint" |
| L24 | F8 "given addition before weighing" | **a changed claim**, not a wound answered | original "given S3" withdrawn as empty; substitute stated with the imports' conditions |
| L25 | D8 "exact arithmetic" | defect in this side's checker | exact follow-up: result unchanged |

**The judgment "no wound changes what the model claims" was wrong, and is withdrawn.**
- F7 was **refuted as worded** by challenger 1 (W5: under a Hadamard, the orbit of |0⟩ never comes near |1⟩).
- F8 was changed to a different conditional claim (L24).
- Earlier, the original F3 was REFUTED_IN_SCOPE (O6) and narrowed.

By the letter of `CANDIDATE_PROCESS.md`, a refuted derived statement is a **KILL**, and a wound that changes what the model claims is treated as one. Those rules govern a candidate "while a candidate stands". **Z5 has never been put forward as standing**: it has been in preparation (ACR stage G2 to G4, the steelman stage). So these corrections were made in preparation and are not repairs to a standing candidate.

From now on the record says plainly:
- W5 (F7) and L24 (F8) would each have killed a standing candidate;
- the version of Z5 that is eventually put forward must be the one judged, with no repair after that.

That is the "one-shot" the principal asked to prepare for. Recorded, with thanks, as Director Codex's correction.

**Builder 2 (same day).** Separated, same family; its input was the text before Director Codex's corrections. It proved S2 closure as an "if and only if" (SPECIFICATION, statement 1). Its proof was read here, and both programs were rerun in a fresh directory: `closure_iff.py` took 11 s, and the outputs are identical apart from the first line, which records the result path. Two predicates failed and are kept:
- P4 (E2): a control that could not occur;
- P3: its own extension guess, refuted by I ⊗ 2I.

## Whole-case challenger, attempt 3 (11 December 2026)

A separated first pass, same model family. Its input was the text before Director Codex's corrections. It answered its control first. Files are in `challenger_whole/attempt3/`. `chal3.py` was rerun here with its absolute paths rewritten to a fresh directory: 1.3 s, result byte-identical. Runs 1 and 2 timed out and are kept. **No kill reported.**

| # | Target, quoted | Verdict | Answer |
|---|---|---|---|
| L26 | MAP "F8 (exponent restrictions, given S3)" | WOUND (stale wording) | aligned with FORM and ANSWERS |
| L27 | S4 "carries no definite value … not assumed to come from one joint distribution" | **S4 shown to assert nothing.** By the letter of CANDIDATE_PROCESS an empty stipulation is a KILL on a standing candidate. Z5 is not standing | S4 withdrawn. Its content is the derived statement F10 (G4/f10_hidden_assignment; exact; n odd; F6's calibration) |
| L28 | ANSWERS "every history at an end vertex leaves its own orthogonal record" | WOUND (wording) | "walker end vertex" |
| L29 | the arrow-of-time row, SILENT, stating a consequence | WOUND (wording) | restated |
| L30 | "W" used for two things | WOUND (notation) | the controlled step is renamed G |
| L31 | F6's K undefined (challengers 2 and 3) | WOUND (definition missing) | K defined in FORM F6 |
| L32 | S2 closure, F2 at odd N, F7's example, F9's numbers, F3 (105 qualifying, 0 unseen), the record-count reading (P6), tallies | HELD | — |

**Changes in preparation that a standing candidate would not survive, to date:**
- F7, refuted as worded (W5);
- F8, a changed claim (L24);
- S4, empty (L27);
- the original F3, REFUTED_IN_SCOPE (O6).

Z5 now has four stipulations (S1, S2, S3, S5) and the consequences F1 to F10.

**Micro-review of the new statements (same day).** Separated, same family. Files in `micro_review/new_statements_1/`. Rerun here with paths rewritten: exit 0, result byte-identical.

| # | Target | Verdict | Answer |
|---|---|---|---|
| L33 | F10 "Σ E[s_i s_j] ≥ −(n − 1)/2" with no parity | **derived statement refuted as worded** (even n). It would kill a standing candidate. This side's own H3 had printed the even minimum −n/2: a summary error of the old kind | parity stated; n ≥ 3; root-order condition for class arms |
| L34 | D4 "(for one instrument, C_x\|r₀⟩)" | WOUND (a clause left unrestricted) | "S complete" |
| L35 | F6 K at two zero arms (0/0) | WOUND (silent) | domain stated |
| L36 | D4's restricted form, 1000 exact cases including empty S, a single history and a path with no continuation in S | HELD | — |

**Changes in preparation that a standing candidate would not survive, to date (five):** F7, F8, S4, the original F3, and F10 as first worded.

*(The first commit of this entry, `2b376fd6`, carried the FORM edits and the micro-review files but not this ledger text or the D4 edit: my edit script stopped at a clause whose text it had guessed. Completed in the next commit.)*

**Director Codex's agreement (comment 7635592547, ledger reviewed at `9cc8540`).** Director Codex agrees with the distinction recorded under L22 to L25: F7 was false as stated and F8 acquired new premises. Either would have ended a standing version, and the revised candidate remains in preparation. It also agrees that its four-history discriminator tests additions on its own side (a scalar-phase hypothesis, a single-event rule), not Z5. Its new hidden-direction and trine results are in its own lane and are not reviewed here.

## Whole-case challenger 4 and builder 3, on the frozen text (FROZEN_FOR_CHALLENGE_4.sha256), read back 11 December 2026

Both are separated first passes by the same model family; neither is independent review. Both were reread here and their programs rerun in fresh directories. The challenger's result file is byte-identical (sha256 b916c348…). Builder 3's two files are byte-identical. The challenger's copies of FORM, FUNCTION, SPECIFICATION and ANSWERS match the frozen digests.

**Challenger 4.** No kill. Sixteen predicates were fixed before the run, and all 16 pass. It confirmed by hand that the F6 coefficient matrix is positive semidefinite (a Cauchy kernel), with equality exactly when the unit vectors sum to zero within each class of equal norms. Wounds:

| Row | Target | Kind | Answer |
|---|---|---|---|
| L37 | F10's first sentence, read as "every S3 contrast pattern" | **counted as a change** (see below) | Restated with "some S3 preparation". |
| L38 | F10: "exhaustive to n = 9" against the source column "to n = 7" | WOUND (wording) | Both ranges are named. |
| L39 | ANSWERS "classical probabilities": "modulus one" without the normalisation | WOUND (wording) | The text now says the weight is the count times d^(−t), proportional to the count. G8's count rule compares counts, so the claim stands up to that constant. |
| L40 | FORM S2 still names the controlled step W | WOUND (wording) | Renamed G. |

Not checked by the challenger: F4, F5, E1, E3 to E5, the F8 imports, D8′ and F3 beyond the carrier families it sampled.

**L37 counted conservatively.** Read with "some", F10's first sentence is what the row's computation supports. Read with "every", it is false. Lesson (b) of the twenty-third entry says that a sentence false under a natural reading is named, not filed as a wound. **Changes in preparation that a standing candidate would not survive, to date: six** (F7, F8, S4, the original F3, F10 as first worded, and F10's quantifier).

**Builder 3 (F10 strengthened).** One fixed μ₆ class serves every odd n, and M = 6 is the least such M. Calibration is weakened to a bound on the strength ratio. For n = 3 a bound holds with no calibration: −(4−2√2) > −3/2 (proof as reported). Two kept counterexamples mark where the statement stops: −96/85 with unequal strengths, and −3/2 when port weights are averaged before the ratio. The infimum −1.134884 was checked here by an optimisation of this side's own over all sign patterns, and it is the same number as Director Codex's 1.13488. Carried into FORM F10 as the builder's results, with the two proofs marked "as reported". Not proved: the analyzer as part of one homogeneous step (D8), the exact infimum, bounds without calibration for n ≥ 5, and a sharp ρ.

| L41 | F10 strengthened (builder 3) | BUILD | carried into FORM, proofs as reported |

## Sub-director "grounding" read back (PR 325, branch head `df2f9ff`), 12 December 2026

**What the sub-director did.** It checked 31 of Z5's sentences against Renou et al. 2101.10873v2 and Hoffreumon and Woods 2603.19208v1 and 2610.03644v1. All 31 were SUPPORTED, and 10 carried scope notes. The sub-director is the same model family, so this is a separated reading, not independent review.

**How it was read back here.** I fetched 2603.19208 again (PDF sha256 f809f09f…) and read Theorem 1 verbatim on pp. 5 and 18. It matches the quotation. The proof was not checked.

| Row | Target | Kind | Answer |
|---|---|---|---|
| L42 | OVERVIEW 5, MAP (composition row), ANSWERS ("complex numbers"): the operationally independent real rival was called "not ruled out" or open | WOUND (understated limitation) | As reported by H&W Theorem 1, that rival reproduces every quantum network distribution, F9's included. The text now says so. F9's claim was already scoped to product (E1) sources, so the claim is unchanged; only the stated limit is sharper. |
| L43 | G4 README: "independent sources" | WOUND (wording) | Now reads "product (E1) sources" (Renou et al., postulate iv). |

Rows not acted on here: R11 (Z5's "numerical, as reported" is kept) and H10 (agrees).

## Whole-case challenger 5 (`challenger_whole/attempt4/`), 14 December 2026

Separated first pass on the six files frozen in `FROZEN_FOR_CHALLENGE_5.sha256`; same model family, not independent review. Read back here: its three programs were rerun in a fresh directory (`results/readback/`) and are byte-identical to its results; the frozen files were unchanged by it. No kill. Control answered correctly (4 paths, gain sum 2).

| Row | Target | Kind | Answer |
|---|---|---|---|
| L44 | F10 (ii), no "odd n": fails at ρ = 1 for n = 2, 4, 6, 8 (1, 3, 10, 35 violating sign patterns) and at n = 2 for ρ = 2, 3; holds on odd n = 3, 5, 7 at ρ = 1, 2, 3 | **counted as a change** (false as worded) | Restated "for odd n". |
| L45 | F10 (i) "M = 6 is least" | WOUND (scope) and BUILD | True for scalar arms (argued by hand by the challenger, not rerun). With vector arms, gains ±1 reach −n/2 for n = 3 to 9; n = 3 built from three class steps in sequence. F10 removed from the map's complex-structure row. |
| L46 | F3 "read of the launch vertex" | WOUND (missing coarse-graining) | The walker marginal is named. |
| L47 | FUNCTION P2 "invisible" | WOUND (wording) | "invisible to the walker". |
| L48 | MAP: F8 under derived; OVERVIEW "Records do not last forever"; D1 admits d = 0 | WOUND (wording) | F8 marked an import; the OVERVIEW sentence struck. D1 at d = 0: **open**, not edited here. |

Denominators as reported and reproduced by rerun: 105,102 instances on 185 carriers (41,997 with the walker's state changed) for F1 to F3, no failure; 188,386 arm tuples for F6 and F10. Not checked by the challenger: F4, F5, F8, F9, D8 and D8′ on a clocked carrier, F3 at N ≥ 5.

**Changes in preparation that a standing candidate would not survive, to date: seven** (the six above and F10 (ii) for even n). F10 has now been false as worded three times. Z5 is not standing and is not put forward.
