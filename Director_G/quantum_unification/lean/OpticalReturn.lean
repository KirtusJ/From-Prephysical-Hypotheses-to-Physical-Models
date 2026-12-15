import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace OpticalReturn

theorem symmetrize (n m : ℝ) (hn : 0<n) (hm : 0<m) :
    n/(m*(n+m)^2) + m/(n*(n+m)^2) =
    1/(m*n) - 2/(n+m)^2 := by
  have h : 0 < n+m := by linarith
  field_simp
  ring

theorem parity (e o a b : ℝ) :
    (a+b)^2*e + (a-b)^2*o =
    (e+o)*(a^2+b^2) + 2*a*b*(e-o) := by ring

theorem positive (a b : ℝ) (ha : 0 < a) : 0 < a^2+b^2 := by
  nlinarith [mul_pos ha ha, sq_nonneg b]

theorem rayA : (((1:ℝ)-2/5)*2+(4/7-2/5)*4)/24=11/140 := by norm_num

theorem rayB : (((4:ℝ)/5-1/2)*4+(4/5-4/11)*2)/24=19/220 := by norm_num

theorem logWeight (a b : ℝ) :
    ((-3/4*a)^2+(3/4*b)^2)/8 = (9:ℝ)/128*(a^2+b^2) := by ring

#print axioms symmetrize
#print axioms parity
#print axioms positive
#print axioms rayA
#print axioms rayB
#print axioms logWeight
end OpticalReturn
