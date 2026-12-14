import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- Finite tag obstruction, with a spectral lower bound as an explicit
hypothesis. No independence or orthogonality is assumed for the tags.
Use the projected output vectors directly, without normalizing. -/
namespace TagLower
open scoped ComplexInnerProductSpace
open Finset
variable {ι H : Type*} [Fintype ι] [NormedAddCommGroup H]
  [InnerProductSpace ℂ H] [Module.Finite ℂ H]

theorem row (r c : ι → ℂ) :
    ‖∑ i, c i * r i‖ ^ 2 ≤ (∑ i, ‖c i‖^2) * ∑ i, ‖r i‖^2 := by
  calc
    _ ≤ (∑ i, ‖c i * r i‖)^2 :=
      pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le _ _) _
    _ = (∑ i, ‖c i‖*‖r i‖)^2 := by simp only [norm_mul]
    _ ≤ _ := sum_mul_sq_le_sq_mul_sq _ _ _

theorem frobenius (T : ι → ι → ℂ) (e : ι → H) (r : ℝ)
    (size : Module.finrank ℂ H < Fintype.card ι)
    (spec : ∀ c : ι → ℂ, r^2 * (∑ i, ‖c i‖^2) ≤ ∑ i, ‖∑ j, c j * T i j‖^2) :
    r^2 ≤ ∑ i, ∑ j, ‖T i j - ⟪e i,e j⟫‖^2 := by
  have dep : ¬ LinearIndependent ℂ e := fun h => (not_le_of_gt size) h.fintype_card_le_finrank
  obtain ⟨c,hc,i0,hi⟩ := Fintype.not_linearIndependent_iff.mp dep
  have cp : 0 < ∑ i, ‖c i‖^2 :=
    sum_pos' (fun i _ => sq_nonneg _) ⟨i0,mem_univ _,pow_pos (norm_pos_iff.mpr hi) _⟩
  have rel (i : ι) : ∑ j, c j * ⟪e i,e j⟫ = 0 := by
    have eq : ⟪e i, ∑ j, c j • e j⟫ = 0 := by rw [hc,inner_zero_right]
    simpa only [inner_sum,inner_smul_right] using eq
  apply le_of_mul_le_mul_right _ cp
  apply (spec c).trans
  rw [mul_comm _ (∑ i, ‖c i‖^2), mul_sum]
  apply sum_le_sum
  intro i _
  have h := row (fun j => T i j - ⟪e i,e j⟫) c
  simpa only [mul_sub,sum_sub_distrib,rel,sub_zero] using h

theorem obstruction (T : ι → ι → ℂ) (e : ι → H) (r C : ℝ) (a : ι → ℝ)
    (size : Module.finrank ℂ H < Fintype.card ι)
    (spec : ∀ c : ι → ℂ, r^2 * (∑ i, ‖c i‖^2) ≤ ∑ i, ‖∑ j, c j * T i j‖^2)
    (er : ∀ i j, ‖T i j - ⟪e i,e j⟫‖ ≤ C * (a i + a j)) :
    r^2 ≤ 4 * C^2 * Fintype.card ι * ∑ i, (a i)^2 := by
  calc
    _ ≤ _ := frobenius T e r size spec
    _ ≤ ∑ i, ∑ j, 2*C^2*((a i)^2+(a j)^2) := by
      apply sum_le_sum
      intro i _
      apply sum_le_sum
      intro j _
      apply (pow_le_pow_left₀ (norm_nonneg _) (er i j) 2).trans
      nlinarith only [sq_nonneg (C * (a i - a j))]
    _ = _ := by
      simp only [← mul_sum,sum_add_distrib,sum_const,card_univ,nsmul_eq_mul]
      ring

#print axioms row
#print axioms frobenius
#print axioms obstruction
end TagLower
