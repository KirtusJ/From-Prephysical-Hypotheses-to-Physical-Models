import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Analysis.SpecialFunctions.Exp

namespace DriveIntegral

/- The positive pairing in the single-frequency test in the real
Hilbert space underlying the complex one. The integration measure
includes the positive weight r exp(rt). -/
open scoped InnerProductSpace
open MeasureTheory
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
variable {I : Type*} [MeasurableSpace I]

theorem pairing (v w : V) (h : ‖v‖=‖w‖) :
    ‖w‖^2 - ⟪w,v⟫_ℝ = ‖v-w‖^2 / 2 := by
  rw [norm_sub_sq_real,h,real_inner_comm v w]
  ring

theorem exact_pair (μ : Measure I) (f : I → V) (w : V)
    (h : ∀ t, ‖f t‖=‖w‖)
    (hc : Integrable (fun _ : I => ‖w‖^2) μ)
    (hf : Integrable (fun t => ⟪w,f t⟫_ℝ) μ) :
    ‖w‖^2 + (∫ _ : I, ‖w‖^2 ∂μ) - (∫ t, ⟪w,f t⟫_ℝ ∂μ) =
    ‖w‖^2 + ∫ t, ‖f t-w‖^2/2 ∂μ := by
  rw [add_sub_assoc, ← integral_sub hc hf]
  congr 1
  exact integral_congr_ae (Filter.Eventually.of_forall fun t => pairing (f t) w (h t))

theorem test_bound (w z : V) (q : ℝ)
    (h : ⟪w,z⟫_ℝ = ‖w‖^2+q) : q ≤ ‖w‖ * ‖z‖ := by
  have hp := real_inner_le_norm w z
  nlinarith [sq_nonneg ‖w‖]

theorem scale (A B n r d : ℝ) (hA : 0≤A)
    (hr : 1≤r)
    (h : r*d*n/2 ≤ A*(1+r)*B) (hb : 0≤B) :
    d*n ≤ 4*A*B := by
  have hh : 1+r≤2*r := by linarith
  have hf := mul_le_mul_of_nonneg_left hh (mul_nonneg hA hb)
  apply le_of_mul_le_mul_left _ (show 0<r by linarith)
  nlinarith only [hf,h]

theorem isolate (s a r c n : ℝ)
    (h : Real.exp (s*r) * n^2 ≤ c*Real.exp (-(a*r))) :
    (n * Real.exp (((s+a)/2)*r))^2 ≤ c := by
  rw [mul_pow, ← Real.exp_nat_mul]
  norm_num
  rw [show 2*((s+a)/2*r)=s*r+a*r by ring,Real.exp_add]
  have hp := mul_le_mul_of_nonneg_right h (Real.exp_pos (a*r)).le
  rw [mul_assoc c, ← Real.exp_add,neg_add_cancel,Real.exp_zero,mul_one] at hp
  linarith only [hp]

#print axioms pairing
#print axioms exact_pair
#print axioms test_bound
#print axioms scale
#print axioms isolate
end DriveIntegral
