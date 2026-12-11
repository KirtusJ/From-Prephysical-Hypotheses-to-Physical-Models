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
