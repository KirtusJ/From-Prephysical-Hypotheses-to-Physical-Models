# Report: sub-director task "lean"

22 December 2026. The three statements of `TASK.md` are proved in Lean 4.12.0 with Mathlib v4.12.0. Each file exits 0, and each listed theorem uses only `propext`, `Classical.choice` and `Quot.sound`. Exact statements and their match to the paper are in `STATEMENTS.md`.

| Item | Result | File |
|---|---|---|
| Control | −1, as expected | `SignSum.lean` |
| 1. Sign-sum bound (F10) | identity, both bounds, both attained for every n of that parity, both bounds for averages | `SignSum.lean` |
| 2. Balanced contrast (F6, Z6-11) | proved in ℂ, in ℂᵈ and in any complex inner-product space | `Contrast.lean` |
| 3. Closure (S2) | lemma proved; the full "if and only if" also proved, in both orders | `Closure.lean` |

**Limits**

- F6's equality condition is not formalised. The brief asked only for the inequality.
- Statement 2 is proved by a different, purely algebraic argument, so the integral argument in the Z6-11 README has not itself been checked by Lean.
- Averages in statement 1 are over a finite sample space.
- Statement 3 needs M ≥ 1, degree of A at least 1, and non-empty W and R. The paper leaves these implicit. Without the degree condition the "only if" direction fails (A = 0).
- S2's two corollaries are not formalised.
- These proofs cover the algebra only. They say nothing about whether candidate Z5 stands.

**Rerun.** With Mathlib available: `lean SignSum.lean`, `lean Contrast.lean`, `lean Closure.lean`. The included `lakefile.lean` is a convenience and was not tested. The output of a rerun from a fresh copy is in `rerun.txt`.

No sub-directors were started.

**Not done; suggested.** Formalise F6's equality condition. Add the degree condition to the SPECIFICATION's closure statement.
