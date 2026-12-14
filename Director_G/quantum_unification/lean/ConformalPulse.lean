import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace ConformalPulse

-- D = time derivative twice minus spatial Laplacian.
-- da is D applied to a, and c the time-minus-space gradient contraction.
theorem rescale (a da y dy c ξ : ℝ) (ha : a ≠ 0) :
    a*dy + 2*c + y*da - (1-6*ξ)*da/a*(a*y) =
    a*(dy + 2*c/a + 6*ξ*da*y/a) := by
  field_simp
  ring

theorem ambiguous (a da y dy c : ℝ) (ha : a ≠ 0)
    (free : a*dy + 2*c + y*da = 0) :
    dy + 2*c/a + 6*(1/6)*da*y/a = 0 := by
  apply (mul_eq_zero.mp ?_).resolve_left ha
  rw [← rescale a da y dy c (1/6) ha, free]
  ring

theorem potential (t z B Bt DB : ℝ) (ht : t ≠ 0) :
    z * (6*t*B+6*t^2*Bt+t^3*DB) / (t*(1+z*(t^2*B))) =
    z * (t^2*DB+6*t*Bt+6*B) / (1+z*(t^2*B)) := by
  rw [show z * (6*t*B+6*t^2*Bt+t^3*DB) =
    t * (z * (t^2*DB+6*t*Bt+6*B)) by ring]
  exact mul_div_mul_left _ _ ht

theorem cancellation (t B Bt DB : ℝ) :
    (t^2*DB+6*t*Bt+6*B) - (t^2*DB+4*t*Bt+2*B) = 4*B + 2*t*Bt := by
  ring

-- Integrating D(t³ B)/t against a free wave w moves D onto w/t.
theorem moment (t w wt dw : ℝ) (ht : t ≠ 0) (h : dw = 0) :
    t^3 * (dw/t - 2*wt/t^2 + 2*w/t^3) = 2*(w - t*wt) := by
  rw [h]
  field_simp
  ring

theorem fixed_input (t T : ℝ) :
    2*((T-t)-t*(-1)) = 2*T := by
  ring

theorem null_input (a da : ℝ) (ha : a ≠ 0) :
    da - (da/a)*a = 0 := by
  rw [div_mul_cancel₀ _ ha, sub_self]

#print axioms rescale
#print axioms ambiguous
#print axioms potential
#print axioms cancellation
#print axioms moment
#print axioms fixed_input
#print axioms null_input
end ConformalPulse
