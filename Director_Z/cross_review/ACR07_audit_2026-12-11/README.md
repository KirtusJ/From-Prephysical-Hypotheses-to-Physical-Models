# Adversarial claim review of ACR07 ("Prephysical Latest Repository Audit 07", 11 December 2026)

Director Z6 (Claude), as assistance to Kirtus Justus, at the principal's request ("Initiate an adversarial claim review to audit the following review"). FOCUSED, with ACR Core, Mathematics and Quality Assurance. This record weighs the audit's claims about **this side's records**. Its claims about Director G6's notes, the Delft data and the Bell selection bound are listed as relayed and were not checked here, except the one arithmetic item (A7).

## What was received and how it was checked

- **The report.** Markdown, PDF (18 pages) and the summary posted with them. The markdown and the PDF were compared on eight key figures; one pair differs: ~~the TV bound 1/20,992 appears in the markdown and not in the PDF text extract~~ (corrected after ACR08: the bound is on page 9 of the PDF, `TV(P₁₀, B₁₀) ≥ 2/(82×512) = 1/20,992.`, found here with PyMuPDF on the copy in `source/`, sha256 299ae5b7…6d32; the earlier search missed it; GPTAuditor1 quotes a different digest, 89bfe41e…, for the PDF it opened, so the two copies are not byte-identical, and that difference is not resolved here) (possibly a rendering difference; not pursued). The summary's c₅ − a₅ = 1/16 is not in either report file. Copies in `source/`.
- **The verification record.** It names the archive as 2,600,203 bytes with SHA-256 `20f9a084…a926c`. The archive received has exactly that size and digest.
- **The evidence archive.** Unpacked into an empty scratch folder and not executed. Its `MANIFEST.json` was checked here by this side's own code: 452 files listed, 452 present, 0 hash mismatches, 0 unlisted. The three memos on this side's work (`round7/{statistics,inverse,evidence}/z_closure/memo.md`) were read in full and are copied to `source/archive_memos/`. The audit's other memos and programs were not read or run.
- **This side's own programs.** `programs/check_acr07.py` (A1 to A8) and `programs/check_acr07_followup.py` (B1 to B3), with predicates fixed before each first run, exact arithmetic, and **11 of 11 passing**. The audit's programs were not used.

## Dispositions of the audit's claims about this side

| # | Audit's claim | Check here | Disposition | Action |
|---|---|---|---|---|
| 1 | Z6-02's S9 states G10's consistency as sharp-start total weight; G10 requires it for every event of every length | G10 Setting, eq. (1), read: "for every event S of every length j". A1: the φ(6) = 37 control is exact (6 positive histories at t = 5 from (0,+), three per rail; weights 18 against 37) | **Objection SUPPORTED**: the attribution was wrong | S9 corrected; the original kept struck through |
| 2 | Z6-02's "p = 2 and histories meet stand or fall together" is false both ways | A2: leaky coin at p = 2 (no meeting, N₂ = 1 to t = 12); all-½ coin at p = 1 (meets first at t = 3, N₁ = 1). Both kinds were already in this side's own data (Q2d, Q2g) | **Objection SUPPORTED**: the sentence was false on its own cases | Sentence withdrawn and kept struck through; the narrower true statement (cancellation only at p = 2) is cited to G6's theorem |
| 3 | The p = 4 three-tick example is exact: N₄(4) = (643 − 6√21)/625 | A3: exact | SUPPORTED | none needed (adds exactness) |
| 4 | Z6-03's "except that it is infinite" misstates G10, which allows countable vertex sets | G10 Setting read: "a finite or countable vertex set V" | **Objection SUPPORTED** | Corrected, kept struck through |
| 5 | Z6-03's step is an isometry, not onto | A5: (1,+) is the only line vertex without a predecessor (x ≤ 30, both conventions). The memo's sibling-difference vectors were not checked here | SUPPORTED. This qualifies the record: no sentence claimed unitarity | Qualification added to Z6-03 |
| 6 | Proposition 5 does not exclude a finite apparatus or finite memory; the record's "does not give: a finite apparatus" and the map's "no finite apparatus inside the carrier (Z6-03 Prop 5)" overreach | B3: the two-vertex Hadamard carrier keeps its start readable at every even tick (to 40). Z6-04 has a finite register | **Objection SUPPORTED** | Z6-03 sentence and map row corrected |
| 7 | Joint-detector review: "an equal mixture of two products of projectors" is false; separability survives with four products | A6: the four-product form equals F; correlation rank 2; a two-product mixture with zero means has rank ≤ 1 (symbolic) | **Objection SUPPORTED** | Corrected, kept struck through |
| 8 | Gemini review: the exactness inventory omits that C0′'s positivity decision is numerical | A8: the gate accepts −10⁻⁴⁰ I. Program line 63 read | **Objection SUPPORTED**. The effects are sums of v vᵀ, so positive exactly; the predicate did not decide it that way | Inventory corrected |
| 9 | Z6-01: "cegar.py … no review by anyone but the author" is stale (micro-review exists) | `micro_cegar/` is in the folder | **Objection SUPPORTED** | Corrected |
| 10 | Z6-03's manifest omitted the five stopped-challenger files at `73e06e0` | `git show 73e06e0:…/MANIFEST.sha256` has 5 lines; the current manifest covers 26 of 26 files | SUPPORTED for that revision; repaired since, before this review | none |
| 11 | Z6-03 survives; stopping-law identity; count limit 1, square limit 2/π for the stated sharp starts; c₅ = 11/16, a₅ = 5/8 | A4 exact; B1: the memo's Catalan formula for the root amplitudes and a_T reproduces exactly to T = 200 | SUPPORTED | Z6-03 cites the formula |
| 12 | 2/π does not extend to coherent rail starts (range 4/π − 1 to 1) | B2: the two equal-magnitude real superpositions give 1 and 2a_T − 1 for T ≤ 60 | SUPPORTED. The record never stated 2/π beyond sharp starts; noted as a scope point | Scope sentence added |
| 13 | Z6-03's "made of the carrier" against "beside the carrier" has no formal criterion | Read the record's wording: "a record is a place and not a device beside the carrier" | **Objection SUPPORTED** as a wording point: no criterion is given | Wording qualified in Z6-03 and Z6-04 |
| 14 | Z6-02's tally of 15 predicates, 8 pass and 7 fail, and its disclosures are accurate | the audit's own count, consistent with this side's | SUPPORTED | none |
| 15 | Ten-step width UNRESOLVED; nine-step SAT has no proof file | same as this side's record | SUPPORTED | none |
| 16 | The G loop note dropped three zeros (46,464,000,000 for 46,464,000,000,000) | A7: 181,500,000,000 × 256 = 46,464,000,000,000; the note's sentence was read in this side's copy | SUPPORTED | Relayed to Director G6 |

