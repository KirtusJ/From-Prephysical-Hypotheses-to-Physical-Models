import Mathlib

namespace TwoEnds

variable {X : Type} (x : ℤ → X) (step : X → X → X)
    (advance : ∀ i : ℤ, x (i+1) = step (x i) (x (i-1)))
    (invert : ∀ a b, step a (step a b) = b)
    (z : X) (quiet : ∀ b, step z b = b)

include advance invert in
theorem backward (i : ℤ) : x (i-1) = step (x i) (x (i+1)) := by
  rw [advance i, invert]

include advance invert quiet in
theorem mirror (l : ℤ) (hl : x l = z) (r : ℤ) :
    x (l+r) = x (l-r) := by
  have pos (n : ℕ) : x (l+n) = x (l-n) := by
    induction n using Nat.twoStepInduction with
    | zero => simp
    | one =>
      push_cast
      rw [advance l, hl, quiet]
    | more n h0 h1 =>
      push_cast at *
      have a := advance (l + (n+1 : ℤ))
      have b := backward x step advance invert (l - (n+1 : ℤ))
      rw [show l+(n+1:ℤ)+1 = l+(n+2:ℤ) by ring,
          show l+(n+1:ℤ)-1 = l+n by ring] at a
      rw [show l-(n+1:ℤ)-1 = l-(n+2:ℤ) by ring,
          show l-(n+1:ℤ)+1 = l-n by ring] at b
      rw [a, b, h0, h1]
  by_cases h : 0 ≤ r
  · simpa only [Int.toNat_of_nonneg h] using pos r.toNat
  · have a := pos (-r).toNat
    rw [Int.toNat_of_nonneg (by omega), ← sub_eq_add_neg, sub_neg_eq_add] at a
    exact a.symm

include advance invert quiet in
theorem doublePeriod (l : ℤ) (hz : x 0 = z) (hl : x l = z) (t : ℤ) :
    x (t+2*l) = x t := by
  have a := mirror x step advance invert z quiet l hl (l+t)
  have b := mirror x step advance invert z quiet 0 hz t
  rw [show l+(l+t)=t+2*l by ring, show l-(l+t) = -t by ring] at a
  exact a.trans (by simpa using b.symm : x (-t) = x t)

include advance invert quiet in
theorem nextGap (l d : ℤ) (hl : x l = z)
    (prev : x (l-d) = z) (empty : ∀ t : ℤ, 0 < t → t < d → x (l-t) ≠ z) :
    x (l+d) = z ∧ ∀ t : ℤ, 0 < t → t < d → x (l+t) ≠ z := by
  constructor
  · rw [mirror x step advance invert z quiet l hl d, prev]
  · intro t ht htd
    rw [mirror x step advance invert z quiet l hl t]
    exact empty t ht htd

theorem noUniformSpacing : ∃ x : Fin 3 → Bool,
    x 0 = false ∧ x 1 = false ∧ x 2 = true ∧
    ∀ t : Fin 3, x (t+2) = xor (x t) (!(x (t+1))) := by
  refine ⟨fun t => decide (t = 2), ?_⟩
  decide

#print axioms backward
#print axioms mirror
#print axioms doublePeriod
#print axioms nextGap
#print axioms noUniformSpacing
end TwoEnds
