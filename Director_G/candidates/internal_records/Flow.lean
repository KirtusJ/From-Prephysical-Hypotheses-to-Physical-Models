import Mathlib

namespace FlowReader

/- Finite return lemma from Relay.lean, restated to keep this file standalone. -/
theorem shortReturn {α : Type} [Fintype α] (f : α → α)
    (hf : Function.Injective f) (x : α) :
    ∃ n : ℕ, 0 < n ∧ n ≤ Fintype.card α ∧ f^[n] x = x := by
  let g : Fin (Fintype.card α + 1) → α := fun i => f^[i.val] x
  have lt : Fintype.card α < Fintype.card (Fin (Fintype.card α + 1)) := by simp
  obtain ⟨i,j,hij,he⟩ := Fintype.exists_ne_map_eq_of_card_lt g lt
  have aux (a b : ℕ) (ha : a < b) (hb : b ≤ Fintype.card α)
      (eq : f^[a] x = f^[b] x) :
      ∃ n : ℕ, 0 < n ∧ n ≤ Fintype.card α ∧ f^[n] x = x := by
    refine ⟨b-a, by omega, by omega, ?_⟩
    apply hf.iterate a
    rw [← Function.iterate_add_apply, Nat.add_sub_of_le ha.le, ← eq]
  rcases lt_or_gt_of_ne hij with h | h
  · exact aux i j h (Nat.le_of_lt_succ j.isLt) he
  · exact aux j i h (Nat.le_of_lt_succ i.isLt) he.symm

variable {α G : Type} [Fintype α] [AddCommMonoid G]

def travel (f : α → α) (J : α → G) (x : α) (t : ℕ) : G :=
  ∑ i ∈ Finset.range t, J ((f^[i]) x)

theorem blindWord (f g : α → α) (hf : Function.Injective f)
    (hg : Function.Injective g) (u v : α → G) (x : α)
    (fu : ∀ a : ℕ, 0 < a → (f^[a]) x = x → travel f u x a = 0)
    (gv : ∀ b : ℕ, 0 < b → (g^[b]) x = x → travel g v x b = 0) :
    ∃ a b : ℕ, 0 < a ∧ 0 < b ∧ a+b ≤ 2 * Fintype.card α ∧
      (g^[b]) ((f^[a]) x) = x ∧
      travel f u x a + travel g v ((f^[a]) x) b = 0 := by
  obtain ⟨a,ha,ba,ea⟩ := shortReturn f hf x
  obtain ⟨b,hb,bb,eb⟩ := shortReturn g hg x
  refine ⟨a,b,ha,hb,by omega,?_,?_⟩
  · rw [ea,eb]
  · rw [ea,fu a ha ea, gv b hb eb, zero_add]

/- Translating along horizontal edges and along a full word generates
   all positions if the vertical increment b is nonzero mod p. -/
theorem uniform {p : ℕ} [Fact p.Prime] (a b : ZMod p) (hb : b ≠ 0)
    (n : ZMod p → ZMod p → ℕ)
    (edge : ∀ x y, n (x+1) y = n x y)
    (sweep : ∀ x y, n (x+a) (y+b) = n x y)
    (x y : ZMod p) : n x y = n 0 0 := by
  have flat (z w : ZMod p) : n z w = n 0 w := by
    have h (k : ℕ) : n (k : ZMod p) w = n 0 w := by
      induction k with
      | zero => simp
      | succ k ih => rw [Nat.cast_succ, edge, ih]
    simpa using h z.val
  have h (k : ℕ) : n 0 ((k : ZMod p) * b) = n 0 0 := by
    induction k with
    | zero => simp
    | succ k ih =>
      have t := sweep 0 ((k : ZMod p)*b)
      rw [flat (0+a)] at t
      rw [Nat.cast_succ, add_mul, one_mul, t, ih]
  rw [flat]
  simpa [hb] using h (y / b).val

theorem forcedCurrent {p a : ℕ} [Fact p.Prime] (ha : ¬ p ∣ a)
    (u v : ZMod p) (hv : v ≠ 0) (n : ZMod p → ZMod p → ℕ)
    (sweep : ∀ x y, n (x+u) (y+v) = n x y)
    (count : ∑ x, ∑ y, n x y = p*a) :
    ∃ x y, n (x+1) y ≠ n x y := by
  by_contra! flat
  have eq := uniform u v hv n flat sweep
  have card : (∑ x : ZMod p, ∑ y : ZMod p, n x y) = p*(p*n 0 0) := by
    calc
      _ = ∑ _ : ZMod p, ∑ _ : ZMod p, n 0 0 := by
        apply Finset.sum_congr rfl
        intro x _
        exact Finset.sum_congr rfl (fun y _ => eq x y)
      _ = _ := by simp [ZMod.card]
  rw [count] at card
  have hp : 0 < p := (Fact.out : p.Prime).pos
  exact ha ⟨n 0 0, Nat.eq_of_mul_eq_mul_left hp card⟩

#print axioms shortReturn
#print axioms blindWord
#print axioms uniform
#print axioms forcedCurrent
end FlowReader
