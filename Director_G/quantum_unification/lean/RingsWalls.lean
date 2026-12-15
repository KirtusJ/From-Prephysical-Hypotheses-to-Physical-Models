import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace RingsWalls

/- Static ring jumps and pressures. Variables x,y represent positive
dimensionless boundary loads, without the lapse factors. -/

theorem match_static {c k out E a b y : ℝ}
    (hi : 1 - c = a) (he : k = c * y) (ho : k - out = b) (h : E = 1 - out) :
    E = 1-y+a*y+b := by
  rw [← hi, ← ho, he, h]
  ring

theorem rates {c k y : ℝ} (hc : 0 < c) (he : k = c * y) : k / c = y := by
  rw [he]
  field_simp

theorem dust {p a b : ℝ} (ha : a ≠ 0) (hb : b ≠ 0)
    (hm : a ≠ b) (hp : p / a = p / b) : p = 0 := by
  have h := (div_eq_div_iff ha hb).mp hp
  exact (mul_eq_zero.mp (show p * (b-a) = 0 by linarith)).resolve_right (sub_ne_zero.mpr hm.symm)

theorem capacity {k b y : ℝ} (hk : 0 < k) (h : k*y ≤ b) (hb : b < k) :
    y < 1 := by
  apply lt_of_mul_lt_mul_left _ hk.le
  linarith

theorem wall_surplus {a x y z : ℝ} (hx : a*y < x) (hw : y-x = z) :
    z < (1-a)*y ∧ a*z < (1-a)*x := by
  rw [← hw]
  constructor <;> linarith

theorem ceiling {a x y z p : ℝ} (ha : a < 1) (hx : a*y < x)
    (hw : y-x = z) (h : y ≤ p) :
    z < (1-a)*p := by
  exact lt_of_lt_of_le (wall_surplus hx hw).1
    (mul_le_mul_of_nonneg_left h (by linarith))

theorem doubled {a x y z p : ℝ} (ha : a < 1) (hx : a*y < x)
    (hw : y-x = z) (h : 2*y ≤ p) :
    2*z < (1-a)*p := by
  have r := ceiling ha hx hw (show y ≤ p/2 by linarith)
  linarith

theorem sharp_choice {a z f r : ℝ} (ha : a < 1) (hr : r < 1)
    (hz : 0 < z) (hf : 0 < f) :
    let y := z/(1-r)
    let x := r*y
    y-x=z ∧ 0 < y/f ∧ 0 < z/(f*(1-a)) := by
  dsimp
  have hw : 0 < 1-r := by linarith
  refine ⟨?_, div_pos (div_pos hz hw) hf, div_pos hz (mul_pos hf (by linarith))⟩
  field_simp
  ring

#print axioms match_static
#print axioms rates
#print axioms dust
#print axioms capacity
#print axioms wall_surplus
#print axioms ceiling
#print axioms doubled
#print axioms sharp_choice
end RingsWalls
