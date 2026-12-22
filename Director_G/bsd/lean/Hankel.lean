import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
One-sided estimate after the two evaluation bounds. The Laguerre basis
calculation giving those hypotheses is separate.
-/
namespace RankReview

theorem signed_part (a b d n L : ℝ) (hn : 2 ≤ n)
    (ha : a^2 ≤ n^2 * L^2) (had : 6 * |a*d| ≤ n^4 * L^2) :
    -(n^4 * L^2) ≤ a^2 - 4*a*b + 2*b^2 + 2*a*d := by
  have h0 : 0 ≤ n^2-4 := by nlinarith
  have h1 := mul_nonneg h0 (mul_nonneg (sq_nonneg n) (sq_nonneg L))
  have h2 := neg_le_abs (a*d)
  have h3 := mul_nonneg (sq_nonneg (n^2)) (sq_nonneg L)
  nlinarith only [h1,h2,h3,ha,had,sq_nonneg (b-a)]

theorem trial_margin :
    (8:ℝ) * (26 / 10^118)^2 * (5 * 10^60)^4 + 280768000 = 46080 * 860^2 := by
  norm_num

-- P = B-c-A and K = A n^3. This form is three times the lower bound.
theorem mass_lower (P K D x y : ℝ) (hp : 0 < P)
    (h : K^2 ≤ 36*P*D) :
    0 ≤ 3 * P * x^2 - K * x * y + 3 * D * y^2 := by
  have coef : 0 < 12 * P := by linarith only [hp]
  apply nonneg_of_mul_nonneg_right _ coef
  nlinarith only [sq_nonneg (6*P*x-K*y),
    mul_nonneg (sub_nonneg.mpr h) (sq_nonneg y)]

-- S = A+B, t = A J^2, z = J^2, h = 39 C. Use S e = t.
theorem trial_negative (S t z h e : ℝ) (hs : 0 < S)
    (he : S*e = t) (margin : S*h < t^2*z) :
    (S*e^2 - 2*t*e)*z + h < 0 := by
  subst t
  apply neg_of_mul_neg_right _ hs.le
  nlinarith only [margin]

#print axioms mass_lower
#print axioms trial_negative
#print axioms signed_part
#print axioms trial_margin
end RankReview
