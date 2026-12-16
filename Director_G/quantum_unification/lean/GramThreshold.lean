import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace GramThreshold

/- The grade-one and grade-two parts of an orthonormal color triple
have lengths (a,b,c) and (x,y,z), respectively, in a basis diagonalizing
the vector projection. This identity needs no division at an axis. -/
theorem comass_identity (a b c x y z : ℝ) :
    4*(a^2+x^2)*(b^2+y^2)*(c^2+z^2)-3*(x*b*c+a*y*c+a*b*z)^2 =
    ((a*y-b*x)^2+(a*b-2*x*y)^2)*(c^2+z^2)+
      3*((x*b+a*y)*z-a*b*c)^2 := by ring

theorem comass (a b c x y z : ℝ)
    (ha : a^2+x^2=1) (hb : b^2+y^2=1) (hc : c^2+z^2=1) :
    3*(x*b*c+a*y*c+a*b*z)^2 ≤ 4 := by
  have h := comass_identity a b c x y z
  rw [ha,hb,hc] at h
  nlinarith [sq_nonneg (a*y-b*x),sq_nonneg (a*b-2*x*y),
    sq_nonneg ((x*b+a*y)*z-a*b*c)]

theorem saturation : (3:ℝ)*48^2 = 4*12^3 := by norm_num

theorem complex_entry (a b c d : ℝ) :
    (a*c+b*d)^2+(a*d-b*c)^2=(a^2+b^2)*(c^2+d^2) := by ring

theorem gram_cross (a b c d e f g h : ℝ) :
    (a*c+b*d)*(e*g+f*h)+(a*d-b*c)*(e*h-f*g) =
    (a*g-b*h)*(e*c-f*d)+(a*h+b*g)*(e*d+f*c) := by ring

theorem threshold_value (k l t s : ℝ) :
    (4*k*t)^2*12 - 2*k*48*t*(4*k*t) + 576*l*(t^2+s^2*(4*k*t)^4)
      - 1152*l*s^2*(4*k*t)^4 =
    576*((l-k^2/3)*t^2-l*s^2*(4*k*t)^4) := by ring

theorem marginal_failure (k t s : ℝ) (hk : 0<k) (ht : 0<t) (hs : 0<s) :
    576*((k^2/3-k^2/3)*t^2-k^2/3*s^2*(4*k*t)^4) < 0 := by
  have h : 0 < k^2/3*s^2*(4*k*t)^4 := by positivity
  linarith

theorem below (k l t : ℝ) (ht : 0<t) (h : l < k^2/3) :
    576*((l-k^2/3)*t^2-l*0^2*(4*k*t)^4) < 0 := by
  have h' := mul_neg_of_neg_of_pos (sub_neg.mpr h) (pow_pos ht 2)
  linarith

#print axioms comass_identity
#print axioms comass
#print axioms saturation
#print axioms complex_entry
#print axioms gram_cross
#print axioms threshold_value
#print axioms marginal_failure
#print axioms below
end GramThreshold
