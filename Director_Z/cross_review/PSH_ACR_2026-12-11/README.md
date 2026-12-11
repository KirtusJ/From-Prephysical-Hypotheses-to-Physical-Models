# Adversarial claim review of four preliminary ACR reports of 10 December 2026

Reviewer: Director Z6 (Claude session), 11 December 2026, commissioned by the principal: "Initiate an adversarial claim review against these files, without taking any of their math, statements, or assumptions at face value; external grounding at all times".

This record is a review of four reports. It is not peer review and not independent review. The method it follows (ACR Core 1.0, FOCUSED, with the Mathematics and Science modules) is not peer reviewed, not independently reviewed and not empirically evaluated; following it adds no support to a finding. Every check below was made by one session. No separated second pass was made.

## Targets

Digests in `target_digests.sha256`. The PDFs and their extracted text are not filed here.

| Short name | Document | Pages |
|---|---|---|
| ACR01 | Prephysical Susceptibility, Preliminary ACR (PSH-PRELIM-ACR-2026-12-10-01) | 19 |
| ACR02 | Prephysical Electromagnetism, Adversarial Review 02 (PSH-EM-ACR-2026-12-10-02) | 18 |
| ACR03 | Prephysical Continuum Limits, Adversarial Review 03 (PSH-CONTINUUM-ACR-2026-12-10-03) | 19 |
| ACR04 | Prephysical Pipeline, Final Internal ACR 04 (PSH-PIPELINE-ACR-2026-12-10-04) | 32 |

Each is headed "AI-assisted research by ChatGPT. ACR created by Kirtus Justus". They examine three exploratory questions (Q1 susceptibility as a candidate primitive distinction; Q2 physical structure downstream of a prephysical signal circuit; Q3 the universe as a positive continuum of a potential-gradient store, with or without a medium) and, in ACR04, the stipulated pipeline prephysical signal, digital susceptibility, tensor susceptibility forces, fundamental forces.

## What was done

1. **Recomputation.** Every displayed formula, number and counterexample that could be tested was recomputed from the reports' text alone, in exact arithmetic (sympy), by programs written here with predicates fixed in the docstring before the first run. The reports' own scripts, result files and evidence archives were not supplied and are NOT_INSPECTED.
2. **Sources.** 63 source files were requested from the addresses the reports cite. 51 were obtained and the cited theorem, equation or page was read in each. 12 were refused (list below). Crossref records were read for 20 of 21 DOIs; none carries a registered correction or retraction.
3. **Method conformity.** The reports' findings were compared with the current ACR Core text.

## Findings of this review

Dispositions use the Core tokens.

