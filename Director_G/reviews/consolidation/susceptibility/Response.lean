import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace Response
noncomputable def A (a : ℝ) := (1-a)*(4-a)/((2-a)*(8-a))
noncomputable def B (a : ℝ) := 1/(3*(2-a))
noncomputable def C (a : ℝ) := 14/(3*(8-a))
noncomputable def readout (a s : ℝ) := A a/(a-s) + B a/(2-s) + C a/(8-s)

theorem identical_probes (a : ℝ) (h : 0 < a) (ha : a < 1) :
    A a + B a + C a = 1 ∧ readout a 1 = 0 ∧ readout a 4 = 0 ∧
    readout a 0 = 1/(4*a) := by
  have d₁ : 2-a ≠ 0 := by linarith
  have d₂ : 8-a ≠ 0 := by linarith
  have d₃ : a-1 ≠ 0 := by linarith
  have d₄ : a-4 ≠ 0 := by linarith
  have d₅ : a ≠ 0 := ne_of_gt h
  unfold readout A B C
  refine ⟨?_, ?_, ?_, ?_⟩ <;> field_simp <;> ring
#print axioms identical_probes
end Response
