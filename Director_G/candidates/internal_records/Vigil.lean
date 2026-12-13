import Std

namespace Vigil
-- Non-increase suffices for a last deletion. No uniform clock is needed.
theorem stabilizes (a : Nat → Nat) (h : ∀ i j, i ≤ j → a j ≤ a i) (t : Nat) :
    ∃ s, t ≤ s ∧ ∀ j, s ≤ j → a j = a s := by
  suffices ∀ b t, a t ≤ b → ∃ s, t ≤ s ∧ ∀ j, s ≤ j → a j = a s from
    this (a t) t (by omega)
  intro b
  induction b with
  | zero =>
    intro u bound
    refine ⟨u, Nat.le_refl _, ?_⟩
    intro j ge
    have := h u j ge
    omega
  | succ b ih =>
    intro u bound
    by_cases q : ∃ j, u ≤ j ∧ a j < a u
    · obtain ⟨j,hj,lt⟩ := q
      obtain ⟨s,hs,hend⟩ := ih j (by omega)
      exact ⟨s,by omega,hend⟩
    · refine ⟨u,Nat.le_refl _,?_⟩
      intro j hj
      have := h u j hj
      have ge : ¬ a j < a u := fun lt => q ⟨j,hj,lt⟩
      omega

-- An accepted withdrawal still has a distinct locked neighbor at discharge.
theorem survives {α : Type} (live stays : α → Prop)
    (guard : ∀ i, live i → ¬ stays i → ∃ j, j ≠ i ∧ stays j)
    (start : ∃ i, live i) : ∃ j, stays j := by
  obtain ⟨i,hi⟩ := start
  by_cases keep : stays i
  · exact ⟨i,keep⟩
  · obtain ⟨j,_,hj⟩ := guard i hi keep
    exact ⟨j,hj⟩

-- Block codes respect the length-then-lexicographic order. A strict ascent
-- followed by a non-ascent would trigger a retirement across that boundary.
theorem constantBlocks (k : Nat) (pos : k > 0) (b : Nat → Nat)
    (period : ∀ i, b (i+k) = b i)
    (stable : ∀ i, b i < b (i+1) → b (i+1) < b (i+2)) (i : Nat) :
    b i = b (i+1) := by
  have no : ∀ j, b (j+1) ≤ b j := by
    intro j
    apply Nat.le_of_not_gt
    intro lt
    have grow : ∀ d, b j ≤ b (j+d) ∧ b (j+d) < b (j+d+1) := by
      intro d
      induction d with
      | zero => simp; omega
      | succ d ih =>
        have := stable (j+d) ih.2
        exact ⟨Nat.le_trans ih.1 (Nat.le_of_lt ih.2),this⟩
    have a := grow (k-1)
    rw [show j+(k-1)+1 = j+k by omega, period] at a
    omega
  have fall : ∀ d, b (i+1+d) ≤ b (i+1) := by
    intro d
    induction d with
    | zero => exact Nat.le_refl _
    | succ d ih => exact Nat.le_trans (no _) ih
  have z := fall (k-1)
  rw [show i+1+(k-1)=i+k by omega,period] at z
  exact Nat.le_antisymm z (no i)

-- Uniform survivor spacing d is an input period, and input period p
-- preserves a survivor. Hence the two least positive spacings agree.
theorem recovered (p d : Nat) (word shift : Nat → Prop)
    (leastWord : ∀ j, word j → p ≤ j) (leastShift : ∀ j, shift j → d ≤ j)
    (blocks : word d) (symm : shift p) : d = p :=
  Nat.le_antisymm (leastShift p symm) (leastWord d blocks)

#print axioms stabilizes
#print axioms survives
#print axioms constantBlocks
#print axioms recovered
end Vigil
