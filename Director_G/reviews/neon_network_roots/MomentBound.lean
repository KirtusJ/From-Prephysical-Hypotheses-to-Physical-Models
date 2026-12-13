import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! The algebraic certificate step. The physical word identities and Gram
positivity are proved in the companion note. Python collects the 238-word
integer factor; its two resulting integer bounds are the hypotheses below. -/

namespace RenouMomentBound

open Finset

theorem certificate {ι : Type*} (terms : Finset ι) (coeff moment : ι → ℝ)
    (score gram offset error scale : ℝ)
    (positiveScale : 0 < scale) (positiveGram : 0 ≤ gram)
    (bounded : ∀ i ∈ terms, |moment i| ≤ 1)
    (expansion : scale * score + gram = offset + ∑ i ∈ terms, coeff i * moment i)
    (residual : ∑ i ∈ terms, |coeff i| ≤ error) :
    score ≤ (offset + error) / scale := by
  have h : ∑ i ∈ terms, coeff i * moment i ≤ ∑ i ∈ terms, |coeff i| := by
    apply sum_le_sum
    intro i hi
    calc
      coeff i * moment i ≤ |coeff i * moment i| := le_abs_self _
      _ = |coeff i| * |moment i| := abs_mul _ _
      _ ≤ |coeff i| * 1 := mul_le_mul_of_nonneg_left (bounded i hi) (abs_nonneg _)
      _ = |coeff i| := mul_one _
  apply (le_div_iff₀ positiveScale).2
  linarith

theorem numeric :
    ((7698408300321 + 3228379024 : ℚ) / 10^12 = 1540327335869 / 200000000000)
    ∧ ((1540327335869 : ℚ) / 200000000000 < 8) := by
  norm_num

-- A sign character on the Alice words depends only on the three parities.
def character (p q r b₁ b₂ : Bool) : Bool :=
  xor (xor (p && b₂) (q && b₁)) (r && !(xor b₁ b₂))

theorem constant_character (p q r : Bool) :
    ((∀ b₁ b₂, character p q r b₁ b₂ = character p q r false false)
      ↔ p = q ∧ q = r) := by
  cases p <;> cases q <;> cases r <;> decide

end RenouMomentBound

namespace SourceRepetition

-- Five spin-1/2 factors have 1/2 ≤ j ≤ 5/2 and |m| ≤ j.
-- These two pair averages are evaluated on the same spin sector.
theorem five_launch_sector (j m L G : ℝ)
    (jmin : 1 / 2 ≤ j) (jmax : j ≤ 5 / 2) (mag : m ^ 2 ≤ j ^ 2)
    (single : L = 1 / 2 + (m ^ 2 - 5 / 4) / 10)
    (double : G - L = (j * (j + 1) - m ^ 2 - 5 / 2) / 10) :
    0 ≤ 3 * G - 4 * L + 1 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr jmin) (sub_nonneg.mpr jmax)]

end SourceRepetition
