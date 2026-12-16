import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace LinkMagnetic

/- A charged pair in the constant Cartan magnetic plane. -/

theorem chiral_norm (a b c d : ℝ) :
    a^2+b^2+c^2+d^2-2*(a*d-b*c)=(a-d)^2+(b+c)^2 := by ring

theorem split (m b a : ℝ) :
    ((m+a^2)^2-(2*a^2-b)^2)*(m^2-(b-a^2)^2)
      =(m+b-a^2)^2*(m-b+a^2)*(m-b+3*a^2) := by ring

theorem split_origin (m b : ℝ) :
    (m+b)^2*(m-b)^2=(m^2-b^2)^2 := by ring

theorem jacobian_ray (m b g x h : ℝ) :
    ((m-b)*(x+h)+g^2*(x+h)^3)-((m-b)*x+g^2*x^3) =
    h*(m-b+3*g^2*x^2)+h^2*g^2*(3*x+h) := by ring

theorem zero_family (m b g a : ℝ) (h : b-m=g^2*a^2) :
    (m-b)*a+g^2*a^3=0 ∧ (m-b)*(-a)+g^2*(-a)^3=0 := by
  constructor <;> nlinarith [congrArg (fun z : ℝ => a*z) h]

theorem critical (m b g a : ℝ) (h : m=b) (hg : 0<g) :
    (m-b)*a+g^2*a^3=0 ↔ a=0 := by
  rw [h,sub_self,zero_mul,zero_add]
  simp [hg.ne']

theorem gaussian_real (b x : ℝ) :
    -b*x/2 - (b*x/2-b*x) = 0 := by ring

theorem gaussian_imag (b y : ℝ) :
    b*y/2+(-b*y/2)=0 := by ring

theorem longitudinal (m b k : ℝ) (h : m+k^2<b) :
    k^2+m-b<0 := by linarith

#print axioms chiral_norm
#print axioms split
#print axioms split_origin
#print axioms jacobian_ray
#print axioms zero_family
#print axioms critical
#print axioms gaussian_real
#print axioms gaussian_imag
#print axioms longitudinal
end LinkMagnetic
