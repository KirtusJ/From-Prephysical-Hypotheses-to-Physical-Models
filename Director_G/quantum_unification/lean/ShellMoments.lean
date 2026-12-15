import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/- The convolution estimate in the critical cutoff proof, on any
finite set of input and output bands. The constants are independent
of both sets. Passage to the limit and the analytic packet estimates
are outside this file. -/
namespace ShellMoments
open Finset
variable {ι κ : Type*}

theorem row (s : Finset ι) (b h : ι → ℝ) {B : ℝ} (p : 0 < B)
    (nn : ∀ i ∈ s, 0 ≤ h i) (cap : ∑ i ∈ s, h i ≤ B) :
    (∑ i ∈ s, h i*b i)^2 ≤ B * ∑ i ∈ s, h i*(b i)^2 := by
  let y := ∑ i ∈ s, h i*b i
  have d : ∑ i ∈ s, h i*(B*b i-y)^2 =
      B^2*(∑ i ∈ s, h i*(b i)^2) - 2*B*y*y + y^2*(∑ i ∈ s, h i) := by
    calc
      _ = ∑ i ∈ s, (B^2*(h i*(b i)^2)-2*B*y*(h i*b i)+y^2*h i) := by
        exact sum_congr rfl fun i _ => by ring
      _ = _ := by
        rw [sum_add_distrib,sum_sub_distrib,← mul_sum,← mul_sum,← mul_sum]
  have v : 0 ≤ ∑ i ∈ s, h i*(B*b i-y)^2 :=
    sum_nonneg fun i hi => mul_nonneg (nn i hi) (sq_nonneg _)
  rw [d] at v
  have u := mul_le_mul_of_nonneg_left cap (sq_nonneg y)
  change y^2 ≤ _
  apply le_of_mul_le_mul_left _ p
  linarith only [v,u]

theorem both (s : Finset ι) (t : Finset κ) (b : ι → ℝ)
    (H : κ → ι → ℝ) {B : ℝ} (p : 0 < B)
    (nn : ∀ j ∈ t, ∀ i ∈ s, 0 ≤ H j i)
    (rs : ∀ j ∈ t, ∑ i ∈ s, H j i ≤ B)
    (cs : ∀ i ∈ s, ∑ j ∈ t, H j i ≤ B) :
    ∑ j ∈ t, (∑ i ∈ s, H j i*b i)^2 ≤ B^2 * ∑ i ∈ s, (b i)^2 := by
  calc
    _ ≤ ∑ j ∈ t, B * ∑ i ∈ s, H j i*(b i)^2 :=
      sum_le_sum fun j hj => row s b (H j) p (nn j hj) (rs j hj)
    _ = B * ∑ i ∈ s, (∑ j ∈ t, H j i)*(b i)^2 := by
      rw [← mul_sum, sum_comm]
      simp only [sum_mul]
    _ ≤ B * ∑ i ∈ s, B*(b i)^2 := by
      exact mul_le_mul_of_nonneg_left
        (sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (cs i hi) (sq_nonneg _)) p.le
    _ = _ := by rw [← mul_sum,← mul_assoc,pow_two]

theorem shrink {S a b : ℝ} (ha : 0 < a) (h : a^4=S)
    (cost : b^2 ≤ 1/S) : (a*b)^2 ≤ 1/a^2 := by
  have step := mul_le_mul_of_nonneg_left cost (sq_nonneg a)
  rw [mul_pow]
  apply step.trans
  rw [← h, le_div_iff₀ (by positivity),← mul_div_assoc,div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
  exact le_of_eq (by ring)

#print axioms row
#print axioms both
#print axioms shrink
end ShellMoments
