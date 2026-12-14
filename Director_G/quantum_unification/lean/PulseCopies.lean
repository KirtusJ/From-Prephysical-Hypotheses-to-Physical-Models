import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace PulseCopies

theorem off_diagonal (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    1/(a*b*(a+b)^2) ≤ (1/a^4+1/b^4)/8 := by
  have h := sq_nonneg (a-b)
  have h1 : 1/(a*b*(a+b)^2) ≤ 1/(4*a^2*b^2) := by
    apply one_div_le_one_div_of_le (by positivity)
    nlinarith [mul_nonneg (mul_pos ha hb).le h]
  refine h1.trans ?_
  rw [← sub_nonneg, show (1/a^4+1/b^4)/8-1/(4*a^2*b^2) = (1/a^2-1/b^2)^2/8 by
      field_simp
      ring]
  positivity

-- u is the squared modulus of the overlap of two single-run vectors.
theorem independent (u : ℝ) (hu : 0 ≤ u) (hh : u ≤ 1) (n : ℕ) :
    1 - u^n ≤ (n:ℝ)*(1-u) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,Nat.cast_succ]
    nlinarith [mul_nonneg (sub_nonneg.mpr (pow_le_one₀ hu hh (n:=n))) (sub_nonneg.mpr hh)]

theorem advantage (u d r : ℝ) (hu : 0 ≤ u) (hh : u ≤ 1)
    (n : ℕ) (loss : 1-u ≤ r^2) (measurement : d^2 ≤ 1-u^n) :
    d^2 ≤ (n:ℝ)*r^2 :=
  measurement.trans ((independent u hu hh n).trans (mul_le_mul_of_nonneg_left loss (by positivity)))

theorem testing (a b loss p q : ℝ)
    (el : 0 ≤ loss) (left : loss * p ≤ a) (right : loss * q ≤ b)
    (err : 1/2 ≤ p+q) : loss/4 ≤ max a b := by
  nlinarith [mul_le_mul_of_nonneg_left err el, le_max_left a b,le_max_right a b]

-- Gaussian product variance after the fourth moment formula.
theorem gaussian (a b c v : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hp : c^2 ≤ a*b)
    (aa : a ≤ v) (bb : b ≤ v) : a*b+2*c^2-c^2 ≤ 2*v^2 := by
  nlinarith [mul_le_mul aa bb hb (ha.trans aa)]

#print axioms off_diagonal
#print axioms independent
#print axioms advantage
#print axioms testing
#print axioms gaussian
end PulseCopies
