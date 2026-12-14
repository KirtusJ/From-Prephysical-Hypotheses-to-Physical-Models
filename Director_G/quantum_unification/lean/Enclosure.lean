import GaussMove

/- Geometry enters through the forest hypothesis and the exterior-field
   implication for each maximal monochromatic cluster.  This file proves
   only the combinatorial implication from those analytic hypotheses. -/
namespace Enclosure

variable {α : Type} (side : α → Bool) (inside : α → α → Prop)

def Chain (i j k : α) : Prop :=
  side i = side k ∧ side i ≠ side j ∧ inside i j ∧ inside j k

def Forest : Prop :=
  ∀ a i j : α, inside a i → inside a j → i = j ∨ inside i j ∨ inside j i

def Hit (i j : α) : Prop :=
  ∃ a, side a = side i ∧ (a = i ∨ inside a i) ∧ inside a j

theorem alternate (tree : Forest inside) {i j : α} (off : side i ≠ side j)
    (ij : Hit side inside i j) (ji : Hit side inside j i) :
    ∃ x y z, Chain side inside x y z := by
  obtain ⟨a,ha,ai,aj⟩ := ij
  obtain ⟨b,hb,bj,bi⟩ := ji
  have order : inside i j ∨ inside j i := by
    rcases ai with he|hi
    · exact Or.inl (he ▸ aj)
    rcases tree a i j hi aj with hij|hs
    · exact False.elim (off (congrArg side hij))
    · exact hs
  rcases order with h|h
  · exact ⟨b,i,j,hb,fun e => off (e.symm.trans hb),bi,h⟩
  · exact ⟨a,j,i,ha,fun e => off (ha.symm.trans e),aj,h⟩

theorem alternating_triple (tree : Forest inside) (L R : Finset α)
    (phase : α → α → ℝ)
    (labels : ∀ i ∈ L, ∀ j ∈ R, side i ≠ side j)
    (exterior : ∀ i ∈ L, ∀ j ∈ R, phase i j ≠ 0 →
      Hit side inside i j ∧ Hit side inside j i)
    (signal : ∑ i ∈ L, ∑ j ∈ R, phase i j ≠ 0) :
    ∃ a b c, Chain side inside a b c := by
  obtain ⟨i,hi,n⟩ := Finset.exists_ne_zero_of_sum_ne_zero signal
  obtain ⟨j,hj,p⟩ := Finset.exists_ne_zero_of_sum_ne_zero n
  obtain ⟨s,t⟩ := exterior i hi j hj p
  exact alternate side inside tree (labels i hi j hj) s t

#print axioms alternate
#print axioms alternating_triple
end Enclosure
