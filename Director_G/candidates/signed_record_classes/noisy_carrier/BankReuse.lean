import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Ring

/-!
# First repeated slot of a cyclic record bank

Slot times start at zero. At a fixed final vertex the last outgoing rail is
given, so candidate locations of a single left step preceding a final right
step range over the first t - 1 times. Under a fresh bank per time, two
different such histories have overlap γ², and a history with itself has
overlap one. With K cyclic reused banks, identical slot labels give overlap
one. These overlap laws and equal positive edge-history amplitudes are the
physical premises of the final probability comparison.
-/

namespace BankReuse

/-- The available slot labels up to a fixed last-rail read have no repeat
as long as the prefix contains at most as many writes as there are banks. -/
theorem prefix_slots_injective {K n : ℕ} (hn : n ≤ K) :
    Function.Injective (fun i : Fin n => i.val % K) := by
  intro i j h
  apply Fin.ext
  simpa [Nat.mod_eq_of_lt (lt_of_lt_of_le i.isLt hn),
    Nat.mod_eq_of_lt (lt_of_lt_of_le j.isLt hn)] using h

/-- For arbitrary prefixes the two bank footprints have exactly the Hamming
distance of the original two left-time sets. Thus any overlap of the form
γ to this distance coincides, before any temporal bank reuse. -/
theorem prefix_disagreements {K n : ℕ} (hn : n ≤ K)
    (left right : Finset (Fin n)) :
    let slot := fun i : Fin n => i.val % K
    ((left.image slot) \ (right.image slot)).card +
        ((right.image slot) \ (left.image slot)).card =
      (left \ right).card + (right \ left).card := by
  dsimp only
  have inj := prefix_slots_injective hn
  rw [← Finset.image_sdiff left right inj, ← Finset.image_sdiff right left inj,
    Finset.card_image_of_injective _ inj, Finset.card_image_of_injective _ inj]

/-- In the first prefix longer than the bank, the unique increasing collision
is between times zero and K. This is the unordered-pair statement. -/
theorem first_increasing_collision {K : ℕ} (_hk : 0 < K)
    (i j : Fin (K+1)) (hij : i < j) :
    i.val % K = j.val % K ↔ i = 0 ∧ j = Fin.last K := by
  have hj := j.isLt
  have hij' : i.val < j.val := hij
  have hi : i.val < K := by omega
  constructor
  · intro equal
    by_cases last : j.val = K
    · constructor
      · apply Fin.ext
        simpa [Nat.mod_eq_of_lt hi, last] using equal
      · exact Fin.ext last
    · have hj' : j.val < K := by omega
      rw [Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hj'] at equal
      omega
  · rintro ⟨rfl, rfl⟩
    simp

theorem first_collision_ordered {K : ℕ} (hk : 0 < K) (i j : Fin (K+1)) :
    i.val % K = j.val % K ↔
      i = j ∨ (i = 0 ∧ j = Fin.last K) ∨ (i = Fin.last K ∧ j = 0) := by
  constructor
  · intro h
    rcases lt_trichotomy i j with lt | eq | gt
    · exact Or.inr (Or.inl ((first_increasing_collision hk i j lt).mp h))
    · exact Or.inl eq
    · obtain ⟨hj, hi⟩ := (first_increasing_collision hk j i gt).mp h.symm
      exact Or.inr (Or.inr ⟨hi, hj⟩)
  · rintro (rfl | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) <;> simp

/-- Each diagonal term of the ordered-pair sum has overlap one. Off-diagonal
terms have the square of the one-slot real overlap under fresh writes. -/
def freshWeight {n : ℕ} (γ : ℝ) (p : Fin n × Fin n) : ℝ :=
  if p.1 = p.2 then 1 else γ^2

/-- In the cyclic model the relevant distinction is the physical bank label. -/
def cyclicWeight (K : ℕ) {n : ℕ} (γ : ℝ) (p : Fin n × Fin n) : ℝ :=
  if p.1.val % K = p.2.val % K then 1 else γ^2

theorem early_weights_agree {K n : ℕ} (hn : n ≤ K)
    (γ : ℝ) (p : Fin n × Fin n) :
    cyclicWeight K γ p = freshWeight γ p := by
  have eqv : p.1.val % K = p.2.val % K ↔ p.1 = p.2 :=
    ⟨fun h => prefix_slots_injective hn h, fun h => congrArg (fun i : Fin n => i.val % K) h⟩
  simp [cyclicWeight, freshWeight, eqv]

theorem pair_difference {K : ℕ} (hk : 0 < K) (γ : ℝ)
    (p : Fin (K+1) × Fin (K+1)) :
    cyclicWeight K γ p - freshWeight γ p =
      (if p = (0, Fin.last K) then 1-γ^2 else 0) +
      (if p = (Fin.last K, 0) then 1-γ^2 else 0) := by
  have ends : (0 : Fin (K+1)) ≠ Fin.last K := by
    intro h
    have v := congrArg Fin.val h
    simp at v
    omega
  rcases p with ⟨i,j⟩
  by_cases eq : i = j
  · subst j
    have noForward : ¬ (i = 0 ∧ i = Fin.last K) := fun h => ends (h.1.symm.trans h.2)
    have noReverse : ¬ (i = Fin.last K ∧ i = 0) := fun h => ends (h.2.symm.trans h.1)
    simp [cyclicWeight, freshWeight, noForward, noReverse]
  · by_cases forward : i = 0 ∧ j = Fin.last K
    · obtain ⟨rfl, rfl⟩ := forward
      simp [cyclicWeight, freshWeight, ends, Ne.symm ends]
    · by_cases backward : i = Fin.last K ∧ j = 0
      · obtain ⟨rfl, rfl⟩ := backward
        simp [cyclicWeight, freshWeight, ends, Ne.symm ends]
      · simp [cyclicWeight, freshWeight, first_collision_ordered hk, eq, forward, backward]

/-- Exact excess in the specified single-left, final-right vertex after K+2
balanced steps; the denominator is the common squared path denominator.
The right side compares cyclic to fresh banks, for any real γ. -/
theorem first_edge_excess {K : ℕ} (hk : 0 < K) (γ : ℝ) :
    (∑ p : Fin (K+1) × Fin (K+1), cyclicWeight K γ p) / (2:ℝ)^(K+2) -
    (∑ p : Fin (K+1) × Fin (K+1), freshWeight γ p) / (2:ℝ)^(K+2) =
      2*(1-γ^2) / (2:ℝ)^(K+2) := by
  rw [← sub_div, ← Finset.sum_sub_distrib]
  simp only [pair_difference hk, Finset.sum_add_distrib, Finset.sum_ite_eq',
    Finset.mem_univ, if_true]
  ring

end BankReuse
