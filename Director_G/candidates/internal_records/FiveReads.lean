import Mathlib

namespace FiveReads
open Finset

-- The two coordinates on one projective line. Digits are 0,1,w,1+w.
def times (a b : Fin 4) : Fin 4 :=
  if a = 0 ∨ b = 0 then 0 else ⟨1 + ((a.val + b.val - 2) % 3), by omega⟩

def errors (x y : Fin 4) : ℕ :=
  (if x = 0 then 1 else 0) +
  (if y = 0 then 1 else 0) +
  (if y = times 1 x then 1 else 0) +
  (if y = times 2 x then 1 else 0) +
  (if y = times 3 x then 1 else 0)

theorem count : ∀ x y : Fin 4, errors x y = 1 ∨ errors x y = 5 := by decide

theorem parity : ∀ (s : Fin 2) (x y : Fin 4),
    (5 * s.val + errors x y + 1) % 2 = s.val := by decide

theorem unwrite (s r : ℕ) : (r+s+s)%2 = r%2 := by omega

-- Four kernels, each of size M/4 and all containing the same zero.
theorem cover {X : Type} [DecidableEq X] (a b : Finset X) (z : X)
    (ha : z ∈ a) (hb : z ∈ b) :
    (a ∪ b).card + 1 ≤ a.card + b.card := by
  have h := card_pos.mpr (show (a ∩ b).Nonempty from ⟨z, mem_inter.mpr ⟨ha,hb⟩⟩)
  have e := card_union_add_card_inter a b
  omega

theorem noFour {X : Type} [DecidableEq X] (a b c d : Finset X) (z : X)
    (ha : z ∈ a) (hb : z ∈ b) (hc : z ∈ c) (hd : z ∈ d)
    {m : ℕ} (e : a.card + b.card + c.card + d.card = m) :
    (a ∪ b ∪ c ∪ d).card + 3 ≤ m := by
  have h := cover a b z ha hb
  have g := cover (a ∪ b) c z (mem_union.mpr (Or.inl ha)) hc
  have k := cover (a ∪ b ∪ c) d z (mem_union.mpr (Or.inr hc)) hd
  omega

#print axioms count
#print axioms parity
#print axioms unwrite
#print axioms cover
#print axioms noFour
end FiveReads