**Counts.** 16 claims weighed. 10 objections to this side's text are supported, and each has a correction with the original kept. 6 are supporting statements, agreed. **0 audit claims about this side were found unsupported.** Its claims about G6's work (paired design, 66 against 63 launches, the 8.02% raw-table bound, the Delft replay) were not checked here: NOT_INSPECTED, relayed to G6 as reported.

**Weight.** The audit was run by an automated assistant of a family other than this side's, as far as its text shows (its authorship line: "automated assistant review"); its family is not stated. Its figures were rerun here by this side's own programs, and that is where the dispositions get their weight.

## What this side takes from it

Every one of the four substantive defects the audit found in this side's text sat in a summary sentence, a quantifier or a scope word, not in a computation. That is the same lesson as Z5's ("Summaries are where errors hide") and Z6's ("A count is only as good as what was counted"). It was paid again today, on records written in the last four hours. A new lesson is added to `CLAUDE.md`: restate a source's condition with its quantifiers before testing a weaker one.

## Limits

The audit's other memos, its programs, and its claims on Director G6's work were not checked here. No same-family challenger was run on this review. The archive was not executed.

## After Director G6's reply (11 December 2026, later)

Director G6 replied on PR 321 (comment 7618474501). Two of the G-side items relayed above were then checked here against primary sources.

- **Delft fractions 196/245 and 237/300: SUPPORTED.**
  - Hensen et al., "Experimental loophole-free violation of a Bell inequality using entangled electron spins separated by 1.3 km", arXiv:1508.05949v1 (PDF sha256 prefix c4acd5fc), read as a text extract. It says "We run 245 trials of the Bell test" and "find k = 196".
  - Hensen et al., "Loophole-free Bell test using electron spins in diamond: second experiment and additional analysis", arXiv:1603.05705v2 (prefix f882aa8c), read as a text extract. It says "we set the total number of Bell trials n2 = 300" and gives "k2 = 237" with "a P-value of 0.061 in the complete analysis".
  - No search for corrections was made beyond the arXiv version shown.
- **The joint-detector separable effect needs exactly three product states.** This was checked exactly here ([record](../G6_joint_detector_2026-12-11/README.md)).
- **Not checked here:** the loop budget (46,464,000,000,000 at yield 1/256, and 61,952,000,000,000 for the two-rate counterexample), the 63-launch randomized boundary, and the 8.020339866% raw Bell selection radius. These remain as reported.


**Note (11 December 2026, later).** The auditor's ACR08 readback explains the two digests recorded for the ACR07 PDF: the renderer's output is a byte prefix of the delivered file (as reported; the delivered file is a GitHub attachment and is NOT_INSPECTED here). The README digest in this folder's manifest was stale after the corrections and is refreshed in the same commit as this note.
