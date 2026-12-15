import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace FlatMotion

/- Opposite and equal temporal signs of two physical symbols. In
equal-stress averages the opposite signs have a small frequency difference.
No frequency decomposition of a cut-off constrained datum is assumed. -/

theorem diff_vector (x y z u v w : ℝ) :
    (x^2+y^2+z^2)*(u^2+v^2+w^2) - (x*u+y*v+z*w)^2 =
      (x*v-y*u)^2+(y*w-z*v)^2+(z*u-x*w)^2 := by ring

theorem diff_massive (x y z u v w m : ℝ) :
    (x^2+y^2+z^2+m^2)*(u^2+v^2+w^2+m^2) - (x*u+y*v+z*w+m^2)^2 =
      (x*v-y*u)^2+(y*w-z*v)^2+(z*u-x*w)^2+
        m^2*((x-u)^2+(y-v)^2+(z-w)^2) := by ring

theorem difference {a b x y z u v w m : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (pa : a^2 = x^2+y^2+z^2+m^2) (pb : b^2 = u^2+v^2+w^2+m^2) :
    (a-b)^2 ≤ (x-u)^2+(y-v)^2+(z-w)^2 := by
  have dot : x*u+y*v+z*w+m^2 ≤ a*b := by
    apply le_of_sq_le_sq _ (mul_nonneg ha hb)
    rw [mul_pow, pa, pb]
    apply le_of_sub_nonneg
    rw [diff_massive]
    positivity
  linarith

theorem scale {a b p L : ℝ} (hL : 0 < L) (hp : 0 ≤ p)
    (h : (a-b)^2 ≤ (p/L)^2) (n : ℕ) :
    |a-b|^n * L^n ≤ p^n := by
  rw [← mul_pow]
  apply pow_le_pow_left₀ (by positivity)
  apply (le_div_iff₀ hL).mp
  apply le_of_sq_le_sq _ (by positivity)
  rwa [sq_abs]

theorem triangle (a b r : ℝ) :
    ((a+b)^2-r^2)*(r^2-(a-b)^2) =
      4*r^2*a^2-(b^2-a^2-r^2)^2 := by ring

theorem transverse {a b r : ℝ} (hr : 0 < r)
    (left : (a-b)^2 ≤ r^2) (right : r^2 ≤ (a+b)^2) :
    0 ≤ a^2-((b^2-a^2-r^2)/(2*r))^2 := by
  have z := mul_nonneg (sub_nonneg.mpr right) (sub_nonneg.mpr left)
  rw [triangle] at z
  rw [sub_nonneg, div_pow, div_le_iff₀ (by positivity)]
  linarith

theorem circle_front {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    a^2-((b^2-a^2-(a+b)^2)/(2*(a+b)))^2 = 0 := by
  field_simp
  ring

theorem edge {u v p q : ℝ} (r : u+v = p+q) : u ≤ p ∧ v ≤ q → u = p ∧ v = q := by
  intro hv
  constructor <;> linarith [hv.1,hv.2]

#print axioms diff_vector
#print axioms diff_massive
#print axioms difference
#print axioms scale
#print axioms triangle
#print axioms transverse
#print axioms circle_front
#print axioms edge
end FlatMotion
