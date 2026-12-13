import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MatchedContact.Moving

/-- Unit phase vectors (s,c) and (t,d) represent (sin δ, cos δ).
The squared sine of their phase difference is bounded by the squared
difference of their cotangents whenever both cotangents are finite. -/
theorem sine_difference_bound (s c t d : ℝ) (se : s^2 + c^2 = 1)
    (so : t^2 + d^2 = 1) (hs : s ≠ 0) (ht : t ≠ 0) :
    (s*d - c*t)^2 ≤ (c/s - d/t)^2 := by
  have factor : s*d - c*t = (d/t - c/s)*s*t := by
    field_simp
    ring
  have hs1 : s^2 ≤ 1 := by linarith [sq_nonneg c]
  have ht1 : t^2 ≤ 1 := by linarith [sq_nonneg d]
  rw [factor, mul_pow, mul_pow]
  calc
    _ ≤ (d/t - c/s)^2 * 1 * 1 :=
      mul_le_mul (mul_le_mul_of_nonneg_left hs1 (sq_nonneg _)) ht1
        (sq_nonneg _) (by positivity)
    _ = (c/s - d/t)^2 := by ring

/-- Pointwise quadratic estimate with constants uniform wherever the premises
hold. The two phase equations and the local bounds on their coefficients are
hypotheses supplied by the regular-band scattering calculation. -/
theorem quadratic_conversion (s c t d r g b h θ C rmin gmin : ℝ)
    (se : s^2 + c^2 = 1) (so : t^2 + d^2 = 1) (hs : s ≠ 0) (ht : t ≠ 0)
    (even : c/s = (h+b)/(g*r)) (odd : d/t = h/r)
    (rpos : 0 < rmin) (rbound : rmin ≤ r)
    (gpos : 0 < gmin) (gbound : gmin ≤ g)
    (residual : |b - h*(g-1)| ≤ C*θ) :
    (s*d - c*t)^2 ≤ (C/(gmin*rmin))^2 * θ^2 := by
  have hr := lt_of_lt_of_le rpos rbound
  have hg := lt_of_lt_of_le gpos gbound
  have denom := mul_pos hg hr
  have lower := mul_le_mul gbound rbound rpos.le hg.le
  have diff : (h+b)/(g*r) - h/r = (b-h*(g-1))/(g*r) := by
    field_simp
    ring
  have error : |(h+b)/(g*r) - h/r| ≤ (C/(gmin*rmin))*θ := by
    rw [diff, abs_div, abs_of_pos denom]
    calc
      _ ≤ (C*θ)/(g*r) := div_le_div_of_nonneg_right residual denom.le
      _ ≤ (C*θ)/(gmin*rmin) :=
        div_le_div_of_nonneg_left (le_trans (abs_nonneg _) residual) (mul_pos gpos rpos) lower
      _ = _ := by ring
  have sq_bound : ((h+b)/(g*r) - h/r)^2 ≤ ((C/(gmin*rmin))*θ)^2 :=
    sq_le_sq.mpr (error.trans (le_abs_self _))
  calc
    _ ≤ (c/s - d/t)^2 := sine_difference_bound s c t d se so hs ht
    _ = ((h+b)/(g*r) - h/r)^2 := by rw [even, odd]
    _ ≤ ((C/(gmin*rmin))*θ)^2 := sq_bound
    _ = _ := by ring

end MatchedContact.Moving
