import Mathlib

namespace Wheel
/- k = word length minus one. In the rival frame the two inputs
   to the wheel are the outgoing and incoming ends of a window. -/
def delta (a b : Bool) : ℕ := 1 + a.toNat - b.toNat

def distinctThree (p q : ℕ) : Prop :=
  p % 3 ≠ 0 ∧ q % 3 ≠ 0 ∧ (p + q) % 3 ≠ 0

instance (p q : ℕ) : Decidable (distinctThree p q) := by
  unfold distinctThree
  infer_instance

theorem ideal : ∀ a b, distinctThree (delta a a) (delta b b) := by decide

theorem sameTurn : ∀ a b c d, distinctThree (delta a b) (delta c d) →
    delta a b = delta c d ∧ delta a b ≠ 0 := by decide

theorem overlap : ∀ a b c, delta a b = delta b c → delta a b ≠ 0 →
    delta a b = 1 := by decide

theorem one : ∀ a b, delta a b = 1 → a = b := by decide

theorem distinguish (k : ℕ) (hk : 0 < k) (x : ℕ → Bool)
    (separated : ∃ i, i ≤ k ∧ x i ≠ x (i + k)) :
    ∃ j, j < k ∧ ¬distinctThree (delta (x j) (x (j+k)))
                 (delta (x (j+1)) (x (j+1+k))) := by
  by_contra! h
  have same (i : ℕ) (hi : i ≤ k) :
      delta (x i) (x (i+k)) = delta (x 0) (x k) := by
    induction i with
    | zero => simp
    | succ i ih =>
      have he := sameTurn _ _ _ _ (h i (by omega))
      exact he.1.symm.trans (ih (by omega))
  have hn := (sameTurn _ _ _ _ (h 0 hk)).2
  rw [Nat.zero_add] at hn
  have base := overlap _ _ _ (same k le_rfl).symm hn
  obtain ⟨i, hi, hne⟩ := separated
  exact hne (one _ _ ((same i hi).trans base))

theorem twoCannot (f : Bool → Bool) (h : Function.Injective f) (x : Bool) :
    f (f x) = x := by
  have hn : f false ≠ f true := fun e => by cases h e
  cases x <;> cases a : f false <;> cases b : f true <;> simp_all

#print axioms ideal
#print axioms sameTurn
#print axioms overlap
#print axioms one
#print axioms distinguish
#print axioms twoCannot
end Wheel
