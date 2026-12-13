import Mathlib

namespace ClosedReader

/-- Real XOR phase identity for an exactly returned two-dimensional register. -/
theorem parityPhase (a b c : Bool) :
    (a.toNat : ℤ) + b.toNat + c.toNat
      - (Bool.xor a b).toNat - (Bool.xor a c).toNat - (Bool.xor b c).toNat
      + (Bool.xor (Bool.xor a b) c).toNat = 4 * (a && b && c).toNat := by
  cases a <;> cases b <;> cases c <;> decide

private theorem split_pair (x y : ℝ) : |x| + |y| = max |x+y| |x-y| := by
  rw [abs_eq_max_neg, abs_eq_max_neg, abs_eq_max_neg, abs_eq_max_neg]
  simp only [max_def]
  split_ifs <;> linarith

/-- The four torus diagonal values, in order +++, ++-, +-+, +--.
    The last four inequalities are the orientation obstruction.
    These assumptions suffice for the complete l1 bound. -/
theorem hull (a b c d : ℝ)
    (ha : |a| ≤ 1) (hb : |b| ≤ 1) (hc : |c| ≤ 1) (hd : |d| ≤ 1)
    (hi : |a+b+c-d| ≤ 2) (hj : |a+b-c+d| ≤ 2)
    (hk : |a-b+c+d| ≤ 2) (hl : |-a+b+c+d| ≤ 2) :
    |a+b+c+d| + |a+b-c-d| + (|a-b+c-d| + |a-b-c+d|) ≤ 4 := by
  rw [split_pair, split_pair (a-b+c-d)]
  simp only [max_add, add_max, max_le_iff]
  repeat' apply And.intro
  all_goals rw [split_pair, max_le_iff]
  all_goals simp only [abs_le] at *
  all_goals constructor <;> constructor <;> linarith

/-- An odd response in the hull cannot improve the one-copy bias. -/
theorem bias (u v w r t : ℝ) (hx : |u| + |v| + (|w| + |r|) ≤ 4)
    (ht : 0 ≤ t) (he : t ≤ 1) :
    |(u*t + v*t + (w*t + r*t^3))/4| ≤ t := by
  have h3 : t^3 ≤ t := pow_le_of_le_one ht he (by decide)
  rw [abs_div,abs_of_pos (by norm_num : (0:ℝ) < 4),div_le_iff₀ (by norm_num : (0:ℝ)<4)]
  refine (abs_add_le _ _).trans ?_
  refine (add_le_add (abs_add_le _ _) (abs_add_le _ _)).trans ?_
  simp only [abs_mul, abs_of_nonneg ht, abs_of_nonneg (pow_nonneg ht 3)]
  nlinarith [mul_le_mul_of_nonneg_right hx ht,
    mul_le_mul_of_nonneg_left h3 (abs_nonneg r)]

#print axioms hull
#print axioms bias
#print axioms parityPhase
end ClosedReader
