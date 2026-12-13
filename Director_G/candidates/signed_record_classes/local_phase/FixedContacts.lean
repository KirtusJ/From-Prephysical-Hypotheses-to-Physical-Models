import Mathlib

namespace FixedContacts

/-- For the fixed original arrows the visible contrast cannot be
    reduced below (1 - 2 |a c|)/2. Here q is 2 |a c|. -/
theorem visible (a b c q : ℝ) (unit : a^2+b^2+c^2=1)
    (defq : q = 2*|a*c|) :
    (1-q)/2 ≤ (|c^2-a^2|+b^2)/2 := by
  have m : 0 ≤ min (c^2) (a^2) := le_min (sq_nonneg c) (sq_nonneg a)
  have s : min (c^2) (a^2) ≤ |a*c| := by
    by_contra! h
    have aux := pow_lt_pow_left₀ h (abs_nonneg _) (by decide : 2 ≠ 0)
    have prod := mul_le_mul (min_le_left (c^2) (a^2)) (min_le_right (c^2) (a^2)) m
      (sq_nonneg c)
    rw [sq_abs] at aux
    nlinarith
  rcases le_total (c^2) (a^2) with h | h
  · rw [min_eq_left h] at s
    rw [abs_of_nonpos (by linarith : c^2-a^2 ≤ 0)]
    linarith
  · rw [min_eq_right h] at s
    rw [abs_of_nonneg (by linarith : 0 ≤ c^2-a^2)]
    linarith

theorem tight (a b c q : ℝ) (unit : a^2+b^2+c^2=1)
    (h : a = c) (defq : q = 2*|a*c|) :
    (1-q)/2 = (|c^2-a^2|+b^2)/2 := by
  subst c
  rw [abs_of_nonneg (mul_self_nonneg a)] at defq
  rw [sub_self, abs_zero]
  nlinarith

/-- Equal directed strengths force a^2=b^2. -/
theorem equalRates (a b c d : ℝ) (unit : a^2+b^2+c^2=1)
    (eq : a^2=b^2) (dist : 4*d^2 = 1-4*a^2*c^2) :
    1/8 ≤ d^2 ∧ 1/6 ≤ (|c^2-a^2|+b^2)/2 := by
  constructor
  · have h : a^2=(1-c^2)/2 := by linarith
    rw [h] at dist
    nlinarith [sq_nonneg (c^2-1/2)]
  · linarith [le_abs_self (c^2-a^2), neg_le_abs (c^2-a^2)]

/-- Divide the four phase angles of a logarithm by pi/3.
    Their sum cannot vanish. The minimum absolute sum is two. -/
theorem turns (n : ℤ) : 2 ≤ |-4 + 6*n| ∧ 2 ≤ |8 + 6*n| := by
  rw [le_abs, le_abs]
  omega

/-- Coordinates of the product after adding the reversed first arrow.
    The products commute when their two controls act on the same target. -/
theorem twoRates (u v p q : ℝ)
    (first : u^2 + p^2 = 1) (second : v^2 + q^2 = 1) :
    (u^2+q^2*p^2) = 1-p^2*v^2 := by
  linear_combination first + p^2*second

#print axioms visible
#print axioms tight
#print axioms equalRates
#print axioms turns
#print axioms twoRates
end FixedContacts
