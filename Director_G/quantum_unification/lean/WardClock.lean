import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace WardClock

/- Trace and dimension steps in the finite-time estimate.
The inputs to the scalar bounds are the stated integral inequalities. -/

theorem cosine_pair (y : ℝ) :
    7/16 ≤ y+(2*y-1)^2 := by nlinarith [sq_nonneg (2*y-3/4)]

theorem double_count (n u z : ℝ) (hp : n/2*(7/16) ≤ u) (hh : u ≤ 2*z) :
    7*n/64 ≤ z := by linarith

theorem trace_floor (n L e z t : ℝ) (hl : 0 < L) (he : 0 ≤ e)
    (hz : 7*n/64 ≤ z) (ht : t ≥ 2/L*e*z) :
    2*(7*e/(64*L))*n ≤ t := by
  have hi := mul_le_mul_of_nonneg_left hz (mul_nonneg
    (div_nonneg (by norm_num : (0:ℝ) ≤ 2) hl.le) he)
  calc
    _ = 2/L*e*(7*n/64) := by ring
    _ ≤ t := hi.trans ht


theorem pair_sum (n c b trace upper : ℝ) (hc : 0 ≤ c) (hn : 0 < n)
    (hl : c*n ≤ b) (hu : b^2 ≤ trace*(upper*n)) :
    c^2*n ≤ trace*upper := by
  apply le_of_mul_le_mul_right _ hn
  have hp := mul_nonneg hc hn.le
  calc
    _ = (c*n)^2 := by ring
    _ ≤ b^2 := by nlinarith
    _ ≤ _ := by linarith

theorem absorb (total localPart far c : ℝ)
    (hh : total = localPart + far) (hl : localPart ≤ total/2)
    (hf : far ≤ c) : total ≤ 2*c := by linarith

theorem cutoff_ratio (x y dist r : ℝ)
    (hx : x ≤ y+dist) (hy : 0 ≤ y) (hd : 0 ≤ dist) (hr : 0 < r) :
    (x+r)/(y+r) ≤ 1+dist/r := by
  rw [div_le_iff₀ (show 0 < y+r by linarith)]
  field_simp
  rw [le_div_iff₀ hr]
  nlinarith [mul_nonneg hy hd, mul_le_mul_of_nonneg_right hx hr.le]

theorem off_origin (m e r : ℝ) (hm : e*r ≤ m) :
    e*(m+r) ≤ (1+e)*m := by linarith

theorem duration_fit (Δ t A : ℝ) (ha : 0 < A) (heq : Δ*A = t)
    (m : ℝ) (hm : 0 < m) (h : m < Δ) :
    0 < A*m ∧ A*m < t :=
  ⟨mul_pos ha hm, by nlinarith [mul_lt_mul_of_pos_left h ha]⟩

#print axioms cosine_pair
#print axioms double_count
#print axioms trace_floor
#print axioms pair_sum
#print axioms absorb
#print axioms cutoff_ratio
#print axioms off_origin
#print axioms duration_fit
end WardClock
