import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace OccupiedVertex

-- For a bit string (a0,b0,a1,b1), an odd number of the four CHSH tests fail.
theorem parity (a b c d : Bool) :
    xor (xor (xor a b) (xor c b)) (xor (xor a d) (!(xor c d))) = true := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

-- At a winning middle vertex the two endpoint error probabilities are ≤ r.
-- First-order sampling makes their agreement probability this polynomial.
theorem agreement (p q r : ℝ) (hp : p ≤ r) (hq : q ≤ r) (hr : r ≤ 1/2) :
    (1-r)^2+r^2 ≤ (1-p)*(1-q)+p*q := by
  have h₁ := mul_nonneg (sub_nonneg.mpr hp) (show 0 ≤ 1-2*q by linarith)
  have h₂ := mul_nonneg (sub_nonneg.mpr hq) (show 0 ≤ 1-2*r by linarith)
  nlinarith

-- The witness event has P-mass at least the middle-win mass times 'agreement',
-- and Q-mass at most e. This theorem supplies the normalized scalar bound.
theorem order_cost (e p q dist : ℝ) (small : e ≤ 1/4)
    (hp : (1-e)*((1-e/(1-e))^2+(e/(1-e))^2) ≤ p)
    (hq : q ≤ e) (tv : p-q ≤ dist) :
    1-4*e+2*e^2/(1-e) ≤ dist := by
  have hn : 1-e ≠ 0 := by linarith
  have h : (1-e)*((1-e/(1-e))^2+(e/(1-e))^2)-e =
      1-4*e+2*e^2/(1-e) := by field_simp; ring
  linarith

theorem positive_excess (e : ℝ) (h₁ : 0 < e) (h₂ : e < 1) :
    1-4*e < 1-4*e+2*e^2/(1-e) := by
  have hsq : 0 < e^2 := sq_pos_of_pos h₁
  have hd : 0 < 1-e := by linarith
  have frac : 0 < 2*e^2/(1-e) := div_pos (by linarith) hd
  linarith

end OccupiedVertex
