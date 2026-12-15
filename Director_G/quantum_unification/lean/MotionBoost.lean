import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv

namespace MotionBoost

/- The two coordinates of the timelike difference and its discriminant. -/
open Real

theorem timecomp (u v : ℝ) :
    cosh u*cosh v - sinh u*sinh v = cosh (u-v) :=
  (cosh_sub u v).symm

theorem timejump {A B u v l : ℝ}
    (h : A*cosh u-B*cosh v=l) (g : A*sinh u=B*sinh v) :
    A-B*cosh (v-u)=l*cosh u := by
  rw [cosh_sub]
  linear_combination (cosh u)*h - (sinh u)*g - A*(cosh_sq_sub_sinh_sq u)

theorem spacejump {A B u v l : ℝ}
    (h : A*cosh u-B*cosh v=l) (g : A*sinh u=B*sinh v) :
    B*sinh (v-u)=l*sinh u := by
  rw [sinh_sub]
  linear_combination (sinh u)*h - (cosh u)*g

theorem norm (a b u v : ℝ) :
    (a*cosh u+b*cosh v)^2 - (a*sinh u+b*sinh v)^2 - (a+b)^2 =
      2*a*b*(cosh (u-v)-1) := by
  rw [cosh_sub]
  linear_combination a^2*(cosh_sq_sub_sinh_sq u) + b^2*(cosh_sq_sub_sinh_sq v)

theorem transverse {a b u v : ℝ} (ha : 0 < a) (hb : 0 < b) (h : u ≠ v) :
    0 < (a*cosh u+b*cosh v)^2 - (a*sinh u+b*sinh v)^2 - (a+b)^2 := by
  rw [norm]
  exact mul_pos (mul_pos (mul_pos (by norm_num) ha) hb)
    (sub_pos.mpr (one_lt_cosh.mpr (sub_ne_zero.mpr h)))

#print axioms timecomp
#print axioms timejump
#print axioms spacejump
#print axioms norm
#print axioms transverse
end MotionBoost
