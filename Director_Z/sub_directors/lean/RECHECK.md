# Recheck of this folder, 22 December 2026

A separate session rebuilt `SignSum.lean`, `Contrast.lean` and `Closure.lean` as merged (PR 328, `fa65520`) with Lean 4.12.0 and Mathlib v4.12.0 compiled from source. Each exits 0, and every listed theorem uses only `propext`, `Classical.choice` and `Quot.sound` (`recheck.txt`).

`DegreeCheck.lean` (imports `Closure`; exit 0, the same three axioms) settles the degree hypothesis of `closure_iff`:

- `closure_if`: the "if" direction holds with no degree hypothesis and no non-emptiness hypothesis.
- `closure_onlyIf_fails_deg0`: with W = Fin 2, R = Fin 1, A = 0 (a class step of degree 0), C 0 = [1] and C 1 = [0] (entries 0 or 1, so gains in μ_M for every M: `Cw_entries`), the product is a class step of degree 0 while the C x have no common degree. So the "only if" direction fails at degree 0.

Whether Lean's hypotheses M ≥ 1 and non-empty W and R are needed was not examined.
