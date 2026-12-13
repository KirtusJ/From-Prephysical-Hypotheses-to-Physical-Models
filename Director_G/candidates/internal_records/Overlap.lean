import Atlas
namespace Overlap

-- At each offset a pulse takes two time steps per cell. If its new
-- source value is reliable on that diagonal, so is the buffered write.
def Link {A : Type} (s p : Nat) (buf src : Nat → Nat → A)
    (meet : Nat → Prop) : Prop :=
  ∃ emit : Nat → Nat → Prop,
    (∀ t, s ≤ t → (emit t 0 ↔ meet t)) ∧
    (∀ t j, s ≤ t → j+1 < p → (emit (t+2) (j+1) ↔ emit t j)) ∧
    (∀ t j, (emit t j → buf (t+1) j = src t j) ∧
            (¬emit t j → buf (t+1) j = buf t j))

theorem stable {A : Type} {s p : Nat} {buf src : Nat → Nat → A}
    {meet : Nat → Prop} (h : Link s p buf src meet)
    (v : Nat) (ready : s ≤ v) (yes : meet v)
    (target : Nat → A)
    (read : ∀ u j, v ≤ u → meet u → j < p → src (u+2*j) j = target j)
    (j t : Nat) (inside : j < p) (late : v+2*j+1 ≤ t) : buf t j = target j := by
  obtain ⟨emit,at0,moves,write⟩ := h
  have steady : ∀ d, buf (v+2*j+1+d) j = target j := by
    intro d
    induction d with
    | zero =>
      have e := (Atlas.diagonal s p emit meet at0 moves v j ready inside).mpr yes
      exact ((write (v+2*j) j).1 e).trans (read v j (by omega) yes inside)
    | succ d ih =>
      let u := v+1+d
      have hu : v ≤ u := by unfold u; omega
      rw [show v+2*j+1+d.succ = u+2*j+1 by unfold u; omega]
      by_cases e : emit (u+2*j) j
      · have a := (Atlas.diagonal s p emit meet at0 moves u j (by omega) inside).mp e
        exact ((write (u+2*j) j).1 e).trans (read u j hu a inside)
      · rw [(write (u+2*j) j).2 e,show u+2*j=v+2*j+1+d by unfold u; omega]
        exact ih
  rw [show t=v+2*j+1+(t-(v+2*j+1)) by omega]
  exact steady _

-- Both links have the same rest coordinate j when the second link
-- reads. It must start strictly later since reads precede commits.
theorem chain {A : Type} {s p v w : Nat} {X Y Z : Nat → Nat → A}
    {first second : Nat → Prop}
    (a : Link s p Y X first) (b : Link s p Z Y second)
    (hv : s ≤ v ∧ v < s+p ∧ first v)
    (hw : v < w ∧ w ≤ v+p ∧ second w)
    (target : Nat → A)
    (src : ∀ u j, v ≤ u → first u → j < p → X (u+2*j) j = target j)
    (j t : Nat) (inside : j < p) (late : s+4*p ≤ t+2) :
    Z t j = target j := by
  apply stable b w (by omega) hw.2.2 target _ j t inside (by omega)
  intro u k hu _ hk
  exact stable a v hv.1 hv.2.2 target src k (u+2*k) hk (by omega)

-- Induct backwards over the number of cells still to compare.
-- ok d t says that at distance d from the end the register is correct.
theorem verdict (ok : Nat → Nat → Prop) (s p : Nat) (hp : 0 < p)
    (last : ∀ t, s+4*p ≤ t+2 → ok 0 (t+1))
    (step : ∀ d t, d+1 < p → s+4*p ≤ t+2 → ok d t → ok (d+1) (t+1))
    (t : Nat) (late : s+5*p ≤ t+2) : ok (p-1) t := by
  suffices ∀ d u, d < p → s+4*p+d+1 ≤ u+2 → ok d u from
    this (p-1) t (by omega) (by omega)
  intro d
  induction d with
  | zero =>
    intro u _ h
    cases u with
    | zero => omega
    | succ u => apply last; omega
  | succ d ih =>
    intro u hd h
    cases u with
    | zero => omega
    | succ u => exact step d u hd (by omega) (ih u (by omega) (by omega))

#print axioms stable
#print axioms chain
#print axioms verdict
end Overlap
