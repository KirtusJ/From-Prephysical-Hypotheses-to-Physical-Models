import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Bound a spectral tail by testing a first derivative against a
smooth vector.  The derivative of the high part need not exist.
The application also uses a low-vacuum projection on the input. -/
namespace SpectralTest
open scoped ComplexInnerProductSpace
variable {H F : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F]

theorem tail (x x₀ a : H) (v y : F)
    (low : ⟪a,x₀⟫ = ⟪v,y⟫) :
    ‖⟪a,x⟫‖ ≤ ‖v‖*‖y‖ + ‖a‖*‖x-x₀‖ := by
  have h : ⟪a,x⟫ = ⟪v,y⟫ + ⟪a,x-x₀⟫ := by
    rw [← low, inner_sub_right, add_sub_cancel]
  rw [h]
  exact (norm_add_le _ _).trans (add_le_add (norm_inner_le_norm _ _)
    (norm_inner_le_norm _ _))

theorem radial (x x₀ a : H) (v y : F) {c r M : ℝ} (hr : 0 < r)
    (low : ⟪a,x₀⟫ = ⟪v,y⟫) (large : c*r ≤ ‖⟪a,x⟫‖)
    (small : ‖v‖*‖y‖ ≤ c*r/2) (test : ‖a‖ ≤ M*r) :
    c ≤ 2*M*‖x-x₀‖ := by
  have h := large.trans (tail x x₀ a v y low)
  have h₂ := mul_le_mul_of_nonneg_right test (norm_nonneg (x-x₀))
  apply le_of_mul_le_mul_right _ hr
  nlinarith

-- A uniform bound for the projection error after application of
-- the adjoint.  Norms enter before any conversion to probabilities.
theorem vacuum (x x₀ v a b : H) (y z : F)
    (zero : ⟪v,x₀⟫ = 0) (adj : ⟪z,y⟫ = ⟪v+a+b,x⟫) :
    ‖⟪a,x₀⟫‖ ≤ ‖z‖*‖y‖ + ‖v+a+b‖*‖x-x₀‖ + ‖b‖*‖x₀‖ := by
  have h : ⟪a,x₀⟫ = (⟪z,y⟫ - ⟪v+a+b,x-x₀⟫) - ⟪b,x₀⟫ := by
    rw [adj, inner_sub_right, sub_sub_cancel, inner_add_left, inner_add_left,
      zero, zero_add, add_sub_cancel_right]
  rw [h]
  apply (norm_sub_le _ _).trans
  refine add_le_add ?_ (norm_inner_le_norm _ _)
  exact (norm_sub_le _ _).trans (add_le_add (norm_inner_le_norm _ _)
    (norm_inner_le_norm _ _))

#print axioms tail
#print axioms radial
#print axioms vacuum
end SpectralTest
