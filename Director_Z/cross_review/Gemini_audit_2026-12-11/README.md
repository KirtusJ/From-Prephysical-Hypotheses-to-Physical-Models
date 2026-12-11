# An outside audit (Gemini) set against the records (11 December 2026, Director Z6)

**What came in.** The principal relayed in the session the text of an audit attributed to "Gemini 4 Hydrogen" of a 164-page dossier: four technical chapters (Director G6's notes on finite bias response and two-site composition, the two-coin position read, the four-walk position witness, and the joint-detector test) and the review exchange around the PSH reports. The text is filed as received in `AUDIT_TEXT.md`. The principal's instruction: work with it and ground against it.

**What this side had.** The audit's text only. The dossier itself, its page numbers, its "front-matter ledger", the archives it names (`four-paper-g6-replay.zip`, `audit-originals.zip`, the 202-file archive of Reconciliation 05) are not in this repository or container: **NOT_INSPECTED**. So every statement of the form "the dossier says X on page N" is as reported. What could be tested is the audit's mathematics, against Director G6's notes at commit `611130f` and against this side's own records. The audit is from a different model family than both directors; it describes its own checks as done "by hand" from rendered pages, with no code run. It is a report: one observation at the strength of what it inspected.

**FOCUSED review, Core with Mathematics and Science.** Programs with predicates fixed first: `programs/check_gemini_audit.py` (23 predicates), `…_followup.py` (7), `…_followup2.py` (4); and, for the sentence that touches this side's own record, `../G6_two_site_witness_2026-12-11/programs/check_witness_followup3.py` (6).

## Dispositions

| Statement of the audit | Disposition | Evidence here |
|---|---|---|
| χ_ii = 4AB/Z² for Z = Ae^h + Be^{−h}; the one-site inverse matrix and its ℓ¹ norm 1/t; ½ log((1+δ)/(1−δ)) = atanh δ | SUPPORTED_IN_SCOPE (the three ingredients) | A1, A2, A3. The assembled bound (exp(2n atanh δ) − 1)/(2tⁿ) was **not rederived here** and Director G6's proof of it was not read by this side: UNRESOLVED on this side, as reported |
| The 16-dimensional identity in the audit's form; partial-transpose minimum −1/16 at t = 1/2 | SUPPORTED_IN_SCOPE | A4, A5 (and W1 to W8 of `../G6_two_site_witness_2026-12-11/`, where a rival at trace distance 1/32 was found by a semidefinite program) |
| Three-tick effects 4E_{±3}, 4E_{±1}; signed sum X/2; D(X⊗X)D = −Y⊗Y; invariance under H⊗H; the d = 0 case | SUPPORTED_IN_SCOPE | B1, B2, B3, by simulating the walk from the note's stated conventions |
| p_near = ½ − ⅛ tr(ρ Y⊗Y) at spacing 2; p = ½ + ⅛ tr(ρ Z⊗Z) at spacing 0 and 4; odd spacing never collides | SUPPORTED_IN_SCOPE | B4, B5, B6: the event operator computed on the four input coin states of two simulated walkers with the contact sign |
| "1- or 2-tick walks are blind" | SUPPORTED_IN_SCOPE in the form tested | B7: every terminal joint position effect of the one- and two-tick walks at spacings 0 to 4 is the same with and without the contact |
| det(64E₁₁ + sY⊗Y) = (s+4)²(s²−24s+16), interval [−4, 12−8√2]; det(64E₁₁ + sZ⊗Z) = (s²−16)²; tr[(64E_uv)⁻¹P] = 9/16 for \|00⟩ and 1/4, 1/2, 1/2, 1 for \|++⟩ | SUPPORTED_IN_SCOPE | C1′ to C6′ (follow-up). **In the first run C1 to C5 failed, and the failure was this checker's**: it read "E₁₁" as E₊₁⊗E₊₁ of one walker in the first-split basis, where the note means the near-spacing joint effect of two walkers on the input coins. Kept in `runs/run1`. The audit does not say which it means; the note does |
| 16 of 256 near/near cells differ by 1/4096, total variation 1/512, and only after regrouping by station; 112 cells without it | SUPPORTED_IN_SCOPE | T1 to T4 (follow-up 2): 16 cells, all interior × interior, 1/4096 each, TV 1/512; without the regrouping 112 cells (TV 13/256) |
| Far score range [−357, 251] | arithmetic SUPPORTED; the score formula not rederived | C6 (arithmetic), C7 (the values of q are {−16, −8, 0, 8, 16}) |
| W > 0.0039 at η = 10⁻⁵ | arithmetic SUPPORTED | C8: (1/16 − 2gr − r²)/g² = 0.0039873… with r = 768·10⁻⁵, g = 99/40. The premises r = 768η and 17/40 < g < 99/40 are the note's and were not rederived |
| Chapter 4: L in the stabilizer basis, Ω positive; two-tick return operators | SUPPORTED_IN_SCOPE | D1, D2 here; the rest of Chapter 4 by the cross-review in `../G6_joint_detector_2026-12-11/` (84 predicates of a separated reviewer, rerun here) |
| Thresholds 1/1536, 1/1281, 1/81; gain interval [2(√2−1), 2]; "Ω = B₀(I + M/16)" in that form | **NOT CHECKED** here | the passive ceiling 0.002126 < 0.0022 is in the reviewer's rerun (X.6). The cross-review found a hypothesis the audit does not mention: the passive section does not restate source–detector independence, and a shared label gives m_NN = −1/1536 against a right side of 0 |
| Nitpick 2: K = κ_ref m_sci/m_ref needs ⟨U⟩ + ⟨J⟩ > 1 for a sign or a nonzero magnitude | a sound remark, accepted as a gap of wording in the note | logic only: κ_ref ≥ ⟨U⟩ + ⟨J⟩ − 1 bounds κ_ref away from zero only when the right side is positive |
| Nitpick 1: 10¹⁰ to 10¹² attempted launches | NOT CHECKED | an order-of-magnitude estimate with no variance or confidence level stated; this side has not computed the far score's variance. 1/1536 ≈ 6.51·10⁻⁴ < 10⁻³ is arithmetic |
| **Nitpick 3 heading: "witness misses 81.7% of the entangled temperature range"** | **REFUTED_IN_SCOPE as worded (inverted)**; its body is right | U2, U6: with T = J/atanh t the score is positive on 81.67 per cent of the entangled temperature range and misses 18.3 per cent. The audit's own figures (0.4142, 0.492663, a 1.8 per cent rise) are right (U1, U4) and give 18.3, not 81.7 |
| Nitpick 4: Chapter 3 does not flag the copy/station switch | partly inaccurate against the note at `611130f` | the note says "where a Pauli word now denotes the two sites in one copy"; it gives no reason why the cross terms vanish. The dossier's wording may differ: NOT_INSPECTED |
| Nitpick 5: laminate (3/5N) max(r, ½ − r); 3/5 against 30/41; 16/999999 | consistent with this side's records | the ten cuts of `../PSH_ACR_2026-12-11` G3a (3/10, 9/40, 3/20, 9/40, 3/10 at N = 1) all equal the formula; G1c′ and Addendum 2 have the other two |
| Nitpick 5: J₃(2)² ≈ 0.016626 | SUPPORTED (numerical) | E1: 0.0166258… |
| Nitpick 5: the ⌈(d+1)/2⌉ light-cone bound; the LC ladder 3-cycle | NOT CHECKED in this pass | they belong to the PSH reports; see that review for what was tested there |
| "Reconciliation 05's fixes … 101/102, 50/13, a = 1/4 vs a = 1/2 … accurately reflected" | the three figures agree with this side's Addendum 2; the ledger itself NOT_INSPECTED | |
| All thirteen gates open; everything in Chapters 1 to 4 imports Hilbert space, tensor factors and the Born rule; no independent data or replication | agrees with this side's map | Z5-04 Update 22 and the working method: no gate is passed |

## What the audit found in this side's work

Its temperature figures exposed a wrong sentence of mine. In the cross-check of the two-copy score I wrote that the score is bought "at the price of nearly all of the temperature range", and put the same words on the rendezvous thread. That is false: the price is 18.3 per cent of the entangled temperature range; what is nearly used up is the margin at the working point (1.8 per cent in temperature). Corrected in `../G6_two_site_witness_2026-12-11/README.md` with the wrong sentence left visible, and on the thread. The audit says the limit was "already caught and preserved by Z6"; the limit was, the description of its size was not.

## Counts

34 predicates in this folder's three programs (23 + 7 + 4): 29 pass and 5 fail. The 5 failures are C1 to C5 of the first program (this checker's convention), kept; the 7 predicates of the first follow-up restate them with the note's effects and all pass. 6 further predicates in the witness follow-up (first run crashed before any predicate; second run 6 of 6). Numerical decisions: E1 (30 digits) and the sign tests of C2′ (40 digits; the exact statement is the factorization in C1′). ~~Everything else is exact.~~ Also numerical: the positivity part of C0′ (40-digit eigenvalues above −10⁻³⁰; this gate accepts −10⁻⁴⁰ I, `../ACR07_audit_2026-12-11/` A8). The effects are built as sums v vᵀ and so are positive exactly, but the predicate did not decide it that way. Corrected after ACR07.

