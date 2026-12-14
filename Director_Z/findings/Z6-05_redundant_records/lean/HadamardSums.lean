/-
Z6-05, the two sums the argument for every k uses (Director Z6, 11 December 2026).
(1) Σ_{x ∈ {0,1}} (-1)^(x·c) = 2 if c is even and 0 if c is odd: with u = 0 the end amplitude is
    ±2 exactly when s_S ⊕ x' ⊕ z_1 ⊕ … ⊕ z_k = 0 (c is that sum of bits).
(2) For u ≥ 1 the sum has one term, of absolute value 1: |(-1)^n| = 1.
-/
import Mathlib
open Finset

theorem hadamard_sum (c : ℕ) :
    (∑ x in range 2, ((-1 : ℤ) ^ (x * c))) = if Even c then 2 else 0 := by
  simp only [sum_range_succ, sum_range_zero, zero_mul, pow_zero, one_mul, zero_add]
  rcases Nat.even_or_odd c with h | h
  · rw [if_pos h, h.neg_one_pow]; norm_num
  · rw [if_neg (Nat.not_even_iff_odd.mpr h), h.neg_one_pow]; norm_num

theorem single_term (n : ℕ) : |((-1 : ℤ) ^ n)| = 1 := by simp

#print axioms hadamard_sum
#print axioms single_term
