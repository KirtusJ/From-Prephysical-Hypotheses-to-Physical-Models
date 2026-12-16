import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace FoldMass

/- Sum-of-squares bound for a list of power coefficients with
the constant term omitted. Evaluation starts with the linear term. -/
def poly (t : ℝ) : List ℝ → ℝ
  | [] => 0
  | a::b => a*t + t*poly t b

def squares : List ℝ → ℝ
  | [] => 0
  | a::b => a^2+squares b

theorem sum_positive (c : List ℝ) : 0 ≤ squares c := by
  induction c with
  | nil => simp [squares]
  | cons a b ih => exact add_nonneg (sq_nonneg _) ih

theorem sum_bound (t : ℝ) (c : List ℝ) (ht : 0 ≤ t) (hu : t ≤ 1) :
    (poly t c)^2 ≤ (c.length : ℝ) * t^2 * squares c := by
  induction c with
  | nil => simp [poly, squares]
  | cons a b ih =>
    have aux : (poly t b)^2 ≤ (b.length:ℝ)*squares b := by
      refine le_trans ih ?_
      exact mul_le_mul_of_nonneg_right (mul_le_of_le_one_right
        (by positivity) (show t^2 ≤ 1 by nlinarith)) (sum_positive b)
    have pos : 0 ≤ (b.length:ℝ) := by positivity
    have step : (a+poly t b)^2 ≤ ((b.length:ℝ)+1)*(a^2+squares b) := by
      by_cases h : (b.length:ℝ) = 0
      · rw [h] at aux ⊢
        have e : poly t b=0 := by nlinarith
        rw [e]
        nlinarith [sum_positive b]
      have hlt := lt_of_le_of_ne pos (Ne.symm h)
      apply le_of_mul_le_mul_left _ hlt
      nlinarith [sq_nonneg ((b.length:ℝ)*a-poly t b),
        mul_le_mul_of_nonneg_left aux (add_nonneg pos zero_le_one)]
    simp only [poly, squares, List.length_cons, Nat.cast_add, Nat.cast_one]
    nlinarith [mul_le_mul_of_nonneg_left step (sq_nonneg t)]

theorem determinant (t S : ℝ) (c : List ℝ)
    (hS : squares c ≤ S) (hl : c.length ≤ 120)
    (ht : 0 ≤ t) (htop : t * (1 + 120*S) ≤ 1) :
    1/2 ≤ 1 + poly t c ∧ 1 + poly t c ≤ 3/2 := by
  have hc := sum_positive c
  have hs := le_trans hc hS
  have hu : t ≤ 1 := by nlinarith
  have hn : (c.length : ℝ) ≤ 120 := by exact_mod_cast hl
  have h1 : (poly t c)^2 ≤ 120*t^2*S := by
    apply le_trans (sum_bound t c ht hu)
    exact mul_le_mul (mul_le_mul_of_nonneg_right hn (sq_nonneg t)) hS hc (by positivity)
  have h2 := sq_nonneg (t*(1-120*S))
  have h3 : 0 ≤ t*(1+120*S) := by positivity
  have h4 : (t*(1+120*S))^2 ≤ 1 := by
    nlinarith [mul_le_of_le_one_right h3 htop]
  constructor <;> nlinarith [sq_nonneg (poly t c - 1/2), sq_nonneg (poly t c + 1/2)]

#print axioms sum_positive
#print axioms sum_bound
#print axioms determinant
end FoldMass
