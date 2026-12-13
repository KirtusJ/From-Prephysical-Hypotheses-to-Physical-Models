import Origin

open Set
namespace SharedOrigin

-- An entire internal history can be one element of W.
-- Feasible b includes all laws and the constraint that the output is b.
theorem bothOutputs {W : Type*} [TopologicalSpace W] [CompactSpace W]
    (feasible : Bool → Set (Stream × W))
    (closed : ∀ b, IsClosed (feasible b))
    (covers : ∀ b x, (pointed x ↔ b = true) → ∃ w, (x,w) ∈ feasible b) :
    ∀ b x, ∃ w, (x,w) ∈ feasible b := by
  intro b x
  have hc : IsClosed (Prod.fst '' feasible b) :=
    isClosedMap_fst_of_compactSpace _ (closed b)
  have sub : {z | pointed z ↔ b = true} ⊆ Prod.fst '' feasible b := by
    intro z hz
    obtain ⟨w, hw⟩ := covers b z hz
    exact ⟨(z,w), hw, rfl⟩
  have hx := closure_minimal sub hc (denseSides (b = true) x)
  obtain ⟨⟨u,w⟩, hw, hu⟩ := hx
  change u = x at hu
  subst u
  exact ⟨w, hw⟩

#print axioms bothOutputs
end SharedOrigin
