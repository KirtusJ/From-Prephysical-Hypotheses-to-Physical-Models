import Mathlib

namespace RouteCount
variable {α : Type} [Fintype α]

/- truth x = none for an unvisited state. Otherwise it is the
   most recent launch value, which may differ from the current source. -/
def count (p : α → Bool) : ℕ := ∑ x, (p x).toNat

theorem budget (truth : α → Option Bool) (readout : α → Bool) :
    count (fun x => truth x == some true) + count (fun x => !(readout x)) +
      2 * count (fun x => (truth x).isNone && readout x) +
      4 * count (fun x => truth x == some false && readout x) =
    count (fun x => truth x == some false) + count readout +
      count (fun x => (truth x).isNone) +
      2 * count (fun x => (truth x).isSome && truth x != some (readout x)) := by
  unfold count
  simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro x _
  cases h : truth x with
  | none => cases k : readout x <;> simp
  | some b => cases b <;> cases k : readout x <;> decide

theorem balanced (truth : α → Option Bool) (readout : α → Bool)
    (bal : count (fun x => !(readout x)) = count readout) :
    count (fun x => truth x == some true) ≤
    count (fun x => truth x == some false) + count (fun x => (truth x).isNone) +
      2 * count (fun x => (truth x).isSome && truth x != some (readout x)) := by
  have hb := budget truth readout
  omega

theorem perfectFull (truth : α → Option Bool) (readout : α → Bool)
    (bal : count (fun x => !(readout x)) = count readout)
    (full : count (fun x => (truth x).isNone) = 0)
    (exactRead : count (fun x => (truth x).isSome && truth x != some (readout x)) = 0) :
    count (fun x => truth x == some true) ≤ count (fun x => truth x == some false) := by
  simpa [full, exactRead] using balanced truth readout bal

theorem sharp (B L p q : ℕ) (hq : q ≤ p) :
    B * (L + p + q) = B * L + B * (p - q) + 2 * (B * q) := by
  obtain ⟨a, ha⟩ := Nat.exists_eq_add_of_le hq
  subst p
  rw [Nat.add_sub_cancel_left]
  ring

#print axioms budget
#print axioms balanced
#print axioms perfectFull
#print axioms sharp
end RouteCount
