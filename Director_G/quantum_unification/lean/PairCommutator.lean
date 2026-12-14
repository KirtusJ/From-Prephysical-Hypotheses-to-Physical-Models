import Mathlib.Algebra.Ring.Commute
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.NoncommRing

/- Algebra on the finite-particle polynomial domain.
The Fock representation and Hilbert norm estimates are separate. -/
namespace PairCommutator

variable {R : Type*} [Ring R]

-- The two labels in each pair are from different chiralities.
-- x,y stand for the two one-particle contractions.
theorem pair (a b c d x y : R) (h₁ : b*c=c*b) (h₂ : a*d=d*a)
    (h₃ : a*c=c*a+x) (h₄ : b*d=d*b+y) :
    a*b*(c*d)-(c*d)*(a*b)=x*y+(x*(d*b)+c*a*y) := by
  have h : a*b*(c*d)=a*c*(b*d) := by
    rw [← mul_assoc, mul_assoc a b c,h₁,← mul_assoc,mul_assoc]
  have h' : c*a*(d*b)=c*d*(a*b) := by
    rw [← mul_assoc,mul_assoc c a d,h₂,← mul_assoc,mul_assoc]
  rw [h,h₃,h₄,add_mul,mul_add,mul_add,h']
  noncomm_ring

-- A fixed number of steps with an approximately scalar commutator.
-- The remainder is an exact ordered sum; no infinite exponential
-- series is asserted on an unbounded generator.
theorem telescoping (a b : R) (n : ℕ) :
    a*b^n-b^n*a =
    ∑ j ∈ Finset.range n, b^j*(a*b-b*a)*b^(n-1-j) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Nat.add_sub_cancel, Nat.sub_self, pow_zero,mul_one]
    have hs : (∑ j ∈ Finset.range n, b^j*(a*b-b*a)*b^(n-j)) =
              (a*b^n-b^n*a)*b := by
      rw [ih, Finset.sum_mul]
      apply Finset.sum_congr rfl
      intro j hj
      have hj' : j<n := Finset.mem_range.mp hj
      have he : n-j=n-1-j+1 := by omega
      rw [he,pow_succ,← mul_assoc]
    rw [hs,pow_succ]
    noncomm_ring

theorem vacuum (a b v : R) (ha : a*v=0) (n : ℕ) :
    a*(b^n*v) =
    ∑ j ∈ Finset.range n, (b^j*(a*b-b*a)*b^(n-1-j))*v := by
  rw [← Finset.sum_mul,← telescoping,sub_mul,mul_assoc (b^n) a v]
  simp [mul_assoc,ha]

#print axioms pair
#print axioms telescoping
#print axioms vacuum
end PairCommutator
