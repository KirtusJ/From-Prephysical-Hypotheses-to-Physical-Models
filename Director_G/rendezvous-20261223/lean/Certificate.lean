import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- Scalar certificate for the rational test in Example.md.
   The Gram interpretation, Pauli generator and Cholesky factorization
   are separate mathematical steps outside this file. -/
namespace Relaxation.Example

noncomputable def g : ℝ := -840/1679
noncomputable def h : ℝ := -2800/12799
noncomputable def k : ℝ := 168/2479

noncomputable def radius2 (x y z : ℝ) : ℝ :=
  x^2 + y^2 + z^2 + 2 * (g*x*y + h*x*z + k*y*z)

noncomputable def squared (s z : ℝ) : ℝ :=
  radius2 ((2 - 900*s)*z^3 / 2400)
          ((48 - 9303/4*s)*z^4 / 2400)
          ((1152 + 81/2*s)*z^6 / 2400)

noncomputable def det (a b c u v w : ℝ) : ℝ :=
  a*b*c + 2*u*v*w - a*w^2 - b*v^2 - c*u^2

theorem leading_minors :
    0 < 1 - g^2 ∧ 0 < det 1 1 1 g h k ∧
    0 < 35 - (6*g)^2 ∧ 0 < det 7 5 1 (6*g) (4*h) (3*k) := by
  norm_num [det, g, h, k]

theorem initial :
    0 < squared (-1) 1 ∧ squared (-1) 1 < squared 1 1 ∧ squared 1 1 < 95/100 := by
  norm_num [squared, radius2, g, h, k]

theorem factor (z : ℝ) :
    (squared 1 z - squared (-1) z)/4 =
    z^6 * (6*z+15)*(6*z-1)*(6*z-2)*(6*z-3)*(6*z-4)*(6*z-5)/2400^2 := by
  unfold squared radius2 g h k
  ring

theorem six_orders :
    squared (-1) (11/12) < squared 1 (11/12) ∧
    squared 1 (9/12) < squared (-1) (9/12) ∧
    squared (-1) (7/12) < squared 1 (7/12) ∧
    squared 1 (5/12) < squared (-1) (5/12) ∧
    squared (-1) (3/12) < squared 1 (3/12) ∧
    squared 1 (1/12) < squared (-1) (1/12) := by
  norm_num [squared, radius2, g, h, k]

#print axioms leading_minors
#print axioms initial
#print axioms factor
#print axioms six_orders

end Relaxation.Example
