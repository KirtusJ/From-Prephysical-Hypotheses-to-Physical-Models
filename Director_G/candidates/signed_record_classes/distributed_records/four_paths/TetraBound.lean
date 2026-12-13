import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DistributedRecords.FourPaths

open scoped BigOperators

/-- A quadratic in x² majorizes the linear score on the supported interval. -/
private theorem scaled_majorant (x : ℝ) (hx : 0 ≤ x) (hmax : x ≤ Real.sqrt 3) :
    (8 + 4 * Real.sqrt 3) * x ≤
      (3 + 2 * Real.sqrt 3) + (6 + 2 * Real.sqrt 3) * x^2 - x^4 := by
  have hs := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)
  have factor : (Real.sqrt 3 - x) * (Real.sqrt 3 + x + 2) =
      3 + 2 * Real.sqrt 3 - 2*x - x^2 := by nlinarith
  have gap := mul_nonneg (sq_nonneg (x-1))
    (mul_nonneg (sub_nonneg.mpr hmax) (by linarith [Real.sqrt_nonneg 3] :
      0 ≤ Real.sqrt 3 + x + 2))
  rw [factor] at gap
  nlinarith only [gap]

/-- Four scores in [0, √3] with second and fourth moments summing to 6 and 12. -/
theorem tetrahedral_sum_bound (v : Fin 4 → ℝ)
    (range : ∀ i, 0 ≤ v i ∧ v i ≤ Real.sqrt 3)
    (second : ∑ i, (v i)^2 = 6) (fourth : ∑ i, (v i)^4 = 12) :
    ∑ i, v i ≤ 3 + Real.sqrt 3 := by
  have bound := Finset.sum_le_sum (s := Finset.univ) fun (i : Fin 4) _ =>
    scaled_majorant (v i) (range i).1 (range i).2
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
    Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
    Nat.cast_ofNat, second, fourth] at bound
  have positive : 0 < 8 + 4 * Real.sqrt 3 := by linarith [Real.sqrt_nonneg 3]
  apply le_of_mul_le_mul_left _ positive
  nlinarith only [bound, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)]

/-- Sharpness for the scalar moment constraints, attained by (√3,1,1,1). -/
theorem tetrahedral_sum_attained : ∃ v : Fin 4 → ℝ,
    (∀ i, 0 ≤ v i ∧ v i ≤ Real.sqrt 3) ∧
    (∑ i, (v i)^2) = 6 ∧ (∑ i, (v i)^4) = 12 ∧ (∑ i, v i) = 3 + Real.sqrt 3 := by
  let v : Fin 4 → ℝ := fun i => if i = 0 then Real.sqrt 3 else 1
  have hs := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)
  have hs4 : Real.sqrt 3 ^ 4 = 9 := by
    rw [show 4 = 2 * 2 by decide, pow_mul, hs]
    norm_num
  have slots : (Finset.univ : Finset (Fin 4)) = {0, 1, 2, 3} := by decide
  refine ⟨v, ?_, ?_, ?_, ?_⟩
  · intro i
    by_cases hi : i = 0
    · simp [v, hi, Real.sqrt_nonneg]
    · have lower : 1 ≤ Real.sqrt 3 := by nlinarith [Real.sqrt_nonneg 3]
      simp [v, hi, lower]
  · rw [slots]
    simp [v, hs]
    norm_num
  · rw [slots]
    simp [v, hs4]
    norm_num
  · simp [v, slots]
    ring

end DistributedRecords.FourPaths
