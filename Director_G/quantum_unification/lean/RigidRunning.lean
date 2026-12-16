import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace RigidRunning

/- Gauge g squared uses vector index one. Time = log(Q/Q0) / (16π²). -/
theorem gamma (L R h : ℝ) :
    2*(260/11*h-10*L-9*R)+(20*h-22*L) = 740/11*h-42*L-18*R := by ring

theorem gauge_margin (L R : ℝ) :
    8*L^2+14*R^2-56/11*(L+R)^2=(2:ℝ)/11*(4*L-7*R)^2 := by ring

theorem ratio_bound (L R h : ℝ) (hL : 0≤L) (hR : 0≤R)
    (hy : 10*h≤L+R) :
    (2*(740/11)*h-84*L-36*R)*(L+R)+(8*L^2+14*R^2) ≤
    -(94/11)*(L+R)^2 := by
  have a := mul_le_mul_of_nonneg_right hy (add_nonneg hL hR)
  nlinarith [sq_nonneg L, mul_nonneg hL hR]

theorem inverse_relation (h u h' u' a b : ℝ) (hu : h*u=1)
    (dh : h'=2*h*(a*h-b)) (du : u'=2*b*u-2*a) :
    h'*u+h*u'=0 := by
  rw [dh,du]
  linear_combination 2*a*h*hu

theorem active_ray :
    (2:ℝ)*(740/11)*1859=(183/14-1)*(8*2590) ∧
    (8:ℝ)*2590=14*1480 ∧
    (740:ℝ)/11*1860<42*2590+18*1480 := by norm_num

theorem slope_split (A B t : ℝ) :
    (B+14*t)-(A+8*t)=B-A+6*t := by ring

theorem tree_match {k l L R : ℝ} (hk : 0<k) (h : l≤k)
    (hr : 0<R) (hm : k*L=l*R) : L≤R := by
  have h1 := mul_le_mul_of_nonneg_right h hr.le
  exact le_of_mul_le_mul_left (hm.trans_le h1) hk

theorem late_exclusion (A B t : ℝ) (ht : A-B<6*t)
    (ha : 0<A+8*t)  :
    (B+14*t)⁻¹ < (A+8*t)⁻¹ := by
  have h : A+8*t<B+14*t := by linarith
  rw [← one_div, ← one_div]
  exact one_div_lt_one_div_of_lt ha h

#print axioms gamma
#print axioms gauge_margin
#print axioms ratio_bound
#print axioms inverse_relation
#print axioms active_ray
#print axioms slope_split
#print axioms tree_match
#print axioms late_exclusion
end RigidRunning
