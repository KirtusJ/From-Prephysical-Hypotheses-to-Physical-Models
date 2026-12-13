import Mathlib

namespace Response

variable {X : Type} [Fintype X] [DecidableEq X]

theorem traceControl (U V E : Matrix X X ℂ) (h : U * V = 1) :
    Matrix.trace (V * E * U) = Matrix.trace E := by
  rw [Matrix.trace_mul_comm, ← mul_assoc, h, one_mul]

theorem traceSeries {T : Type} [Fintype T] (U V E : T → Matrix X X ℂ)
    (hu : ∀ t, U t * V t = 1) :
    Matrix.trace (∑ t, V t * E t * U t) = ∑ t, Matrix.trace (E t) := by
  rw [Matrix.trace_sum]
  exact Finset.sum_congr rfl fun t _ => traceControl _ _ _ (hu t)

omit [Fintype X] [DecidableEq X] in
theorem gain {R D : Finset X} {x : X} (h : R ⊆ D)
    (he : x ∈ D) (hx : x ∉ R) : R.card + 1 ≤ D.card := by
  exact Finset.card_lt_card ⟨h, fun bad => hx (bad he)⟩

omit [Fintype X] in
theorem switchCost (R D₀ D₁ : Finset X) (h₀ : R ⊆ D₀) (h₁ : R ⊆ D₁)
    (leaves : ∃ x, x ∉ R ∧ (x ∈ D₀ ∨ x ∈ D₁)) :
    2 * R.card + 1 ≤ D₀.card + D₁.card ∧
    R.card + 1 ≤ (D₀ ∪ D₁).card := by
  obtain ⟨x,hx,he⟩ := leaves
  constructor
  · have a := Finset.card_le_card h₀
    have b := Finset.card_le_card h₁
    rcases he with he | he
    · have := gain h₀ he hx
      omega
    · have := gain h₁ he hx
      omega
  · exact gain (h₀.trans Finset.subset_union_left)
      (Finset.mem_union.mpr he) hx

omit [DecidableEq X] in
theorem ensemble (p : Equiv.Perm X) (e : X → ℚ) :
    ∑ x, e (p x) = ∑ x, e x := Equiv.sum_comp p e

omit [Fintype X] [DecidableEq X] in
theorem closedStart (R : Set X) (f : Bool → X → X)
    (hf : ∀ a, Set.MapsTo (f a) R R) (x : X) (hx : x ∈ R) (w : List Bool) :
    w.foldl (fun y a => f a y) x ∈ R := by
  induction w generalizing x with
  | nil => exact hx
  | cons a w ih => exact ih _ (hf a hx)

theorem counts (q r : ℕ) (h : r < q) :
    2 * (q - (r + 1)) + 2 * r + 2 = 2 * q ∧
    (q - r) + (q - (r+1)) + 2 * r + 1 = 2 * q := by omega

#print axioms traceControl
#print axioms traceSeries
#print axioms gain
#print axioms switchCost
#print axioms ensemble
#print axioms closedStart
#print axioms counts
end Response
