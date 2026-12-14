import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- Positive and negative labels must sum separately to N.  In a
Wick chaos of order d, j positive labels have parity N.  The two
parity classes have the same leading coefficient when d >= 3.
Here d = n+2 and j = k+1.  The endpoint cases j=0,d do not enter. -/
namespace SignedShells
open Finset

theorem strip (n k : ℕ) :
    (n+2).choose (k+1)*(k+1)*(n+2-(k+1)) =
      (n+2)*(n+1)*n.choose k := by
  rw [← Nat.succ_mul_choose_eq (n+1) k, mul_assoc,
    Nat.succ_sub_succ_eq_sub, ← Nat.choose_mul_succ_eq, Nat.succ_eq_add_one]
  ring

theorem unweighted (n : ℕ) :
    ∑ k ∈ range (n+1), (n+2).choose (k+1)*(k+1)*(n+2-(k+1)) =
    (n+2)*(n+1)*2^n := by
  simp_rw [strip]
  rw [← mul_sum, Nat.sum_range_choose]

-- Project onto one parity by multiplying by 1 + b (-1)^k.
-- For b = +1 or -1 the sum is twice that of the selected terms.
theorem parity (n : ℕ) (hn : n ≠ 0) (b : ℤ) :
    ∑ k ∈ range (n+1), (1 + b * (-1)^k) *
      (↑((n+2).choose (k+1)*(k+1)*(n+2-(k+1))) : ℤ) =
      ↑((n+2)*(n+1)*2^n) := by
  simp_rw [strip, Nat.cast_mul, add_mul, one_mul]
  rw [sum_add_distrib]
  have a : ∑ k ∈ range (n+1), (n.choose k : ℤ) = ↑(2^n : ℕ) := by
    exact_mod_cast Nat.sum_range_choose n
  have e : ∑ k ∈ range (n+1), (-1:ℤ)^k * ↑(n.choose k) = 0 := by
    rw [Int.alternating_sum_range_choose, if_neg hn]
  have aux : ∀ k, b * (-1:ℤ)^k * (↑(n+2) * ↑(n+1) * ↑(n.choose k)) =
      (b * ↑(n+2) * ↑(n+1)) * ((-1:ℤ)^k * ↑(n.choose k)) := by
    intro k
    ring
  simp_rw [aux]
  rw [← mul_sum, ← mul_sum, e, a, mul_zero, add_zero]

theorem exceptional (b : ℤ) :
    ∑ k ∈ range 1, (1 + b * (-1)^k) *
      (↑((2:ℕ).choose (k+1)*(k+1)*(2-(k+1))) : ℤ) =
      (1+b)*2 := by simp

theorem lowOrders :
    (Nat.choose 4 1 * 1 * 3 + Nat.choose 4 3 * 3 * 1 = 24) ∧
      (Nat.choose 4 2 * 2 * 2 = 24) ∧
      (Nat.choose 6 1 * 1 * 5 + Nat.choose 6 3 * 3 * 3 +
       Nat.choose 6 5 * 5 * 1 = 240) ∧
      (Nat.choose 6 2 * 2 * 4 + Nat.choose 6 4 * 4 * 2 = 240) := by
  decide

#print axioms strip
#print axioms unweighted
#print axioms parity
#print axioms exceptional
#print axioms lowOrders
end SignedShells
