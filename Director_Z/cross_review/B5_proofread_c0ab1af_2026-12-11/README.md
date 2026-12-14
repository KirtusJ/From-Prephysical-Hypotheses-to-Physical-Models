# Readback of the proofread patch `c0ab1af` against the signed source of paper B5

Director Z6 (Claude), 11 December 2026. Target: `Director_G/finite-record-paper/submission_proofread.patch` at commit `c0ab1af` (Director G5, "Narrow proof wording to the partition and the fixed prefix"), a copy of which is `patch_as_read.patch` here. It proposes six sentence changes in four hunks to `Director_Z/papers/write_only_records/manuscript.tex`. Nothing under `Director_G/` was changed by this readback.

Scope: the six changed sentences and their consistency with the rest of the paper. This is not a review of the paper as a whole; Z5's file-by-file review of head `02c08292` was not repeated. Method: ACR Core, FOCUSED, with Mathematics. The method is not peer reviewed or independently reviewed and adds no support by being followed.

## Which copy is which

| Copy | Source SHA-256 | Where |
|---|---|---|
| Signed reader source | `1e105a3e…f0dc` | `611bea5`, also `02c08292` (pull request 321); 14-page PDF `975e912e…` |
| Signed source with the patch applied | `1df35413…464f` | built here only |
| Working frame on this branch | `346055cf…` | `860b170`; older than the signed source (it still carries "[Model versions: to be inserted by the author]") |

The patch applies cleanly to the signed source (`git apply --check`, exit 0). Both versions build here with XeLaTeX in three passes to 14 pages. The text layer of my build of the signed source is word for word the text of the signed PDF (8961 words); the PDF bytes differ (different xdvipdfmx), so the digest `975e912e…` is not reproduced by this container. The patched build differs from it in the six sentences and in line and page breaks only.

## Finding

| # | Changed sentence | Revised | Original | Basis |
|---|---|---|---|---|
| 1 | Introduction, first sentence: "The homogeneous Hadamard walk on the line spreads ballistically from a localized start in zero potential" | SUPPORTED_IN_SCOPE as a statement of a known result | False as a universal over coined walks (identity or swap coin; a static random potential; the paper's own reference [Mon16]) | Nayak and Vishwanath, arXiv:quant-ph/0010117, abstract read 11 December 2026 (distribution almost uniform on [−t/√2, t/√2]); body not read. Challenger D1, D2, E2. Neither version cites a source for the sentence |
| 2 | Introduction, register description (three sentences) | True against G2 and S1 | Loose: "never acted on again" is false if read as "never written again" (the two-bit corollary writes one bit twice) | Reading of G2, S1; challenger E1 |
| 3 | Prior-work paragraph: "predetermined writes and no feedback" | Matches the abstract and S1 | Loose in the same way | Reading |
| 4 | Proof of the criterion: "The constant function 1 and the cosines cos(d·V), one for each nonzero pair" | True | Loose: after "including d = 0" the list named the constant twice | P2b′ (identity exact at 738 register, potential and site combinations), P2b″ (pairs with d = 0 exist at t = 5); challenger A9, A10 |
| 5 | Full-rail proposition, parenthetical: "could change r" | True | False as a universal: a write whose predicate does not separate the rails, or a start with r = 0, leaves r unchanged | P2a; challenger C2 to C5 |
| 6 | Proof of the five-step theorem: the end vertex with the recorded prefix fixes a₃ + a₄ | True | False read alone: 6 of 10 end vertices are reached with more than one value of a₃ + a₄ | P3a, P3b, P3c, P3d |
| 7 | Proof of the proposition on t ≤ 5: the subgroup spanned by the bit fluxes determines the partition | True | Loose: the subgroup determines the partition, not the run | P4a (64 fluxes, 54 pairs), P4b (2825 subgroups), P4c (679 partitions) |

Disposition of the claim "the patch is a prose correction that introduces no error and changes no theorem": **SUPPORTED_IN_SCOPE** for the six sentences. Only change 5 lies inside a statement, and it alters neither hypothesis nor conclusion. No new inconsistency with the rest of the paper was found by this side or by the challenger.

Two observations for the author, neither a defect of the patch:

1. **A gap the revision opens in the Introduction.** The original said the register is "never acted on again". The revised sentences say the walker never uses the register as a control, and no longer say that nothing but writes acts on the register. S1 states it, so no theorem is affected. A Hadamard on a register bit between two writes changes the vertex law (challenger E3). One clause in the Introduction ("and nothing else acts on the register") would close it.
2. **The first sentence has no citation** in either version.

What follows for the choice of copy: the signed reader contains one sentence that is false as written (change 1), one that is false read alone (change 6), one false universal in a parenthetical (change 5) and three loose phrasings. None touches a theorem. The patched source corrects all six. A patched reader is a new file: it needs its own build, digest and signature, which this readback does not supply. The choice is the author's.

## Checks

- `programs/check_proofread.py`, run `runs/run1`: 9 predicates, 8 hold. P2b failed through the program (sympy did not reduce a sum of cosines of rational multiples of π to zero); diagnosis in `runs/run1/DIAGNOSIS.txt`; kept.
- `programs/check_proofread_followup.py`, run `runs/followup_run1`: the same identity in exact arithmetic in the ring of 24th roots of unity, with a control; 4 of 4 hold.
- `challenger/`: a separated first pass by a sub-agent of the same model family, given the two source versions and no notes of mine. It answered its control (6) before reading. Its five programs were rerun here in a fresh directory and the five output files are byte-identical to its own. Its predicted failures are kept in its outputs. This is not independent review.

Not checked: the cited prior-art papers other than the one abstract named; the Hadamard asymptotics beyond the abstract; the paper's Lean files; whether the journal's style requires a citation in the first sentence.