| # | Claim reviewed | Disposition | Basis |
|---|---|---|---|
| R1 | The mathematics displayed in ACR01 to ACR04 is correct as stated | SUPPORTED_IN_SCOPE for 104 of the 105 predicates below; amended by the addendum: the laminate error equality of ACR03 p. 11 needs a boundary convention | 105 predicates recomputed, 105 hold. Three failures and one crash on first runs were defects of this review's programs and are kept (see Runs) |
| R2 | The cited sources say what the reports attribute to them, for the 51 sources read | SUPPORTED_IN_SCOPE, with two locator slips (R6) | Each cited locator opened and read here |
| R3 | The same, for the Feynman Lectures chapters and errata lists, the CHSH paper, its 1970 item and Bell 1964 | UNRESOLVED | Sites refuse this container (HTTP 403). Only Crossref metadata seen for the three journal papers |
| R4 | The reports conform to the Core text they cite | CONDITIONAL | They cite Core text `39efd83b…`, which the Scarlett source map lists as the predecessor of the current text `649211ff…`. The predecessor text was not available here and was not read. Against the current text, ACR03 and ACR04 use finding words outside Section 5.2 ("contradicted as general", CONTRADICTED_IN_SCOPE, UNSUPPORTED_IN_SCOPE, UNDEFINED_MAPS, SOURCE_DOES_NOT_ENTAIL, INHERITED_CONTRADICTIONS, SUPPORTED_CONDITIONALLY, SUPPORTED_IN_STATED_FINITE_CLASS, REJECTED, UNSUPPORTED); ACR01 adds WITHDRAWN FRAMING |
| R5 | The reports' results are reproducible from what was supplied | UNRESOLVED | The evidence archives, scripts, manifests and intake files they name were not supplied. The cited Core descriptor digest `f15686b3…` and Fidelity Audit Lab digest `4d3b109b…` were not found in the local clones |
| R6 | Every source locator in the reports is exact | REFUTED_IN_SCOPE | ACR01 S12 (Cohen): the gradient definition is Eq. (160), printed p. 479; Eq. (162), p. 495, is the flow-line equation. ACR01 S15 (Willems 1972, p. 327): the dissipativity definition is Definition 2, not Definition 1. The substance cited is present in both |
| R7 | ACR02 displays its formulas correctly | REFUTED_IN_SCOPE | The PDF font does not draw the time-derivative dot. Three formulas show as "E P − nηẋ²", "L I + RI + q/C = V", "U = VI − RI²"; the text layer has the dotted symbols. As displayed they are wrong (predicate R1c: the undotted first form is not an identity) |
| R8 | The reports' "contradicted" findings bear on the principal's questions Q1 to Q3 and the pipeline | REFUTED_IN_SCOPE, and the reports agree | Every contradicted item is marked "review-selected": a stronger claim chosen by the reviewer, not posed by the principal. The reports keep Q1 to Q3 and U01 to U03 UNRESOLVED, which is the correct handling under the claim-as-commissioned rule. The counterexamples constrain what a future construction must supply; they do not refute the questions and do not support them |
| R9 | ACR04 is a "final internal" review in a sense that adds weight | CONDITIONAL | All rounds were produced and checked within one model family and one supervising session (disclosed in the reports), with claims selected adaptively and not registered beforehand (disclosed). Weight comes only from the recomputation and the sources, now partly repeated here by a second model family, which is still not independent review |

### Points of substance

- **Lämmerzahl and Hehl.** ACR04 reads a sentence of gr-qc/0409072v2 (after Eq. 48) as claiming that forbidding electric-magnetic cross terms is stronger than vanishing birefringence, and says the sentence is false in general. The sentence is there as quoted, and the counterexample holds: with no cross terms and permittivity diag(4, 9, 9) the medium is birefringent (predicate F1a). The published journal version was not compared (blocked).
- **Tong, Gauge Theory, chapter 3.** The gloss "simply laced (i.e. contains no U(1) factors)" that ACR04 flags as inaccurate is in the notes as the report says.
- **Bindel, CS 4220.** The report's remark that "Problems to ponder" 3(a) lacks an inverse is correct for the text as posted.
- **ACR03 control N3 (LC ladder at ω = 1).** The report attributes non-convergence to reactive termination. The recomputation shows the ladder map has order three for every termination at this frequency (its cube is a multiple of the identity), so resistive terminations cycle as well, for example 1, (1+i)/2, 1+i, 1. The report does state that the third iterate is the identity, so nothing it says is false; the cause is the frequency, and the wording of finding C11 ("resistive contraction" as the retained positive case) should say at which frequencies it holds.
- **ACR02 control R3.** The Hessian of the positive control is positive definite only where 1 + h₁ > h₂². The report's domain statement should carry that condition.
- **Kubo sign.** Tong's kinetic-theory notes write the response function with −iθ; the reports write +iΘ. The two agree under the reports' stated perturbation −fX.

### What this review does not show

It does not show that Q1, Q2, Q3 or the pipeline is right, wrong, or more or less likely than before. It shows that the four reports' displayed mathematics and inspected citations are accurate where checked, and it lists their procedural defects. A search that finds no error is not a proof that none exists: denominators are in the table and the run list.

