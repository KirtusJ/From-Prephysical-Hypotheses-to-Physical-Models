import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Real inner products are real parts after realifying complex spaces.
   Z is the analysis map whose Gram form is the label second moment.
   Stationarity for all directions determines the estimator. -/
namespace EnergyProjection
open scoped RealInnerProductSpace
variable {E F : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]
variable (Z : E →ₗ[ℝ] F) (c : ℝ) (u v : E)

def Fit : Prop := ∀ y : E, ⟪v,y⟫ = c * ⟪Z (u-v),Z y⟫

noncomputable def score : ℝ := ‖v‖^2/c + ‖Z (u-v)‖^2

theorem difference (hc : 0 < c) (hf : Fit Z c u v) (z : E) :
    score Z c u (v+z) = score Z c u v + ‖z‖^2/c + ‖Z z‖^2 := by
  unfold score
  rw [← sub_sub, map_sub Z (u-v), norm_add_sq_real, norm_sub_sq_real, hf z]
  field_simp
  ring

theorem minimum (hc : 0 < c) (hf : Fit Z c u v) (w : E) :
    score Z c u v ≤ score Z c u w := by
  have ht := difference Z c u v hc hf (w-v)
  rw [add_sub_cancel] at ht
  rw [ht]
  exact le_trans (le_add_of_nonneg_right (by positivity))
    (le_add_of_nonneg_right (sq_nonneg _))

theorem defect (hf : Fit Z c u v) :
    c * ‖Z (u-v)‖^2 = ⟪v,u-v⟫ := by
  rw [hf (u-v),real_inner_self_eq_norm_sq]

theorem value (hc : 0 < c) (hf : Fit Z c u v) :
    score Z c u v = ⟪v,u⟫/c := by
  have he := defect Z c u v hf
  rw [inner_sub_right,real_inner_self_eq_norm_sq] at he
  unfold score
  rw [eq_div_iff hc.ne',add_mul,div_mul_cancel₀ _ hc.ne']
  linarith

theorem bounds (hc : 0 < c) (hf : Fit Z c u v) (hu : ‖u‖ = 1) :
    ‖u-v‖^2 ≤ 1 ∧ c * ‖Z (u-v)‖^2 ≤ 1/4 := by
  have ht := defect Z c u v hf
  have e := norm_add_sq_real v (u-v)
  have e' := norm_sub_sq_real v (u-v)
  rw [add_sub_cancel,hu] at e
  have d : 0 ≤ c * ‖Z (u-v)‖^2 := by positivity
  constructor
  · linarith [sq_nonneg ‖v‖]
  · linarith [sq_nonneg ‖v-(u-v)‖]

theorem uniform (hc : 0 < c) (hf : Fit Z c u v) (hu : ‖u‖ = 1) :
    ⟪u,u-v⟫^2/c^2 + ‖Z (u-v)‖^2/c ≤ 5/(4*c^2) := by
  obtain ⟨hw, hz⟩ := bounds Z c u v hc hf hu
  have p := abs_real_inner_le_norm u (u-v)
  rw [hu,one_mul] at p
  have q := pow_le_pow_left₀ (abs_nonneg _) p 2
  rw [sq_abs] at q
  have c2 := sq_pos_of_pos hc
  rw [show 5/(4*c^2) = (5/4)/c^2 by field_simp,
      le_div_iff₀ c2, add_mul, div_mul_cancel₀ _ c2.ne',
      show ‖Z (u-v)‖^2/c*c^2 = ‖Z (u-v)‖^2*c by
        rw [sq c,← mul_assoc,div_mul_cancel₀ _ hc.ne']]
  linarith

#print axioms difference
#print axioms minimum
#print axioms defect
#print axioms value
#print axioms bounds
#print axioms uniform
end EnergyProjection