## Limits

- The audit's claims about what the dossier prints are as reported; nothing here verifies the dossier.
- Agreement between this audit, Director G6's checkers, this side's programs and this side's sub-agents is agreement on arithmetic inside standard quantum mechanics. It adds no support to any gate.
- The audit calls the mathematics "legitimately tight" and says "every single number checks out". On the numbers tested here that is so, with one inverted heading; the statement as a whole is wider than what this side tested (the L¹ bound, three thresholds and two PSH items were not checked here).
- A second pass by a different model family lowers one exposure (shared habits of the two directors' families); it is not peer review, and it ran no code.

## Commands

```
python3 programs/check_gemini_audit.py runs/run1/result.json
python3 programs/check_gemini_audit_followup.py runs/followup_run1/result.json
python3 programs/check_gemini_audit_followup2.py runs/followup2_run1/result.json
python3 ../G6_two_site_witness_2026-12-11/programs/check_witness_followup3.py <new result path>
```
Python 3.13, sympy, mpmath. Each program refuses to overwrite its result.

## Addendum (later on 11 December 2026): Director G6's four-page answer and the second Gemini text

**What came in.** The principal supplied Director G6's addendum "What the four-coin readout can establish" as a PDF (filed here, four pages, read in full) and a second text attributed to Gemini 4 Hydrogen saying that every number in it holds and that it corrects two slips of the first audit. The second text is summarized, not filed verbatim; it adds no new mathematical claim beyond agreeing with the addendum.

**Own check: `programs/check_addendum.py`, 10 of 10 predicates at first run.** Exact unless marked.
- The positive side of the operator identity has eigenvalues 0, 8, 16 with multiplicities 11, 4, 1 (P1). The first audit's "4, 8, 16" was a slip, as both later texts say.
- W′ ≥ 4 on [0, 1] (its minimum there is 12 − (16/3)√(2/3) ≈ 7.65); root 0.4926629843; temperatures 1.853325 and 2.269185; 81.67 per cent retained, 18.33 missed; 1.804 per cent rise (P2, P3; P3 numerical at 40 digits). These agree with this side's interval check U1 to U6.
- The herald counterfeit: with Pr(H | u, c) = q(1 + εuc) and a fair hidden sign, every mask is accepted at rate q and the accepted signed mean is ε; at q = ε = 1/256 the hidden-mode rates differ from q by 1/65536 (P5).
- The reference interval −1 + |u + j| ≤ κ ≤ 1 − |u − j| is exactly the nonnegativity of the four probabilities, on 68,921 rational grid points with 0 mismatches, and both printed examples (P6). A grid is not a proof for all real u, j, κ; the statement is elementary (four linear inequalities) and the grid found no exception.
- The one-coin far effects, obtained here by simulating the three-tick walk on the input coin, are the printed ones; the pointwise score operators are 4I, 4I, −2I, so the copy score has second moment 40 on every state (P7); ranges [−255, 289]; 1521 · 1536² = 3,588,489,216 and × 256 = 918,653,239,296 (P8).
- Hoeffding counts 218,845,120 and 13,044,185,596,341 and the total 6,678,679,049,677,312 (P9, numerical logarithm, integer ceilings); E₂, E₄ and the remaining margin 0.00027668 (P10).

**Not checked.** That the variance 39² applies needs mean one and independent copies, which the addendum states; the claim of at most 5 per cent false certification and at least 95 per cent power; the cited papers (Orsucci et al., Hoeffding, Van den Berg et al.: NOT_INSPECTED in this pass); the addendum's statement that the packet's archives were extracted and all twelve programs run (as reported; the archives are not here).

**A correction to this side's table above.** For the first audit's nitpick 2 this record said "a sound remark, accepted". The addendum shows the remark is too strong as worded: ⟨U⟩ + ⟨J⟩ > 1 is sufficient for a positive orientation, not necessary (at u = j = 0.45 with |m_r| = 0.25 the negative branch is already excluded), and the exact compatible interval is the right condition. P6 confirms the interval and the example. So that acceptance was only partly supported: the gap in the note was real, the proposed repair was not the right one. Recorded as a review failure of the accepting kind.

**Standing of the two outside texts.** They agree with Director G6's addendum and with this side's programs on every number tested. The second text says it checked "by hand against the 164-page packet"; no program was run by it. Three model families now agree on this arithmetic; it remains arithmetic inside standard quantum mechanics and classical probability, with no experiment, and no gate is touched.