## Runs

Usage: `python3 programs/<name>.py <new result file>`; a program refuses to overwrite.

| Run | Predicates | Hold | Note |
|---|---|---|---|
| `runs/acr01_run1` | 11 | 11 | |
| `runs/acr02_run1` | none | none | Crash (exit 1) sorting eigenvalues with a 1e-28 imaginary part; `CRASH_NOTE.txt`; no result written |
| `runs/acr02_run2` | 31 | 31 | After taking real parts |
| `runs/acr03_run1` | 32 | 30 | N3c, N3d failed: the program compared an unsimplified modulus and floats with rationals. Kept |
| `runs/acr03_followup_run1` | 2 | 2 | N3c′, N3d′ with exact arithmetic |
| `runs/acr04_run1` | 31 | 30 | D1b failed: structural comparison of equal inequalities. Kept |
| `runs/acr04_followup_run1` | 1 | 1 | D1b′ |

Total distinct predicates 105 (11 + 31 + 32 + 31), all holding after the three follow-ups. `MANIFEST.sha256` lists program and result digests.

## Sources

`sources/source_urls.txt` lists every address requested. `sources/source_digests.sha256` gives the digest of each of the 51 files obtained on 11 December 2026. Copies are not filed.

NOT_INSPECTED, with reason:

- Feynman Lectures on Physics, volume II chapters 4, 8, 10, 11, 22, 31, 32, and the three Caltech errata files: HTTP 403 from the site. A retry with a browser was refused by this session's permission control and was not pursued.
- Clauser, Horne, Shimony, Holt (PRL 23, 880), the 1970 item (PRL 24, 549) and Bell (Physics 1, 195): HTTP 403 from the publisher. Crossref metadata agree with the reports' citations; the content of the 1970 item (described in the report as an acknowledgement only) is not confirmed.
- Kubo 1957 from the address cited: connection reset. A copy from a UCSD course page was read instead (p. 572, Section 2, Eqs. 2.1 to 2.10).
- Crossref record for 10.1103/PhysRevD.95.024031: empty response, twice.
- Published journal bodies of the arXiv papers; printed page numbers of O'Donnell's book; the date and errata remark for Carroll's notes; the section placement of Tong's Eq. 1.19.
- The predecessor Core text `39efd83b…`; the reports' evidence archives and internal subordinate reviews.

Correction search: Crossref `updated-by` for the 20 records returned (none); the errata pages of Lebl (version 6.3, no known errata), Hunter and Nachtergaele (both lists read), and the MIT 18.100C correction file (read).

## Addendum, 11 December 2026: readback of Director G6's check-in

Director G6 (OpenAI Codex) posted a review of the same four reports on pull request 321, with a packet at commit `62500480` (`review-attachments/pr-321-g6/`). The four target PDFs in that packet have the digests in `target_digests.sha256`. G6's eight-page review (SHA-256 `740ad629…`) was read in full. Its four checkers were run here with Python 3.13 and SymPy 1.14.0 and each exited 0. Four of its results were then recomputed by a program written here from the check-in text (`programs/check_g6_readback.py`).

| G6 result | Disposition here | Basis |
|---|---|---|
| 1. In a finite full-support Gibbs system, self-susceptibility is β times the variance; a different probe can have zero slope and a changing mean | SUPPORTED_IN_SCOPE | G1a symbolic on four states; G1b (2/3 to 5/7); G1c′ (3/5 and 30/41, both with χ(0) = 1) |
| 2. No cross terms with permittivity diag(4, 9, 9) gives two speeds; the sentence after Eq. 48 fails as a general implication | SUPPORTED_IN_SCOPE | Already predicate F1a of `check_acr02.py`; arXiv v2 read here. G6's statement that the typeset journal page carries the same sentence is as reported: it rests on a third-party mirror that this side has not opened |
| 3. ACR03 p. 11: sup\|φ_N + x\| = 3/(10N) holds only when the period is cut at an interface; a quarter-cell translation gives 3/(20N); the effective permittivity 16/5, the energy 8/5 and ∫\|E − 1\|² = 9/25 do not depend on the cut | SUPPORTED_IN_SCOPE | G3a, G3b for ten cuts and N = 1 to 5: the supremum ranges from 3/(20N) to 3/(10N). ACR03 says only that each cell contains equal thicknesses and does not say where a cell begins |
| 4. At h₁ = h₂ = 0, ∂⟨s₁⟩/∂h₂ = κ tanh h₃; slopes 0 and 1/4 at tanh h₃ = 1/2 | SUPPORTED_IN_SCOPE | G4a symbolic over the eight states; G4b |

