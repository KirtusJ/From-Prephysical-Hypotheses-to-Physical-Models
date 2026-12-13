import Mathlib

namespace ReversibleRelay

/- No bound on idle motion other than being a permutation. -/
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

/- Write R = r+1. Bound a block with k illuminated and d dark visits
   by cross multiplication against r/(r+B). -/
theorem upper {k d r B : ℕ} (hk : k ≤ r) (hd : B ≤ d) :
    k * (r+B) ≤ r * (k+d) := by
  have h := Nat.mul_le_mul hk hd
  nlinarith

theorem lower {k d r B : ℕ} (hk : r ≤ k) (hd : d ≤ B) :
    r * (k+d) ≤ k * (r+B) := by
  have h := Nat.mul_le_mul hk hd
  nlinarith

theorem combine (r B : ℕ) (blocks : List (ℕ × ℕ))
    (h : ∀ u ∈ blocks, u.1 * (r+B) ≤ r * (u.1+u.2)) :
    (blocks.map Prod.fst).sum * (r+B) ≤
    r * (blocks.map (fun u => u.1+u.2)).sum := by
  induction blocks with
  | nil => simp
  | cons a l ih =>
    have h1 := h a (by simp)
    have h2 := ih (fun u hu => h u (List.mem_cons_of_mem a hu))
    simp only [List.map_cons, List.sum_cons]
    rw [add_mul, mul_add r (a.1 + a.2)]
    exact Nat.add_le_add h1 h2

theorem counterHit (h R : ℕ) (hh : Nat.Coprime h R)
    (x y : Fin R) (eq : (h*x.val)%R = (h*y.val)%R) : x = y := by
  have e : h*x.val ≡ h*y.val [MOD R] := eq
  have m : x.val ≡ y.val [MOD R] := Nat.ModEq.cancel_left_of_coprime hh.symm e
  exact Fin.ext (by simpa only [Nat.ModEq, Nat.mod_eq_of_lt x.isLt,
                                  Nat.mod_eq_of_lt y.isLt] using m)

#print axioms shortReturn
#print axioms upper
#print axioms lower
#print axioms combine
#print axioms counterHit
end ReversibleRelay
