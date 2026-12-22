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

#print axioms signed_part
#print axioms trial_margin
end RankReview
