import Std
namespace DelayBudget

-- Agreement with a d-shift at r consecutive positions.
def Pass (s : Nat → α) (d r : Nat) : Prop := ∀ j, j < r → s j = s (j+d)

-- Every unobserved comparison symbol is fixed by the m-r free symbols.
-- A wrapped target is earlier than j. An unwrapped target is in the suffix.
theorem suffix {α : Type} (u v : Nat → α) (m d r : Nat)
    (dm : d < m) (rd : r ≤ d)
    (hu : ∀ j, u (j+m) = u j) (hv : ∀ j, v (j+m) = v j)
    (pu : Pass u d r) (pv : Pass v d r)
    (tail : ∀ j, r ≤ j → j < m → u j = v j) :
    ∀ j, j < m → u j = v j := by
  intro j
  induction j using Nat.strongRecOn with
  | ind j ih =>
    intro jm
    by_cases jr : j < r
    · rw [pu _ jr, pv _ jr]
      by_cases wrap : j+d < m
      · exact tail _ (by omega) wrap
      · rw [show j+d = j+d-m+m by omega, hu, hv]
        exact ih _ (by omega) (by omega)
    · exact tail _ (by omega) jm

-- Normalized by a common denominator D. a is the mass reporting one
-- on a uniform constant stream. R bounds the errors for sizes one and two.
theorem risk (D a R q : Nat) (one : D ≤ a+R) (two : a ≤ q*R) :
    D ≤ (q+1)*R := by
  rw [Nat.add_mul, Nat.one_mul]
  omega

-- At the minimum both inequalities are forced tight.
theorem tight (a R q : Nat) (one : (q+1)*R ≤ a+R) (two : a ≤ q*R) :
    a = q*R := by
  rw [Nat.add_mul, Nat.one_mul] at one
  omega

-- The budget multiplier 2 + 1/6 + 2/27 is strictly below 9/4.
theorem slack : 4 * (2 * 162 + 27 + 12) < 9 * 162 := by decide
theorem cap (q : Nat) (hq : 3 ≤ q) : 27*(q-1) ≤ 2*q^3 := by
  have h : 27 * (q-1) ≤ 6*q*q := by
    have b := Nat.mul_le_mul_right (q-3) (show 18 ≤ 6*q by omega)
    rw [Nat.mul_sub_left_distrib, Nat.mul_sub_left_distrib] at b
    have c := Nat.mul_le_mul_right q (show 18 ≤ 6*q by omega)
    omega
  have k := Nat.mul_le_mul_right (q*q) (show 6 ≤ 2*q by omega)
  rw [← Nat.mul_assoc, ← Nat.mul_assoc] at k
  rw [Nat.pow_succ, Nat.pow_two, ← Nat.mul_assoc, ← Nat.mul_assoc]
  exact Nat.le_trans h k

#print axioms suffix
#print axioms risk
#print axioms tight
#print axioms cap
#print axioms slack
end DelayBudget
