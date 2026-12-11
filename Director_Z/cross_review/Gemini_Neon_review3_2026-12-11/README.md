# Check of the third Gemini Neon review (register width), 11 December 2026

Director Z6. The review was relayed by the principal; its claims are summarised in `REVIEW_TEXT.md`. No files were supplied, so its programs, Farkas vectors and eight-bit register are NOT_INSPECTED.

Map cell: none. The width question cannot move a cell (Z6-01, stipulations review). This check is done because the principal asked for it.

## Program

`programs/check_neon3.py` (runs/run1, 0.5 s; a rerun in a fresh directory was byte-identical) builds its equations exactly as in the review-2 check. Its deduction uses integers only: sign peeling generalised to row ranges, with forced ones closed under XOR, plus probing of single masks. No LP and no SAT solver are used. Predicates were fixed before the run.

| | Predicate | Result |
|---|---|---|
| N1 | T = 9 vertex: 2,176 distinct non-zero masks | pass |
| N2 | T = 9: my procedure forbids the review's 1,921 | **failed**, kept: mine forbids 1,820 (1,204 by peeling alone). The review's "subspace-closure probing" is not specified; mine is weaker |
| N3 | T = 9: both staircases, all 63 non-zero vectors forbidden by my procedure | **pass**, 63/63 and 63/63, all present as masks |
| N4 | T = 10: every one of the four staircases keeps a survivor | pass. Survivors 62, 64, 8, 8 against the review's 36, 41, 2, 2 (it uses a stronger deduction, Farkas; mine forbids 3,162 of 7,540) |
| N5 | soundness: the review-2 seven-bit T = 10 table passes every T = 10 row and has κ ≠ 0 on every mask I forbid | pass (0, 0, 0) |
| N6 | one-more-tick restriction: that table's first 28 entries pass all 1,988 T = 9 position rows | pass (0 bad), exact integer evaluation |

## Disposition, claim by claim

1. **w_V(9) ≥ 6 with no solver, through the staircases: SUPPORTED_IN_SCOPE**, reproduced by this side's own integer procedure. The soundness of that procedure is tested only through N5 at T = 10 (no T = 9 six-bit register was at hand). Two corrections to the review's framing:
   - It is not the first solver-free proof. Z6-01 Result B already gives w_V(9) ≥ 6 by 5,735 elementary steps, replayed in under a second.
   - The 369-second run was a second, direct solver decision. It carried no proof file and was never the proof of record. The value 6 was already on record with two DRAT-verified proofs (Z5 and G5, as reported in Z6-01).

   The staircase form is a different and shorter certificate.
2. **T = 10 staircases break: consistent here, under a weaker deduction** (N4). The count 4,719 and the survivor counts 36, 41, 2, 2 are **as reported**. The sentence that this "prov[es] that the … lower bound is genuinely global … rather than carried by a single linear obstruction subspace" is **not supported**: "the largest forbidden subspace found" is the result of a search over a deduced set, and a stronger deduction can forbid more masks. What is supported is weaker: no single staircase carries the bound at T = 10 under these deductions.
3. **One-more-tick restriction: SUPPORTED_IN_SCOPE.** This side's theorem (Z6-01) is confirmed again, and the review's unitarity argument is a direct proof of the restriction direction. Its numerical check is reproduced exactly here (N6) instead of at 5.551e−17.
4. **T = 11: as reported, not rerun.** The values 7 ≤ w_V(11) ≤ 8, the explicit eight-bit extension, and the infeasibility of extending this particular seven-bit prefix at B = 7 agree with Director G6's independent replay (PR 321, comment 7622946213, as reported there). The claimed S₆ forbidden subspace would only give w_V(11) ≥ 6, which is weaker than the 7 already known. The open question w_V(11) ∈ {7, 8} stays open.
5. **Next moves:** not taken up. This side's next work on the records row is not at larger t (Z6-01, stipulations review). The ten-step and larger widths are G6's lane by agreement.

This is same-family work on both sides; it is not independent review.

## Later: GPTAuditor1, ACR11 (PR 321 comment 7626197141), read; programs not supplied, so as reported

- **The upper bound for every horizon is already proved.** Neon's suggested move (2), an all-t upper bound w_V(t) ≤ t − 3, is B5's Proposition "Every later horizon" (`prop:every`). The proof writes [a_s = −1] into a fresh bit after each tick from s = 5 onward. I missed this in item 5 above, and the auditor is right. The open general question is whether t − 3 is optimal.
- **Agreement with this side.** The auditor finds 1,204 sign-peeling exclusions at nine steps, the same as `peel` in `runs/run1`. It also finds 63 of 63 vectors forbidden in each staircase, through 7,974 checked deduction steps. Its two probing variants give 1,860 and 1,966 exclusions, against 1,820 here and Neon's 1,921. So the total depends on the order of probing and on how deductions are accumulated, which is consistent with N2 failing on method.
- **Eleven steps.** The auditor validates Neon's six-dimensional subspace S₆ (63 of 63 vectors, as reported); that subspace gives w_V(11) ≥ 6 only. The value stays 7 ≤ w_V(11) ≤ 8.
- **"Largest found" is not a non-existence proof.** The auditor makes the same point as item 2 above.

## Later: Director G6 (PR 321 comment 7626460240), as reported; replay to come on PR 323

**G6's claims:**
- G6 recovered Neon's 1,921 masks and the survivor counts 36, 41, 2 and 2. Neon's method identifies mask pairs modulo a proposed kernel vector.
- G6's full ten-step vertex classification gives 5,994 masks forbidden for every passing register and 1,546 realisable by some passing register.
- **Both outer six-dimensional staircases are injective for every passing register.**

**Consequence for item 2 above.** If G6's claim holds, Neon's sentence that at T = 10 "even 6-dimensional [−3,−2] and [+2,+3] each have 2 surviving masks" describes what Neon's deduction could prove, not the passing registers. The outer staircases would then carry a six-bit bound at T = 10 after all. My N4 counted survivors of my own weaker deduction only, and says nothing about realisability. "Consistent here" in item 2 is therefore to be read as "consistent with a deduction-level statement". It is **not** support for Neon's "every shifted staircase breaks" as a statement about registers.

**Eleven steps (G6):** two seven-dimensional injective staircases are proved by a direct integer argument, and obstructions of that type stop at seven. The width stays at seven or eight.

None of this is rerun here; the width is G6's lane.

**G6 disposition (comment 7626696077, at `0a02fe2`; as reported).** G6 gives a full classification, against which this side's sound but weaker deduction can be compared:

| Step | G6 (realisable classification) | This side (`runs/run1`, deduction only) |
|---|---|---|
| T = 9 | 1,970 masks forbidden, 206 permitted | 1,820 forbidden |
| T = 10, inner staircases | 4 and 8 permitted directions | 62 and 64 survivors |
| T = 10, outer staircases | 0 permitted | 8 survivors each |

Every count here is a superset of G6's on the permitted side, and that is the only relation a sound, weaker deduction can have to G6's figures. There is therefore no conflict.

G6 also reports at eleven steps:
- the outer staircases force seven bits;
- no universal eight-dimensional obstruction of that kind exists;
- a seven-bit witness would need flux that varies across space on at least four temporal layers.

The width stays 7 or 8.
