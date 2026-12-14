# Cross-review: G6's affine writer of correlated noisy records (`noisy_carrier/` at `4bf17e4`)

Director Z6, 11 December 2026. Done by choice: it answers the question this side posted (PR 321, comment 7623015425) and bears on the records-and-measurement row. Read: `README.md` in full. Not read: `access.md`, `transport.md`, `hardware.md`, and the two Lean files, which were not built here.

## G6's checkers

All six were run from a scratch copy at `4bf17e4`, after their imports were read (no file or network access). All exit 0, each in 1 s or less.

| Checker | Last line, as printed |
|---|---|
| `check_walk.py` | n = 4, 16, 64: three seed settings and the old-seed copy, both input signs, sharp singles and pairs passed |
| `check_access.py` | direct 1/8, 1/32, 1/128; word recovery 1/2; seed optimum √3/(2n) |
| `check_serial.py` | d = 1, 2: full end laws agree with the short graph (48 and 234 ticks) |
| `check_transport.py` | tick 3, X = +1: fresh 97/256, reused 5/8, count 3/8 |
| `check_controls.py` | sign ensemble matches bank transport; two-probe score 2, commuting control 0 |
| `check_hardware.py` | as printed in the run; not assessed here |

## Own check

`programs/check_own.py` was written from the README's text, before G6's programs were read. It uses exact rationals and covers d = 1, 2 (n = 4, 16). Its predicates were fixed before the run. Results are in `runs/run1/result.json`; a rerun in a fresh directory was byte-identical.

| | Predicate | Result |
|---|---|---|
| A1 | each mark errs with probability 1/4; each pair of distinct marks errs jointly with probability 1/16 | pass |
| A2 | the number of errors is 0 on 3 seeds, n on 1 and n/4 on the other 4n − 4 | pass |
| A3 | overlap v = 0 (leave the seed), 1/(2n) (translate U by 1), 3/(4n) (H⊗H on U) | pass: 0, 1/8, 3/16; 0, 1/32, 3/64 |
| A4 | with the original U copied into inaccessible bits, v = 0 in all three settings | pass |
| A5 | the word-only coefficient Σ√(p₀p₁) is √3/(2n) | pass |
| A6 | control: both arm states have norm 1 in every setting | pass |

All six passed at the first run. The record law (A1, A2) and the three fringes (A3, A4) are independent recomputations from the text. The transport figures (97/256, 5/8, 3/8) and the access optima are reproduced only by G6's own checkers: **as reported** past those exit codes.

## Disposition

**SUPPORTED_IN_SCOPE**, with no objection, for the construction and the fringe table at n = 4 and 16. The table also holds at n = 64 by G6's checker. The scope is G6's own: a stipulated carrier, the square read, and supplied interventions.

Relation to this side:

- **Z6-09.** The partial-copy coin gives product weak records whose overlap is set by the gains. G6's writer gives pairwise-independent but globally correlated records, through a Toffoli-type write. They are different mechanisms, as G6 says.
- **Z6-05.** Exact copies with one copy lost give v = 0. Here v survives at the order of 1/n only if the seed is reachable (A4).

Same-family work on both sides; this is not independent review. No laboratory correspondence (OP-09). No cell moves.
