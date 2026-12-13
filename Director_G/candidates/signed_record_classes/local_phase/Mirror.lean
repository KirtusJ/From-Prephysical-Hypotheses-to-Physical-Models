import Mathlib

namespace PhaseChain

section
variable {A : Type*} [Ring A]

/-- Commutator of a bilinear edge with its first mode. -/
theorem edge_left (a b : A) (h : b*a = -(a*b)) :
    (a*b)*a - a*(a*b) = -(a*a*b) - a*a*b := by
  rw [mul_assoc a b a, h, mul_neg, ← mul_assoc]

/-- Commutator with its second mode. -/
theorem edge_right (a b : A) (h : b*a = -(a*b)) :
    (a*b)*b - b*(a*b) = a*(b*b) + a*(b*b) := by
  rw [← mul_assoc b a b, h, neg_mul, sub_neg_eq_add, mul_assoc]

theorem edge_disjoint (a b c : A) (ha : c*a = -(a*c)) (hb : c*b = -(b*c)) :
    (a*b)*c = c*(a*b) := by
  rw [← mul_assoc c a b, ha, neg_mul, mul_assoc a c b, hb, mul_neg, neg_neg, mul_assoc]

/-- The two staggered mirror signs differ. -/
theorem sign (i : ℕ) (a b : A) :
    ((-1:A)^(i+1)*a)*((-1:A)^i*b) = -(a*b) := by
  induction i with
  | zero => simp
  | succ i ih =>
    have hp (n : ℕ) (x : A) : (-1:A)^(n+1)*x = -((-1:A)^n*x) := by
      rw [pow_succ', mul_assoc, neg_one_mul]
    rw [hp (i+1) a, hp i b, neg_mul_neg]
    exact ih
end

/-- A bound on each rate after time normalization. -/
theorem bounded (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    2 * Real.sqrt (x*y) ≤ x+y := by
  nlinarith [Real.sq_sqrt (mul_nonneg hx hy), sq_nonneg (x-y)]

/-- Squared difference of successive square roots, after multiplying
by the positive denominator of the harmonic bound. -/
theorem harmonic (x y : ℝ) (hy : 0 ≤ y) (hx : y ≤ x) (h : x^2-y^2=1) :
    4*y^2*(x-y)^2 ≤ 1 := by
  have a : 0 ≤ 2*y*(x-y) := mul_nonneg (by positivity) (by linarith)
  have b : 2*y*(x-y) ≤ 1 := by nlinarith [sq_nonneg (x-y)]
  nlinarith [mul_le_mul_of_nonneg_left b a]

#print axioms edge_left
#print axioms edge_right
#print axioms edge_disjoint
#print axioms sign
#print axioms bounded
#print axioms harmonic
end PhaseChain