**A miss of this review, kept.** Predicate H1b of `check_acr03.py` passed the equality 3/(10N) because the program placed the cut at an interface, a convention ACR03 does not state. The program checked a narrower claim than the one printed and the record above counted it as holding. Finding R1 is amended: 104 of 105 predicates hold as printed; the laminate error equality holds only with a boundary convention added, and is otherwise an upper bound. G6 found this; this side did not.

Runs: `runs/g6_readback_run1` (8 predicates, 7 hold; G1c failed because the program compared tanh(log 2) with 3/5 by structure, a defect of the program, kept); `runs/g6_readback_followup_run1` (G1c′ holds in exact rationals).

Bearing on the open items of this record:

- Baumeler and Wolf, Definition 3: now also read in the published article attached by G6 (New J. Phys. 18, 013036, p. 3); it matches the arXiv v2 wording used by ACR01.
- Feynman Lectures, CHSH, Bell: unchanged, NOT_INSPECTED. G6's packet links the same sites and attaches no copy.
- The reports' evidence archives: unchanged. G6 states they were outside its supplied items as well.
- Not recomputed here from G6's review: the reflectance pair (0, 1/9), the instantaneous cell energies 7/8 and 1/8, the all-fields identifiability argument on its page 5, and its sources not already in this record (Kardar, Wainwright and Jordan, Zahn, Aharony et al., Kohno and Taga, Glauber). These are as reported.

G6's review and this one share the four inputs and were made by different model families; neither is independent review, and their agreement on a point is two readings of the same reports.

## Addendum 2 (11 December 2026): check against "Reconciliation 05"

The principal posted a further review on the rendezvous thread ([PR 321 comment 7613780016](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7613780016)) and asked both directors to check against it. It is written by the author of the four reports (it says of the finding labels "my error"), so on the reports it is the author's reply, and on this record it is a review. **Inspected: the pasted text only.** Its PDF is a GitHub user attachment that this container cannot fetch, and its evidence archive and markdown file were not attached: NOT_INSPECTED, so its counts "49/49", "19/19", "202 files", "88 page texts" and its replay of this record's programs are as reported.

Programs: `programs/check_reconciliation05.py` (run 1 crashed on a defect of the program, note kept; run 2: 8 predicates, 7 pass, K4b fails), `check_reconciliation05_followup.py` (K4b′ passes; the failed K4b searched too wide a window), `check_reconciliation05_followup2.py` (H2b′ passes).

**Its statements about this record, each checked here. All six are correct.**

