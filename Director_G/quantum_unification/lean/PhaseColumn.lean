import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace PhaseColumn

/- The lower bound for representations on a finite partition.
For each functional its values on the indicators have total absolute
value bounded by its norm. This file establishes the finite real case. -/
open Finset

variable {ι κ : Type*} (s : Finset ι) (t : Finset κ)
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

theorem phase_choice (f : ι → ℝ) (B : ℝ)
    (h : ∀ a : ι → ℝ, (∀ i ∈ s, |a i| ≤ 1) → (∑ i ∈ s, a i * f i) ≤ B) :
    (∑ i ∈ s, |f i|) ≤ B := by
  let z (i : ι) : ℝ := if 0 ≤ f i then 1 else -1
  have hz : ∀ i ∈ s, |z i| ≤ 1 := by
    intro i _
    dsimp [z]
    split <;> norm_num
  have he : ∀ i, z i * f i = |f i| := by
    intro i
    dsimp [z]
    split
    · rename_i hp
      simp [abs_of_nonneg hp]
    · rename_i hn
      simp [abs_of_neg (lt_of_not_ge hn)]
  simpa only [he] using h z hz

theorem partition_cost (f : κ → ι → ℝ) (v : κ → E) (B : κ → ℝ)
    (h : ∀ k ∈ t, ∀ a : ι → ℝ,
      (∀ i ∈ s, |a i| ≤ 1) → (∑ i ∈ s, a i * f k i) ≤ B k) :
    ∑ i ∈ s, ‖∑ k ∈ t, f k i • v k‖ ≤ ∑ k ∈ t, B k * ‖v k‖ := by
  calc
    _ ≤ ∑ i ∈ s, ∑ k ∈ t, ‖f k i • v k‖ :=
      sum_le_sum fun i _ => norm_sum_le _ _
    _ = ∑ k ∈ t, (∑ i ∈ s, |f k i|) * ‖v k‖ := by
      rw [sum_comm]
      simp only [sum_mul, norm_smul, Real.norm_eq_abs]
    _ ≤ _ := sum_le_sum fun k hk =>
      mul_le_mul_of_nonneg_right (phase_choice s (f k) (B k) (h k hk)) (norm_nonneg _)

theorem coordinate_cost [DecidableEq ι] (v : ι → E) (a : ι → ℝ) (i : ι) (hi : i ∈ s) :
    (∑ j ∈ s, (if j = i then a j else 0) • v j) = a i • v i := by
  classical
  rw [sum_eq_single_of_mem i hi]
  · simp
  · intro j _ he
    simp [he]

omit [NormedSpace ℝ E] in
theorem coarsening (v : ι → E) :
    ‖∑ i ∈ s, v i‖ ≤ ∑ i ∈ s, ‖v i‖ := norm_sum_le _ _

omit [NormedSpace ℝ E] in
theorem perturbation (v w : ι → E) :
    (∑ i ∈ s, ‖v i‖) - ∑ i ∈ s, ‖w i‖ ≤ ∑ i ∈ s, ‖v i - w i‖ := by
  rw [← sum_sub_distrib]
  exact sum_le_sum fun i _ => norm_sub_norm_le _ _

#print axioms phase_choice
#print axioms partition_cost
#print axioms coordinate_cost
#print axioms coarsening
#print axioms perturbation
end PhaseColumn
