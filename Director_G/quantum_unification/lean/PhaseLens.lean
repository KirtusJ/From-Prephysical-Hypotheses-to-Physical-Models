import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace PhaseLens

/- Quantitative steps used in the support sweep, spatial and mass
sampling, and the estimates for a critical double cone. -/
theorem inside_cylinder (r x y t a T : ℝ) (lt : t < T)
    (ht : 0 ≤ t) (hx : x ≤ r + y) (hy : 0 ≤ y) (h : y^2+a^2 ≤ t^2) :
    (max 0 (x-r))^2+a^2 < T^2 := by
  have hu : max 0 (x-r) ≤ y := max_le hy (by linarith)
  nlinarith [le_max_left 0 (x-r), sq_le_sq' (by linarith [le_max_left 0 (x-r)] : -y ≤ max 0 (x-r)) hu]

theorem sweep (a t b d : ℝ) (hb : 0 < b) (hb' : b < 1)
    (ha : 0 < a) (hd : 0 < d) (hs : a^2=t^2+d^2) :
    (b*t/a)^2 < 1 := by
  rw [div_pow, div_lt_iff₀ (sq_pos_of_pos ha)]
  have hb2 : b^2 < 1 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right hb2.le (sq_nonneg t), sq_pos_of_pos hd,
    show (b*t)^2=b^2*t^2 by ring]

theorem margin (p t b δ : ℝ) (hp : p ≤ (1+δ/2)*b) (ht : t ≤ δ*b/3)
    (hd : 0 < δ) (hb : 0 < b) : p + t < (1+δ)*b := by nlinarith

theorem height (x a R : ℝ) (hr : 0 < R)
    (h : a^2+x^2 ≤ R^2) : a + x^2/(2*R) ≤ R := by
  rw [← le_sub_iff_add_le', div_le_iff₀ (by linarith : 0 < 2*R)]
  nlinarith [sq_nonneg (R-a)]

theorem grid_error (p U T d r M e : ℝ)
    (hu : U ≤ 2*T*r/p + e)
    (hl : 2*r*(T+d)/p - e ≤ M)
    (he : 2*e ≤ d*r/p) : U-M ≤ -(d*r)/p := by
  have a : 2*T*r/p+e-(2*r*(T+d)/p-e)=2*e-2*(d*r/p) := by ring
  rw [neg_div]
  linarith

#print axioms inside_cylinder
#print axioms sweep
#print axioms margin
#print axioms height
#print axioms grid_error
end PhaseLens
