import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

/- Coefficient arithmetic for the recoil law. The continuum
concentration estimates are separate from this calculation. -/
namespace SoftGram
noncomputable section

-- Covariance A on each real component, cross covariance B.
-- The first two diagonal terms have all three Wick pairings.
theorem cross (A B : ℝ) :
    (A*A+2*B*B)+(A*A+2*B*B)+B*B+B*B=2*A^2+6*B^2 := by ring

theorem generating (A z x : ℝ) :
    (2*A^2+6*(A*z)^2)*x^2 =
      8*A^2*(x^2/4+3*x^2*z^2/4) := by ring

theorem surplus (A z : ℝ) (hz : 0 ≤ z) (hu : z ≤ 1) :
    2*A^2 ≤ 2*A^2+6*(A*z)^2 ∧ 2*A^2+6*(A*z)^2 ≤ 8*A^2 := by
  have hv : z^2 ≤ 1 := by nlinarith
  constructor
  · nlinarith [sq_nonneg (A*z)]
  · nlinarith [mul_le_mul_of_nonneg_left hv (sq_nonneg A)]

-- Wick contraction for covariance of the spatial fourth powers
-- of two real components. The centered second- and fourth-order
-- terms are orthogonal.
theorem variance (A r : ℝ) :
    (8*A)^2*(4*r^2)+(24+24+4*4)*r^4 =
    256*A^2*r^2+64*r^4 := by ring

theorem varianceBound (A r : ℝ) (h : r^2 ≤ A^2) :
    256*A^2*r^2+64*r^4 ≤ 320*A^2*r^2 := by
  nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg r)]

-- Contributions of the differentiated legs for three possible
-- hard creation and annihilation directions.
theorem same (n m : ℝ) (hn : 0 ≤ n) (hm : 0 ≤ m) :
    |n| * |m| -n*m=0 := by simp [abs_of_nonneg hn,abs_of_nonneg hm]

theorem opposite (n m : ℝ) (hn : 0 ≤ n) (hm : 0 ≤ m) :
    |n| * |-m| -n*(-m)=2*n*m := by
  rw [abs_neg,abs_of_nonneg hn,abs_of_nonneg hm]
  ring

theorem angular (n m i j : ℝ) :
    ((|m| -|i|)*(|n| -|j|)-(m-i)*(n-j)) +
    ((|m| -|j|)*(|n| -|i|)-(m-j)*(n-i)) =
    2*(|m| * |n| -m*n)+2*(|i| * |j| -i*j)-
    ((|m| * |i| -m*i)+(|m| * |j| -m*j)+(|n| * |i| -n*i)+(|n| * |j| -n*j)) := by ring

theorem coefficient (κ c : ℝ) (hκ : κ ≠ 0) (hc : c ≠ 0) :
    128*(1/(6*κ*c))^2/4 = 8/(9*κ^2*c^2) := by
  field_simp
  ring

#print axioms cross
#print axioms generating
#print axioms surplus
#print axioms variance
#print axioms varianceBound
#print axioms same
#print axioms opposite
#print axioms angular
#print axioms coefficient
end
end SoftGram
