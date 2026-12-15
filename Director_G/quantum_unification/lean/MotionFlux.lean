import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace MotionFlux

/- Local algebra in the moving-boundary conservation laws.
   q is R times the squared radial derivative divided by two. -/
def energy (q v : ℝ) := q * (1+v^2)
def flux (q v : ℝ) := -2*q*v

theorem pressure (q v : ℝ) : energy q v + v*flux q v = q*(1-v^2) := by
  unfold energy flux
  ring

theorem work (q v : ℝ) : flux q v + v*energy q v = -v*q*(1-v^2) := by
  unfold energy flux
  ring

theorem balance (q v f k : ℝ) :
    f*flux q v + k*energy q v + v*(f*energy q v+k*flux q v) =
      (k-v*f)*q*(1-v^2) := by
  unfold flux energy
  ring

theorem tangent (q v f : ℝ) :
    f*flux q v + v*f*energy q v + v*(f*energy q v+v*f*flux q v) = 0 := by
  rw [balance q v f (v*f)]
  ring

theorem geometry (a b r u v da db : ℝ) :
    v*u+(b-r)*da-u*v+(r-a)*db=(b-r)*da+(r-a)*db := by ring

theorem lower {x y h j : ℝ} (hxy : |x| ≤ y) (hj : |j| ≤ h) :
    -(y*h) ≤ x*j ∧ x*j ≤ y*h := by
  apply abs_le.mp
  rw [abs_mul]
  exact mul_le_mul hxy hj (abs_nonneg _) ((abs_nonneg _).trans hxy)

theorem measure {b f g k j : ℝ} (h : f ≤ b+g) (h1 : 0 ≤ k)
    (h2 : g*k ≤ j) : f*k ≤ b*k+j := by
  nlinarith [mul_le_mul_of_nonneg_right h h1]

#print axioms pressure
#print axioms work
#print axioms balance
#print axioms tangent
#print axioms geometry
#print axioms lower
#print axioms measure
end MotionFlux