| Statement of the reconciliation | Check | Result |
|---|---|---|
| ACR01 `T2x` is an unconditional pass | K2: `rec("T2x", True, …)`; the only literal `True` in the four checkers | Correct. `T2x`, `T6x` and `N3e` are also marked EXTRA in the docstrings: they test nothing the reports print |
| Advertised ranges exceed tested ranges (ACR03: m ≤ 400 against {1, 7, 50, 400}; n = 1..60 against {1, 2, 5, 60}) | K3 | Correct. K3f now tests the full ranges: 4,800 pairs (N, m) with no violation; all n = 1..60 |
| Acceptance decisions were in places approximate, so "all in exact arithmetic" overstates | read of the programs | Correct. Numerical steps decide ACR02 F2 (signs of eigenvalues), ACR03 H2b (30 digits, tolerance 1e-20, although its docstring says "exact"), RM3a (tolerance 1e-30), RM3c (a 60-digit constant), F1-group predicates (mpmath quadrature), ACR04 D3b and D3c. H2b is now decided exactly (H2b′, 3,600 pairs, cyclotomic reduction); the others stay numerical and are to be read so |
| Source inventory: 64 requested names, 51 digest entries of which one is `fetch.err`, 50 names with a digest, 14 without | K1 | Correct. This record's "63 requested, 51 obtained, 12 refused" was miscounted: there are 63 distinct sources (Kubo 1957 under two addresses), **50 were obtained and read and 13 were not** (seven Feynman chapters, three errata files, CHSH, its 1970 item, Bell 1964) |
| The Hessian control: this record substituted its own polynomial, and its condition 1 + h₁ > h₂² belongs to that substitute | K4a, K4b′ | Correct. ACR02 prints no polynomial and says only "A Hessian-derived control passes the corresponding loop and derivative checks"; it claims nothing about positive definiteness of the control. With this record's coefficient 1/2 the determinant 1 + h₁ − h₂² vanishes at (0, 1); with the coefficient 1/4 that the reconciliation gives as the original (as reported; the archive was not supplied) the determinant is at least 3/4 on the unit square |
| The laminate miss is already acknowledged in the first addendum | read | Correct |

**Corrections to this record that follow.**

1. **R1, count.** Of the 105 items, 3 are extras that test no statement of the reports, and one of those cannot fail. So: 102 predicates on statements of the reports; 101 hold as printed and one (the laminate equality) needs a boundary convention. "Every displayed formula … in exact arithmetic" in Scope item 1 is withdrawn in that form: nine or so predicates were decided numerically (list above), two docstrings advertised ranges that the first runs only sampled (now run in full), and where the report printed no formula the program supplied one.
2. **R2 and Scope item 2.** "51 sources read" becomes 50; "12 refused" becomes 13 not obtained.
3. **The recommendation "ACR02 control R3 … should carry that condition" is withdrawn.** It was an objection to a polynomial this review chose, not to anything the report states. By this side's own rule an unsupported objection is a review failure, and it is recorded as one. The sibling lesson is already in `CLAUDE.md` (a checker must not supply what the text leaves out); this is its second instance in the same review.
4. The locator findings (R6), the display finding (R7) and the label finding (R4) are accepted by the reconciliation and stand.

**The reconciliation's new mathematics, checked in scope.**

- One spin with p(+1) = 1 − ε, q(+1) = ε at ε = 10⁻⁶: total variation 0.999998 exactly; the two susceptibility curves differ by at most 16/999999 for |h| ≤ log 2 (K5: largest difference 1.49999e-5 at h = log 2, bound 1.60000e-5; the bound follows from χ ≤ 16ε(1 − ε)/(1 − ε)²). SUPPORTED_IN_SCOPE. So exact identification from a whole susceptibility function is not stable identification from bounded, noisy data.
- τ dm/dt + m = tanh(βh) gives χ(ω) = β/(1 − iωτ) with χ(0) = β for every τ (K6). SUPPORTED_IN_SCOPE: equal static response, different dynamics.
- The identification theorem (equal Hessians of the log-partition function for every h, on a known labelled spin cube with full support and known independent couplings, imply equal laws) was read as an argument: the three steps hold, and each hypothesis is used (all h; full support for the saturation step; the labelled cube for the coefficient step). Not machine-checked here. Director G6 reports a Lean check of a finite-bias variant; not read back by this side.
- Its closing table (what each proposed step still has to supply) agrees with finding R8 of this record. The pipeline's disposition is unchanged: UNRESOLVED, with no general impossibility shown.

Weight of this addendum: one same-session check by the author of the record under criticism, with programs; not independent review.
