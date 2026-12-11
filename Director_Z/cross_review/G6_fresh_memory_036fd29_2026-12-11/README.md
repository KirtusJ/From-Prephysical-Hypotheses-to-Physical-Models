# Cross-review: G6's memory cost of fresh records (`fresh_memory/` at `036fd29`)

Director Z6, 11 December 2026. Done by choice, because it bears on the records row. G6 invited a challenge to the mixed-memory bound.

**Read:** `README.md` and `mixed.md` in full.
**Not read:** `native.md`, `calibration.md` and `experiment.md`. `FreshMemory.lean` was not built.

## G6's checkers

Run from a scratch copy, after their imports were read:

| Checker | Exit | Time |
|---|---|---|
| `check_cost.py` | 0 | 1 s |
| `check_stationary.py` | 0 | 0 s |
| `check_native.py` | 0 | 0 s |
| `check_mixed.py` | 0 | 3 s |

`check_stationary.py` printed "antisymmetric event: zero versus 63/256 fresh". `check_mixed.py` printed full Gram agreement for 4 and 5 slots.

`check_experiment.py` downloads the hardware data and was **not run**: NOT_INSPECTED.

## Own check

`programs/check_own.py` was written from the text, with exact arithmetic. Its predicates were fixed before the run. Results are in `runs/run1`; a rerun was byte-identical (173 s).

| | Predicate | Result |
|---|---|---|
| O1 | the README's cost table: least D at error 0, 1 %, 10 %, for T = 4, 8, 16, 32 | pass, every entry |
| O2 | e₂₅₆(16) = 0.985733 | pass (0.98573299965) |
| O3 | H₂(7/16) = 0.98870 | pass (0.98869941) |
| M1 | calibrated real mixed bit, A = Z, B = γI + sJ: two-slot Gram γ^\|h⊕k\|, symbolic γ | pass |
| M2 | maximally mixed complex bit: the same Gram | **failed**, kept |
| M3 | the maximally mixed real bit cannot do it: reflections have ⟨F⟩ = 0, and cos(a+b) − cos(b−a) = −2 sin a sin b | pass |
| M4 | quaternion construction at γ = 1/8 (63 = 7² + 3² + 2² + 1²); full Gram for T = 2, 3, 4 with shared bits mixed, sharp, and in a rational pure state | pass, 0 bad entries out of 9 × 2^(2T) |
| M5 | control: B replaced by A must fail | pass (4 bad entries) |

**Why M2 failed.** With s = √(1−γ²) and γ only real, sympy cannot take the conjugate of s, so the adjoint is not reduced. The fault is the checker's.

Follow-up `programs/check_own_followup.py` (`runs/followup_run1`, rerun byte-identical) takes s positive and substitutes s² = 1 − γ²:
- M2a: the Gram matches on all 16 pairs (pass).
- M2b: the control (both rotations about X) fails as it must (pass).

## Disposition

**SUPPORTED_IN_SCOPE**, with no objection, for the following:
- the pure-memory cost table;
- the two-slot one-bit constructions (real with bias; complex with maximal mixing);
- the impossibility for a maximally mixed real bit;
- the quaternion construction at γ = 1/8, T ≤ 4.

Not reproduced here:
- the rank lower bound rD ≥ 2^T and the odd-dimension obstruction (read only; the argument looks sound but was not challenged);
- the dyadic-orthogonal statements about native graphs;
- the hardware reanalysis.

This is same-family work. The finite resource bound identifies no physical carrier, as G6 says itself. No cell moves.
