import Mathlib.Tactic.Ring

/- Exponents of the extra sign when primitive-cell flux gains 2π.
   The constant tick sign and the site parity give exponent 1+h+k.
   Equality up to an even integer suffices. -/
theorem triangular_flux_shift (x h k : ℤ)
    (rail : (h = 1 ∧ k = 0) ∨ (h = 0 ∧ k = 1) ∨ (h = -1 ∧ k = -1)) :
    ∃ n : ℤ, (2*x+h)*k = 1+h+k+2*n := by
  rcases rail with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact ⟨-1, by ring⟩
  · exact ⟨x-1, by ring⟩
  · exact ⟨1-x, by ring⟩
#print axioms triangular_flux_shift
