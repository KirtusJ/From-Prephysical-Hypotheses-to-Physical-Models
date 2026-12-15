import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

namespace RingsCrest

/- Global control of the peak of the two-mode wall signal. -/
open Real

theorem times_sine (n : ℕ) (x : ℝ) :
    |sin (n*x)| ≤ n*|sin x| := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.cast_succ, add_mul, one_mul, Real.sin_add]
    refine le_trans (abs_add_le _ _) ?_
    rw [abs_mul, abs_mul, add_mul, one_mul]
    apply add_le_add
    · exact le_trans (mul_le_of_le_one_right (abs_nonneg _) (abs_cos_le_one _)) ih
    · exact mul_le_of_le_one_left (abs_nonneg _) (abs_cos_le_one _)

theorem half_angle (x : ℝ) : 1 - cos x = 2 * sin (x/2)^2 := by
  have h := cos_two_mul (x/2)
  rw [show 2*(x/2) = x by ring] at h
  nlinarith [sin_sq_add_cos_sq (x/2)]

theorem times_cosine (k : ℕ) (x : ℝ) :
    1 - cos (k*x) ≤ (k:ℝ)^2*(1 - cos x) := by
  have h := times_sine k (x/2)
  have e := pow_le_pow_left₀ (abs_nonneg _) h 2
  rw [sq_abs, mul_pow, sq_abs] at e
  rw [half_angle, half_angle, show (k:ℝ)*x/2 = k*(x/2) by ring]
  linarith

theorem crest (k : ℕ) (ho : Odd k) (x : ℝ) :
    |(k:ℝ)^2*cos x - cos (k*x)| ≤ (k:ℝ)^2 - 1 := by
  have h := times_cosine k (x+π)
  rw [mul_add, cos_add_nat_mul_pi, ho.neg_one_pow, cos_add_pi] at h
  rw [abs_le]
  constructor
  · linarith
  · linarith [times_cosine k x]

theorem seven (x : ℝ) :
    |(49 * cos x - cos (7*x))/48| ≤ 1 := by
  have h := crest 7 (by decide) x
  norm_num at h
  rw [abs_div, abs_of_pos (by norm_num : (0:ℝ)<48)]
  linarith

theorem saturated :
    (49 * cos 0 - cos (7*0))/48 = 1 := by norm_num

#print axioms times_sine
#print axioms half_angle
#print axioms times_cosine
#print axioms crest
#print axioms seven
#print axioms saturated
end RingsCrest
