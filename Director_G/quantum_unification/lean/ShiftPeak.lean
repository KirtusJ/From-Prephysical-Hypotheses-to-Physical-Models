import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith

/- From one change of sign and likelihood ratio order to a global
maximizer. d is the derivative of a weight. left and right translate
a density. Differentiation under the integral is a separate hypothesis. -/
namespace ShiftPeak
open MeasureTheory
noncomputable section
variable {μ : Measure ℝ} {f d : ℝ → ℝ}

theorem tilt {c : ℝ} (signL : ∀ x ≤ c, 0 ≤ d x)
    (signR : ∀ x ≥ c, d x ≤ 0) {k : ℝ → ℝ} (mono : Monotone k)
    (base : Integrable (fun y => f y * d y) μ)
    (int : Integrable (fun y => k y * (f y * d y)) μ)
    (zero : (∫ y, f y * d y ∂μ) = 0) (pos : ∀ y, 0 ≤ f y) :
    (∫ y, k y * (f y * d y) ∂μ) ≤ 0 := by
  calc
    _ ≤ ∫ y, k c * (f y * d y) ∂μ := by
      apply integral_mono int (base.const_mul (k c))
      intro x
      rcases le_total x c with h|h
      · exact mul_le_mul_of_nonneg_right (mono h) (mul_nonneg (pos x) (signL x h))
      · exact mul_le_mul_of_nonpos_right (mono h) (mul_nonpos_of_nonneg_of_nonpos (pos x) (signR x h))
    _ = 0 := by rw [integral_const_mul,zero,mul_zero]

theorem other {c : ℝ} (signL : ∀ x ≤ c, 0 ≤ d x)
    (signR : ∀ x ≥ c, d x ≤ 0) {k : ℝ → ℝ} (mono : Antitone k)
    (base : Integrable (fun y => f y * d y) μ)
    (int : Integrable (fun y => k y * (f y * d y)) μ)
    (zero : (∫ y, f y * d y ∂μ) = 0) (pos : ∀ y, 0 ≤ f y) :
    0 ≤ ∫ y, k y * (f y * d y) ∂μ := by
  calc
    0 = ∫ y, k c * (f y * d y) ∂μ := by rw [integral_const_mul,zero,mul_zero]
    _ ≤ _ := by
      apply integral_mono (base.const_mul (k c)) int
      intro x
      rcases le_total x c with h|h
      · exact mul_le_mul_of_nonneg_right (mono h) (mul_nonneg (pos x) (signL x h))
      · exact mul_le_mul_of_nonpos_right (mono h) (mul_nonpos_of_nonneg_of_nonpos (pos x) (signR x h))

theorem maximum {F : ℝ → ℝ} {c : ℝ} (signL : ∀ x ≤ c, 0 ≤ d x)
    (signR : ∀ x ≥ c, d x ≤ 0) (k : ℝ → ℝ → ℝ)
    (right : ∀ t ≥ 0, Monotone (k t)) (left : ∀ t ≤ 0, Antitone (k t))
    (base : Integrable (fun y => f y * d y) μ)
    (int : ∀ t, Integrable (fun y => k t y * (f y * d y)) μ)
    (zero : (∫ y, f y * d y ∂μ) = 0) (pos : ∀ y, 0 ≤ f y)
    (diff : ∀ t, HasDerivAt F (∫ y, k t y * (f y * d y) ∂μ) t)
    (a : ℝ) : F a ≤ F 0 := by
  let J : ℝ → ℝ := fun t => ∫ y, k t y * (f y * d y) ∂μ
  have cont : Continuous F := continuous_iff_continuousAt.mpr fun t => (diff t).continuousAt
  rcases le_total a 0 with h|h
  · have m : MonotoneOn F (Set.Iic 0) :=
      monotoneOn_of_hasDerivWithinAt_nonneg (f' := J) (convex_Iic 0) cont.continuousOn
        (fun t _ => (diff t).hasDerivWithinAt)
        (fun t ht => other signL signR (left t (Set.mem_Iic.mp (interior_subset ht))) base (int t) zero pos)
    exact m (Set.mem_Iic.mpr h) (Set.mem_Iic.mpr le_rfl) h
  · have m : AntitoneOn F (Set.Ici 0) :=
      antitoneOn_of_hasDerivWithinAt_nonpos (f' := J) (convex_Ici 0) cont.continuousOn
        (fun t _ => (diff t).hasDerivWithinAt)
        (fun t ht => tilt signL signR (right t (Set.mem_Ici.mp (interior_subset ht))) base (int t) zero pos)
    exact m (Set.mem_Ici.mpr le_rfl) (Set.mem_Ici.mpr h) h

#print axioms tilt
#print axioms other
#print axioms maximum
end
end ShiftPeak
