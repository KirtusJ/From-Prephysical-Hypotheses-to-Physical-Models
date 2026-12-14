import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A bounded test of a possibly unbounded phase derivative.
The integration-by-parts pairing is an input to the Hilbert step.
All norms below are strong vector norms. -/
namespace GradientWindow
open scoped ComplexInnerProductSpace
variable {H D : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [NormedAddCommGroup D] [InnerProductSpace ℂ D]

theorem dual (x x₀ w r j : H) (v u a b : D)
    (identity : ⟪x,w⟫ = ⟪v,a⟫ + ⟪u,b⟫ + ⟪r,j⟫) :
    ‖⟪x₀,w⟫‖ ≤
      ‖v‖*‖a‖ + ‖u‖*‖b‖ + ‖r‖*‖j‖ + ‖x₀-x‖*‖w‖ := by
  have hx : ⟪x₀,w⟫ = (⟪v,a⟫ + ⟪u,b⟫ + ⟪r,j⟫) + ⟪x₀-x,w⟫ := by
    rw [← identity, inner_sub_left, add_sub_cancel]
  rw [hx]
  apply (norm_add_le _ _).trans
  refine add_le_add ?_ (norm_inner_le_norm _ _)
  apply (norm_add_le _ _).trans
  refine add_le_add ?_ (norm_inner_le_norm _ _)
  exact (norm_add_le _ _).trans (add_le_add (norm_inner_le_norm _ _) (norm_inner_le_norm _ _))

-- The vector w has been normalized on each conditional vacuum slice.
-- No derivative bound on the error vector r is assumed.
theorem test (x x₀ w r j : H) (v u a b : D) {c : ℝ}
    (identity : ⟪x,w⟫ = ⟪v,a⟫ + ⟪u,b⟫ + ⟪r,j⟫)
    (center : ‖⟪x₀,w⟫‖ = ‖x₀‖^2) (ha : ‖a‖ ≤ c) (hb : ‖b‖ ≤ c) :
    ‖x₀‖^2 ≤ (‖v‖+‖u‖)*c + ‖r‖*‖j‖ + ‖x₀-x‖*‖w‖ := by
  rw [← center, add_mul]
  exact (dual x x₀ w r j v u a b identity).trans
    (add_le_add (add_le_add (add_le_add
      (mul_le_mul_of_nonneg_left ha (norm_nonneg v))
      (mul_le_mul_of_nonneg_left hb (norm_nonneg u))) le_rfl) le_rfl)

theorem split {a b x : ℝ} (h : x ≤ a+b) (hx : 0 ≤ x) :
    x^2/4 ≤ max (a^2) (b^2) := by
  have hs := pow_le_pow_left₀ hx h 2
  nlinarith [sq_nonneg (a-b), le_max_left (a^2) (b^2), le_max_right (a^2) (b^2)]

-- Gaussian gradient weighted by one half in the energy.
theorem equality (d v x : ℝ) :
    (((d+v*x/2)^2/2)+((d-v*x/2)^2/2))/2 =
       d^2/2+v^2*x^2/8 := by ring

theorem frontier (p a b : ℝ) :
    p*a^2+(1-p)*b^2 =
    p*(1-p)*(a+b)^2 + (p*a-(1-p)*b)^2 := by ring

theorem lowerLine (p a b x : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1)
    (hx : 0 ≤ x) (h : x ≤ a+b) :
    p*(1-p)*x^2 ≤ p*a^2+(1-p)*b^2 := by
  rw [frontier]
  exact (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx h 2)
    (mul_nonneg hp (sub_nonneg.mpr hp'))).trans (le_add_of_nonneg_right (sq_nonneg _))

#print axioms dual
#print axioms test
#print axioms split
#print axioms equality
#print axioms frontier
#print axioms lowerLine
end GradientWindow
