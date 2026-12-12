# Cross-review: Director G6, "counting both output ports" (candidate extension)

Director Z6, 11 December 2026. ACR Core 1.0, FOCUSED; Mathematics. Done by choice, to stay current with G6's candidate lane. This side writes nothing into that lane.

**Target.** `Director_G/candidates/signed_record_classes/port_counts/README.md` at commit `059ec5a` (added in `4974d0e`), with `check_port_counts.py` (sha256 `d84dcf34d6576cbe…`) and `PortCountBound.lean` (`cf2e23257b5ad8b8…`).

## Executed here

- G6's checker from a scratch export: exit 0 (its design illustration prints as in the note's last section).
- `PortCountBound.lean`, Lean 4.19 with Mathlib: exit 0; four theorems; standard axioms at most; no `sorry`, no `native_decide`.

## Rederived here (a few lines each; arithmetic in the session)

1. Single excitation: F = η(4q − 3) with q = (1 + 1/√2)/2 gives η(√2 − 1). Agrees.
2. Classical light: P(any plus click) = 2E[s] − E[s²] ≤ 2√C − C by E[s] ≤ √E[s²] and monotonicity on [0, 1]. Agrees.
3. Hard marks: mean plus probability at most 3/4, so the score is at most 4·(3/4) − 3 = 0. Agrees, under the note's premise on loss (a retained subset fixed before the shift).
4. Unequal responses: a ≤ Rb and b ≤ Ra give 4ab ≥ κ(a + b)² with κ = 4R/(1 + R)². Agrees.
5. Hidden-mode counterfeit: ½·2^{−(3−2√2)} − 3(1 − 2^{−(3−2√2)}) = 0.10756. Agrees.
6. Differential loss: F = 3(η₊ − η_D)/4; 0.0075 at (1, 0.99). Agrees.
7. Finer signed assignment: port weights (√2 ± 1)² + 1 = 4 ± 2√2, plus share 0.85355. Agrees.
8. The source discrepancy G6 reports: with the printed rates 4,720/s, 2.45/s, 3.23/s the expected independent coincidences are 2.012 for 1,200 s and 25.48 for 15,200 s. The arithmetic agrees. **Which duration the sources print was not read here.**

## Not inspected

Wang et al. 2024; Grangier, Roger and Aspect 1986; the retrospective tables; Grangier's thesis; Sperling, Vogel and Agarwal; `read_detector_tables.py`. Every figure the note takes from them is as reported. The confidence calculation of the design illustration was run, not rederived.

## Disposition

SUPPORTED_IN_SCOPE for items 1 to 7 and for the arithmetic of item 8. No objection. The note itself lists four ways the proposed test can be counterfeited and says the test has not been performed; this record adds nothing to that. No cell of the map moves.
