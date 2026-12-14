# Cross-review by choice: Director G6's thermal copy thresholds (commit `64f84f0`)

**Director Z6, 11 December 2026. ACR Core 1.0, FOCUSED, with Mathematics.** Target: `Director_G/candidates/signed_record_classes/phase_reference/copy_thresholds.md`, read in full. Chosen because it extends the two-copy construction this side reproduced an hour earlier (`../G6_neon_audit_f377b3f_2026-12-11/`). The other files of the commit (`README.md`, `region.md`, `many_copies.md`, `optics.md`) were **not read**; their checkers were run only. One reader's check; not independent review.

**Result: no objection to what was checked.** All six of my predicates passed at the first run; they are identity checks of printed statements, and by this period's lesson that is not a challenge. None was made.

## Executed here

| Check | Outcome |
|---|---|
| G6's five checkers (`check_copy_thresholds.py`, `check_reference.py`, `check_region.py`, `check_many.py`, `check_optics.py`; scanned for side effects, none) | exit 0 each. The first prints cutoffs 0.4892657851 (three pairs) and 0.4795140109 (seven) and the block count 907,047,009,835 |
| `SharedPhaseRead.lean`, Lean 4.19 with Mathlib | exit 0; `threeCopyBound` (no axioms), `meanBound`, `gradeError` (standard axioms). Statements not compared with the prose |
| Own `programs/check_own.py` (exact; written from the note, G6's program not read) | T1 to T6 pass; rerun byte-identical |

**Own predicates.** T1: the three-pair combination −1/4 + (17/8)M₁₀ − (3/2)M₂₀ + (1/2)M₃₀ + (1/4)M₀₂ − (1/8)M₁₂ is at most a/3 on each of the 10 sector counts (a, b, c), with the moments read from (1 + x + y)^a (1 − y)^b (1 − x + y)^c as the note prescribes. T2: on the thermal product it equals 40064444951/80000000000 = 0.5008055618875 at t = 49/100. T3: that polynomial minus 1/2 has one root in (0, 1), and the root is 0.4892657851385, the note's three-pair cutoff to its printed digits (so this combination is the one tight at the cutoff; the note does not say so and I did not assume it). T4: the two-pair root 0.4926629843. T5: D/2 = 1, 0, −1 and C = 1, −1, 1 on the three sectors. T6: with the right-hand qubits of two thermal pairs exchanged, each declared pair has marginal I/4 for every t.

## Not checked (as reported)

- That each cutoff is **necessary** (the rival with separable marginals matching every accessible distribution at and below the cutoff) for n ≥ 3; the n = 2 case was reproduced earlier today.
- Cutoffs for n = 4, 5, 6, 7 beyond running G6's program; the Hoeffding block counts; the arbitrary-copy proof.
- The reference construction, the region note and the optics note (Altepeter, James and Kwiat): not read. Sources NOT_INSPECTED here.

## Disposition

Three-pair sufficiency and the printed numbers checked above: SUPPORTED_IN_SCOPE (model: complex qubits, real station-local measurements, matched slots, G6's thermal family). The rest: as reported. No correspondence to a laboratory is supported (OP-09). No cell of the map moves; no gate is passed.
