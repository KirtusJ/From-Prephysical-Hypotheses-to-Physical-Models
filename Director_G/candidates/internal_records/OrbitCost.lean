import Mathlib
namespace OrbitCost
open Finset

/-- Every selected point pays the threshold price less its shortfall.
    For the budget it is safe to use the shortfall of the full set. -/
theorem price {ι : Type} (s u : Finset ι) (part : s ⊆ u) (loss : ι → ℚ)
    (t c : ℚ) (budget : ∑ i ∈ s, loss i ≤ c*s.card) :
    (t-c)*s.card ≤ ∑ i ∈ u, max (t-loss i) 0 := by
  have drop : ∑ i ∈ s, (t-loss i) ≤ ∑ i ∈ u, max (t-loss i) 0 :=
    le_trans (sum_le_sum (fun i _ => le_max_left _ _))
      (sum_le_sum_of_subset_of_nonneg part (fun i _ _ => le_max_right _ _))
  rw [sum_sub_distrib, sum_const, nsmul_eq_mul] at drop
  linarith

/-- Pair cardinality and a strict next-step witness suffice for the
    integer optimum, even if the two sign classes have different errors. -/
theorem integerBound (m n : ℕ) (a t c : ℚ) (gap : c < t)
    (h : (t-c)*(2*m) ≤ a) (stop : a < (t-c)*(2*((n:ℚ)+1))) :
    m ≤ n := by
  by_contra! more
  have step : (n:ℚ)+1 ≤ m := by exact_mod_cast (Nat.succ_le_of_lt more)
  nlinarith [mul_nonneg (sub_nonneg.mpr gap.le) (sub_nonneg.mpr step)]

/-- The floor is sharp when the cheapest complete shells of size B
    and cost D are extended by j members of the threshold shell. -/
theorem partialShell (b d j t c : ℚ)
    (chosen : j*(t-c) ≤ c*b-d)
    (next : c*b-d < (j+1)*(t-c)) :
    d+j*t ≤ c*(b+j) ∧ c*(b+j+1) < d+(j+1)*t := by
  constructor <;> linarith

/-- Available words, pinning either current sign or just the pair
    of complementary memory words, for the exact task. -/
theorem exactFraction (k r : ℕ) :
    (2:ℚ)^r / 2^(k+r) = 1/2^k ∧
    (2:ℚ)^(r+1) / 2^(k+r) = 2/2^k := by
  rw [pow_add, pow_succ]
  constructor <;> field_simp <;> ring

/-- Two launches differing only in the source. A predictor with the
    same remaining input on both cannot get better than a tie. -/
theorem blind (b : Bool) :
    (if b = false then 0 else 1) + (if b = true then 0 else 1) = 1 := by
  cases b <;> decide

#print axioms price
#print axioms integerBound
#print axioms partialShell
#print axioms exactFraction
#print axioms blind
end OrbitCost
