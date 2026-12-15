import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace MotionBalance

/- Uniform estimates independent of the trace height. -/
theorem current (A B g u v : ℝ) :
    (-u-A)+(-v+B)-(B-A+g) = -u-v-g := by ring

theorem impulse {ain aout bin bout : ℝ}
    (h : ain+bin=aout+bout) (h1 : bout ≠ bin) (h2 : bin ≤ bout) :
    0 < ain-aout ∧ ain-aout=bout-bin := by
  have hp := lt_of_le_of_ne h2 (Ne.symm h1)
  constructor <;> linarith

theorem inner {u x R : ℝ} (hu : 0 < u) (hx : 0 < x)
    (h : x*(u+|R|)<1) : 0 < 1/u-x := by
  apply sub_pos.mpr
  apply (lt_div_iff₀ hu).mpr
  nlinarith [mul_nonneg hx.le (abs_nonneg R)]

theorem loss {x v E : ℝ} (hj : |x| ≤ v*E) :
    (1-v)*E ≤ E+x ∧ E+x ≤ (1+v)*E := by
  have h := abs_le.mp hj
  constructor <;> linarith

theorem layer {L E e c : ℝ} (hl : 0 < L) (he : 0 < e) (hb : e ≤ E)
    (hu : L*E ≤ c) : L ≤ c/e ∧ e^2 ≤ c*(E/L) := by
  constructor
  · apply (le_div_iff₀ he).mpr
    exact (mul_le_mul_of_nonneg_left hb hl.le).trans hu
  · rw [← mul_div_assoc]
    apply (le_div_iff₀ hl).mpr
    have ht : e^2 ≤ E^2 := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_right hu (he.le.trans hb),
      mul_le_mul_of_nonneg_left ht hl.le]

theorem speed {t a b k C M : ℝ} (hv : b-a ≤ C*(t+M)) (ha : a ≤ -k) (hb : k ≤ b) :
    2*k-C*t ≤ C*M := by
  linarith

#print axioms current
#print axioms impulse
#print axioms inner
#print axioms loss
#print axioms layer
#print axioms speed
end MotionBalance
