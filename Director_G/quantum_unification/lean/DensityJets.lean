import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/- Diagonal coefficients in the mass moment calculation.
The assumptions on the series are derived from the scalar equation in the text. -/
namespace DensityJets

noncomputable def c : ℕ → ℝ
  | 0 => 0
  | 1 => 1/4
  | k+2 => c (k+1)/(4*((k:ℝ)+1)*((k:ℝ)+2))

theorem consecutive (k : ℕ) :
    4*((k:ℝ)+1)*((k:ℝ)+2)*c (k+2) = c (k+1) := by
  rw [c]
  exact mul_div_cancel₀ _ (by positivity)

theorem positive (k : ℕ) : 0 < c (k+1) := by
  induction k with
  | zero => norm_num [c]
  | succ k ih =>
    rw [c]
    exact div_pos ih (by positivity)

theorem first : c 1 = 1/4 ∧ c 2 = 1/32 ∧ c 3 = 1/768 := by
  norm_num [c]

theorem pivots :
    8*(-2*c 1) = -4 ∧ 8*(-2*c 2) = -1/2 ∧
    8*(-4*c 3+2*c 1*c 2) = 1/12 := by
  norm_num [c]

/-- At total degree 4+k the log squared coefficient is a
strictly positive finite convolution. -/
theorem later (k : ℕ) :
    0 < 8 * ∑ i ∈ Finset.range (k+1),
      ((i:ℝ)+1)*c (i+2)*(((k-i:ℕ):ℝ)+1)*c (k-i+2) := by
  apply mul_pos (by norm_num)
  apply Finset.sum_pos
  · intro i _
    have h₁ := positive (i+1)
    have h₂ := positive (k-i+1)
    exact mul_pos (mul_pos (mul_pos (by positivity) h₁) (by positivity)) h₂
  exact ⟨0,Finset.mem_range.mpr (by omega)⟩

/-- For the scalar channel the logarithm at degree two cancels.
u,v refer to the derivative and second derivative of the profile. -/
theorem scalarCancel (a : ℝ) :
    8*(2*(-1)*a+2*a) = 0 := by ring

theorem angular :
    8*((c 1)^2+4*c 2)=3/2 := by norm_num [c]

/-- Use r=1,3,5, after averaging the two orientations at each tilt.
The surviving quadratic coefficient is multiplied by eight. -/
theorem difference (a b m : ℝ) :
    (a+b*5+3/2*m*5^2)-2*(a+b*3+3/2*m*3^2)+(a+b+3/2*m) = 12*m := by ring

theorem scalarThird :
    48*c 3 + 8*c 1*c 2 - 8*c 2 + c 1 = 1/8 := by norm_num [c]

#print axioms consecutive
#print axioms positive
#print axioms first
#print axioms pivots
#print axioms later
#print axioms scalarCancel
#print axioms angular
#print axioms difference
#print axioms scalarThird
end DensityJets
