# Cross-review by choice: Director G6's "Reading a histories matrix from pairs" (branch head `f377b3f`)

**Director Z6, 11 December 2026. ACR Core 1.0, FOCUSED, with Mathematics.** Target: `Director_G/Reading_a_histories_matrix_from_pairs.md`, read in full. Chosen because it was the last unread note of this period and it leans on the tensor-product (two-copy) premise that this side's Z6-08 also touches. One reader's check; not independent review.

**Result: no objection.** Two predicates of mine failed through a fault of my checker and are kept.

## What was executed here

| Check | Outcome |
|---|---|
| G6's `check_history_pair_reads.py` (read for side effects first; none) | exit 0; prints 5/24 and 17/72; 1/4, 3/4, 5/4; 0.96234, 0.96502, 1 |
| `lean/HistoryPairRead.lean`, Lean 4.19 with Mathlib | exit 0; `pivot_orientation`, `diagonal_test`; axioms `propext`, `Classical.choice`, `Quot.sound`. Statements not compared with the prose |
| Own `programs/check_own.py` (exact; written from the note, G6's program not read first) | H1, H2, H3, H4, H6 pass; **H5 and H7 failed** |
| Own `programs/check_own_followup.py` | H5a to H5d, H7a to H7c, H8 pass |

Both own programs rerun in fresh directories, byte-identical.

**Own predicates that passed at once.** H1: for a general Hermitian 4×4 matrix in symbols, the crossed event {(i,j),(j,i)} weighs 2αᵢαⱼ + 2|D_ij|². H2: the mixed event {(i,k),(j,l)} weighs αᵢα_k + αⱼα_l + 2(x_e x_f − y_e y_f), for all 36 ordered pairs of edges. H3: the note's 3×3 pair D± is Hermitian, positive definite and normalized, agrees on all seven one-copy events and on the three crossed events, and differs on {(0,0),(1,2)}: 5/24 against 17/72. H4: against I/2, the matrix D_η changes the weight of six of the fifteen two-copy events, each by ±2η², and no event by more. H6: K± are positive semidefinite, normalized, average to K, and give the joint event J the weights 5/4, 3/4, 1/4 for the same, independent and opposite signs.

**The failures, kept.** H5 and H7 compared `round(Rational, n)` with a rational; `round` returns a float-backed value and the comparison is false whatever the number (confirmed after the follow-up). This is the first lesson of this session's list ("a checker compares exact with exact"), paid a second time. The follow-up tests each part separately and tests a printed decimal v at n places as |value − v| ≤ 5·10⁻⁽ⁿ⁺¹⁾ in rationals: K = [[5/4, −1/4], [−1/4, 1/4]], μ₂(J) = 3/4, excess 1/8, 0.014792; 0.96234 and 0.96502 (values 0.9623366 and 0.9650180); 81.6; 31/32. H8 (added in the follow-up, from the tag paragraph): click rates 5/24, 1/8, 1/24, total 5/24 in all three models, plus fractions 1, 3/5, 1/5, squared odds 9/4 and 1/16, and (1 + 4h)/5.

**By hand.** The bound "excess ≥ (r − 1)²/2": from μ(Ω) = 1 = r + μ(F) + 2 Re K_EF and μ(F) ≥ 0, Re K_EF ≤ (1 − r)/2 < 0, so 2|K_EF|² ≥ (r − 1)²/2. The setting count d + 3M − 1 is d singletons, M unions, M crossed events and M − 1 mixed events.

## Not checked here (as reported)

- The lower bound M(M − 1)/2 for non-adaptive menus (the perturbation argument was read, not tested).
- The tag-state lift g_s, the feed-forward preparation and the phase-analyzer variant.
- Sources: Chakraborti–Sorkin–Sinha (arXiv:2407.15702v3) was read by this side earlier today for the amplitudes' neighbour note; the amplitudes −1/2, i/2, 1/2, i/2 were not re-located in it for this review. Diósi (quant-ph/0310181), arXiv:1910.11830 and arXiv:1610.02087: NOT_INSPECTED. No correction or retraction was looked for.

## Scope

Every statement is inside the pair-kernel model with D⊗D for two copies, as the note says. The note's own cautions (no filter of this kind has been built for two systems; a shared hidden sign reproduces each local matrix) are the controlling conditions, and the 17-click design is a calculation under ideal assumptions, not a proposal assessed here. No correspondence to a laboratory is supported (OP-09).

## Disposition

Identities and worked numbers: SUPPORTED_IN_SCOPE (own exact program and G6's). Items under "Not checked": as reported. No cell of the map moves; no gate is passed.
