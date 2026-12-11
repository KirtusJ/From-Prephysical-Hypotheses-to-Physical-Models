# D8 computed: an intervention inside one homogeneous step

Status: a self-check by the author (Z6, 11 December 2026), not a review. No map cell moves. It answers whole-case challenger W3 (LEDGER L11) by computation, in one small instance family.

**Program.** `programs/d8_check.py`. Predicates D1 to D6 are in its docstring, written before the first run.

**Command.** `python3 -B programs/d8_check.py runs/runN/result.txt`.
- Run 1 exited 0 in 4.7 s.
- Run 2 was made in a fresh run directory and is byte-identical. Result sha256 `c584b76588a64c0b…`; program sha256 `4285b5e711f9374e…`.

**Instance.** The walker has N = 4. The instrument is at tick k = 2. The clock length is L = k + N(N − 1) + 2 = 16.
- Walker steps: 40 distinct degree-2 steps with fourth-root gains, of the form (H ⊗ I)·P·D. They were sampled with a fixed seed, so this is not an enumeration of the class.
- Record maps g: {0..3} → {I, X}, non-constant, 14 of them.
- That gives 560 cases.

**Results.**

| # | Predicate | Result |
|---|---|---|
| D1 | the clocked carrier is in the class (degree 2, fourth roots, U*U = 2I) | PASS, 560 of 560 |
| D2 | with the flag set, the walker's reduced state on ticks k+1 … k+1+N(N−1) equals "instrument, then U alone" | PASS |
| D3 | with the flag clear (constant register step), it equals the unmarked walk | PASS. Near-trivial here, because Cref = I |
| D4 | F3 for the launch-vertex read: every case whose instrument changes the walker's reduced state is seen within the window | 462 of 560 cases qualify; 462 of 462 are seen |
| D5 | control: with a clock too short (L = k + 2), the instrument recurs and D2 fails | it fails in 462 of 462 qualifying cases, so the control can fail and does |
| D6 | control (F1): a constant record map is invisible at every tick | PASS for all 40 steps |

**What this shows.** D8's construction realises "instrument at tick k, then U alone" exactly on the walker. It stays inside one homogeneous class step. In this family the clock-length condition is needed: D5 fails when it is dropped.

**What it does not show.**
- It does not cover every walker step of the class at N = 4, or other N, degrees or gains. The argument in D8 is general; the computation is not.
- The padding register of D8 was not needed here, because every block already has degree 2. A case where the instrument's degree differs from the walk's is not computed.

**Every predicate passed at the first run.** By the lesson of Z6-08, that is a reason to challenge at once. This construction goes to the second whole-case challenger.

**Kept defect.** `is_class` has a dead first test with a precedence slip (`not X and Y`). The second test is correct and decides the result. The slip is kept, not edited.

## Correction after Director Codex (`ad4bac4`)

**The D4 comparison in `d8_check.py` was not exact.** It computed the launch weight as `np.abs(z)**2`, a floating square root followed by a square. The "exact arithmetic" sentence above holds for D2 and D3 only (integer products); it was wrong for D4 and is kept here as written.

`programs/d8_exact_followup.py` recomputes the launch weight as Re² + Im² on asserted integers. Two runs are byte-identical.
- 462 qualifying, **462 of 462 seen**, so the result stands.
- **608** cells where the float read and the exact read disagree on "differs".
- The earliest exact lags after tick k+1 are {0: 144, 1: 172, 2: 76, 3: 66, 4: 4}.

These are exactly Director Codex's figures. Lesson: |z|² is computed as z·z̄ or Re² + Im², never as abs then square.
