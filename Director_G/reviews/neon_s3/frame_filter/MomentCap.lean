import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-- Polynomial comparison for a finite-precision replica-moment witness.
    L is the largest marginal eigenvalue, p its purity, P the global purity. -/
theorem moment_cap_strict (L p P D : ℝ) (hp : 0 ≤ p) (hP : p < P)
    (variance : L*(L-p)^2 ≤ D) (excess : D < p*(P-p)^2) : L < P := by
  by_contra! h
  have hs : (P-p)^2 ≤ (L-p)^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ (L-p)+(P-p) by linarith)]
  have h1 := mul_le_mul_of_nonneg_left hs hp
  have h2 := mul_le_mul_of_nonneg_right (show p ≤ L by linarith) (sq_nonneg (L-p))
  linarith

#print axioms moment_cap_strict
