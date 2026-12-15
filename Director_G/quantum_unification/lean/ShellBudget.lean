import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/- Finite quadratic allocations. Use coefficients a = R^8/w for
direct cancellation and a = 1/L for the inner cutoff problem. -/
namespace ShellBudget
open Finset
noncomputable section
variable {ι : Type*} (s : Finset ι) (a t : ι → ℝ) (S : ℝ)

theorem combine (b : ι → ℝ) (d : ℝ) :
    (∑ i ∈ s, b i/d) = (∑ i ∈ s, b i)/d := by
  simp only [div_eq_mul_inv, sum_mul]

theorem normalized (hs : 0 < S) (ha : ∑ i ∈ s, a i = S) :
    ∑ i ∈ s, a i/S = 1 := by
  rw [combine,ha,div_self hs.ne']

theorem price (hs : 0 < S) (h : ∀ i ∈ s, 0 < a i)
    (ha : ∑ i ∈ s, a i = S) :
    ∑ i ∈ s, (a i/S)^2/a i = 1/S := by
  calc
    _ = ∑ i ∈ s, a i/S^2 := by
      refine sum_congr rfl ?_
      intro i hi
      have p := h i hi
      field_simp
      ring
    _ = 1/S := by rw [combine,ha]; field_simp; ring

theorem excess (hs : 0 < S) (h : ∀ i ∈ s, 0 < a i)
    (ha : ∑ i ∈ s, a i = S) (ht : ∑ i ∈ s, t i = 1) :
    (∑ i ∈ s, t i^2/a i) - 1/S =
      ∑ i ∈ s, (t i - a i/S)^2/a i := by
  symm
  calc
    _ = ∑ i ∈ s, (t i^2/a i - 2*t i/S + a i/S^2) := by
      refine sum_congr rfl ?_
      intro i hi
      have p := h i hi
      field_simp
      ring
    _ = _ := by
      rw [sum_add_distrib,sum_sub_distrib,combine,combine,← mul_sum,ha,ht]
      field_simp
      ring

theorem minimum (hs : 0 < S) (h : ∀ i ∈ s, 0 < a i)
    (ha : ∑ i ∈ s, a i = S) (ht : ∑ i ∈ s, t i = 1) :
    1/S ≤ ∑ i ∈ s, t i^2/a i := by
  apply sub_nonneg.mp
  rw [excess s a t S hs h ha ht]
  exact sum_nonneg fun i hi => div_nonneg (sq_nonneg _) (h i hi).le

theorem normalizedCost {u R w : ℝ} (hR : 0 < R) (hw : 0 < w)
    (hs : 0 < S) (h : u = R^8/w) : w*((u/S)/R^4)^2 = u/S^2 := by
  rw [h]
  field_simp
  ring

theorem cancel {x : ℝ} (h : -1 < x) :
    (1+x)⁻¹ + (1+x) - 2 = x^2/(1+x) := by
  have p : 0 < 1+x := by linarith
  field_simp
  ring

theorem quadratic {x : ℝ} (h : -(1/2:ℝ) ≤ x) :
    0 ≤ (1+x)⁻¹+(1+x)-2 ∧ (1+x)⁻¹+(1+x)-2 ≤ 2*x^2 := by
  rw [cancel (by linarith : -1 < x)]
  have p : 0 < 1+x := by linarith
  constructor
  · positivity
  rw [div_le_iff₀ p]
  nlinarith [mul_nonneg (sq_nonneg x) (show 0 ≤ x+1/2 by linarith)]

#print axioms combine
#print axioms normalized
#print axioms price
#print axioms excess
#print axioms minimum
#print axioms normalizedCost
#print axioms cancel
#print axioms quadratic
end
end ShellBudget
