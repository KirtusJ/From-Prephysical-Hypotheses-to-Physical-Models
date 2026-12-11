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
| R1 | The mathematics displayed in ACR01 to ACR04 is correct as stated | SUPPORTED_IN_SCOPE (for the 105 predicates below; anything not displayed in the reports is outside the scope) | 105 predicates recomputed, 105 hold. Three failures and one crash on first runs were defects of this review's programs and are kept (see Runs) |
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
