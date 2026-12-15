import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A finite CCR estimate on the realification of a Hilbert space.
All formulas are on the test domain. We need only the values of
the operators on the particular test array, not bounded operators. -/
namespace CreatorEstimate
open scoped RealInnerProductSpace
open Finset

variable {H I : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]
variable [Fintype I]

theorem cross (D : I → I → H) :
    ∑ i, ∑ j, ⟪D i j, D j i⟫ ≤ ∑ i, ∑ j, ‖D i j‖^2 := by
  have h : ∑ i, ∑ j, 2*⟪D i j, D j i⟫ ≤
      ∑ i, ∑ j, (‖D i j‖^2 + ‖D j i‖^2) := by
    refine sum_le_sum (fun i _ => sum_le_sum fun j _ => ?_)
    have h₁ := sq_nonneg ‖D i j - D j i‖
    rw [norm_sub_sq_real] at h₁
    linarith
  simp only [sum_add_distrib, ← mul_sum] at h
  have h₂ : ∑ i, ∑ j, ‖D j i‖^2 = ∑ i, ∑ j, ‖D i j‖^2 := sum_comm
  rw [h₂] at h
  linarith

-- v_i are the inputs; A_i=L_i^* v_i, D_ij=L_i v_j.
theorem creator [DecidableEq I] (v A : I → H) (D : I → I → H) (ω : I → ℝ) {M : ℝ}
    (cut : ∀ i, ω i ≤ M)
    (ccr : ∀ i j, ⟪A i,A j⟫ =
      (if i = j then ω i * ‖v i‖^2 else 0) + ⟪D i j,D j i⟫) :
    ‖∑ i, A i‖^2 ≤ M * (∑ i, ‖v i‖^2) + ∑ i, ∑ j, ‖D i j‖^2 := by
  rw [← real_inner_self_eq_norm_sq, sum_inner]
  simp only [inner_sum, ccr, sum_add_distrib, sum_ite_eq, mem_univ,
    if_true, mul_sum]
  exact add_le_add (sum_le_sum fun i _ => mul_le_mul_of_nonneg_right
    (cut i) (sq_nonneg _)) (cross D)

theorem pairScale {M K P R C : ℝ} (hK : 0 < K)
    (hw : P^2 ≤ C^2*K*M*R^2) :
    P^2/K^2 ≤ C^2*R^2*(M/K) := by
  apply (div_le_iff₀ (sq_pos_of_pos hK)).mpr
  refine hw.trans (le_of_eq ?_)
  rw [← mul_div_assoc, div_mul_eq_mul_div, eq_div_iff hK.ne']
  ring

#print axioms cross
#print axioms creator
#print axioms pairScale
end CreatorEstimate
