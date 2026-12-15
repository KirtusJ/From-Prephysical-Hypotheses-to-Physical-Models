import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace DensityDirections

/-- In a sample of seven directions two proper hyperplanes,
each containing at most three samples, cannot cover them all. -/
theorem cover {ι : Type} [DecidableEq ι] (s x y : Finset ι)
    (h : 7 ≤ s.card) (hc : s ⊆ x ∪ y) :
    4 ≤ x.card ∨ 4 ≤ y.card := by
  have a := Finset.card_le_card hc
  have b := Finset.card_union_le x y
  by_cases g : 4 ≤ x.card
  · exact Or.inl g
  right; linarith

/-- Four-sample uniqueness and seven squared readings imply equality
of two real linear forms, up to sign. The four-sample condition is a
hypothesis. It follows from the particular monomials in the text. -/
theorem phase {ι V : Type} [DecidableEq ι] [Neg V]
    (s : Finset ι) (h : 7 ≤ s.card) (read : V → ι → ℝ)
    (neg : ∀ v i, read (-v) i = -read v i)
    (unique : ∀ u v, 4 ≤ (s.filter (fun i => read u i = read v i)).card → u=v)
    (u v : V) (eq : ∀ i ∈ s, (read u i)^2=(read v i)^2) : u=v ∨ u= -v := by
  let x := s.filter (fun i => read u i = read v i)
  let y := s.filter (fun i => read u i = read (-v) i)
  have hc : s ⊆ x ∪ y := by
    intro i hi
    have t : (read u i-read v i)*(read u i+read v i)=0 := by nlinarith [eq i hi]
    rcases mul_eq_zero.mp t with a|a
    · exact Finset.mem_union.mpr (Or.inl (Finset.mem_filter.mpr ⟨hi,sub_eq_zero.mp a⟩))
    · have e : read u i = read (-v) i := by rw [neg]; linarith
      exact Finset.mem_union.mpr (Or.inr (Finset.mem_filter.mpr ⟨hi,e⟩))
  rcases cover s x y h hc with hx|hy
  · exact Or.inl (unique u v hx)
  · exact Or.inr (unique u (-v) hy)

noncomputable def factor (q v : ℝ) := 12/q^4+64*v^2/q^5+64*v^4/q^6

theorem strict (q r v : ℝ) (hq : 0 < q) (hr : q < r) : factor r v < factor q v := by
  have h : 12/r^4 < 12/q^4 := by gcongr
  have a : 64*v^2/r^5 ≤ 64*v^2/q^5 := by gcongr
  have b : 64*v^4/r^6 ≤ 64*v^4/q^6 := by gcongr
  unfold factor
  linarith

theorem invert (q r v : ℝ) (hq : 0 < q) (hr : 0 < r)
    (h : factor r v = factor q v) : r=q := by
  rcases lt_trichotomy r q with h'|h'|h'
  · exact False.elim ((strict r q v hr h').ne h.symm)
  · exact h'
  exact False.elim ((strict q r v hq h').ne h)

#print axioms cover
#print axioms phase
#print axioms strict
#print axioms invert
end DensityDirections
