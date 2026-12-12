import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
namespace Track14
-- 2 times the compressed first derivative in the real orthonormal doublet basis
-- (2,-1,-1)/sqrt(6), (0,1,-1)/sqrt(2) equals [[x,-y],[-y,-x]].
theorem doublet_square (x y : ℝ) :
    x*x+(-y)*(-y)=x^2+y^2 ∧ x*(-y)+(-y)*(-x)=0 ∧
    (-y)*x+(-x)*(-y)=0 ∧ (-y)*(-y)+(-x)*(-x)=x^2+y^2 := by
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring
-- On resonance the x-generator couples the bright orbital to the dark plane.
-- The bright expectation vanishes and its squared norm is 1/2.
theorem bright_x : (1+(-1/2)+(-1/2))/3 = (0:ℝ) ∧
    (1^2+(-1/2)^2+(-1/2)^2)/3 = (1/2:ℝ) := by norm_num
theorem triple_char (t c : ℝ) (h : c^2=1/2) :
    t*(t*t-c*c)=t*(t^2-1/2) := by rw [←sq,←sq,h]
end Track14
