import Mathlib

namespace ReplayCost

-- At a fixed native phase, an eight-step deterministic machine is
-- time homogeneous. Equivalently, equal states at phase-equivalent
-- times force identical future outputs. Both hidden state and phase
-- may be read when producing a symbol.
theorem separate {S Y : Type*} (mem : ℕ → S) (out : ℕ → Y)
    (propagate : ∀ i j, i % 8 = j % 8 → mem i = mem j → mem (i+1) = mem (j+1))
    (display : ∀ i j, i % 8 = j % 8 → mem i = mem j → out i = out j)
    (i j : ℕ) (phase : i % 8 = j % 8) (same : mem i = mem j) :
    ∀ t, out (i+t) = out (j+t) := by
  have hp : ∀ t, (i+t) % 8 = (j+t) % 8 := by
    intro t
    rw [Nat.add_mod i, Nat.add_mod j, phase]
  have h : ∀ t, mem (i+t) = mem (j+t) := by
    intro t
    induction t with
    | zero => exact same
    | succ t ih => exact propagate (i+t) (j+t) (hp t) ih
  exact fun t => display (i+t) (j+t) (hp t) (h t)

theorem capacity {S Y : Type*} [Fintype S] (k : ℕ) (mem : ℕ → S) (out : ℕ → Y)
    (propagate : ∀ i j, i % 8 = j % 8 → mem i = mem j → mem (i+1) = mem (j+1))
    (display : ∀ i j, i % 8 = j % 8 → mem i = mem j → out i = out j)
    (distinct : ∀ i j : Fin k, (∀ t, out (8*i.val+t) = out (8*j.val+t)) → i=j) :
    k ≤ Fintype.card S := by
  have hi : Function.Injective (fun i : Fin k => mem (8*i.val)) := by
    intro i j h
    exact distinct i j (separate mem out propagate display _ _ (by simp) h)
  simpa using Fintype.card_le_of_injective _ hi

#print axioms capacity
end ReplayCost
