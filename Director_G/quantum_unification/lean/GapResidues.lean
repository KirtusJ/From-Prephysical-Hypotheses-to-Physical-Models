import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace GapResidues

/- C and S stand for cos(Rx), sin(Rx). H,J use the same convention
as in the quadrature proof. -/
def H (r a x c s : ℝ) := (x^2-a)*s+r*a*x*c
def J (r a x c s : ℝ) := (x^2-a)*c-r*a*x*s
def Hp (r a x c s : ℝ) := 2*x*s+r*(x^2-a)*c+r*a*c-r^2*a*x*s
def Jp (r a x c s : ℝ) := 2*x*c-r*(x^2-a)*s-r*a*s-r^2*a*x*c

theorem phase (r a x c s : ℝ) (u : c^2+s^2=1) :
    J r a x c s*Hp r a x c s-H r a x c s*Jp r a x c s =
      r*x^2*(x^2+a*(r^2*a-3)) := by
  unfold J H Jp Hp
  linear_combination (r*x^2*(x^2+a*(r^2*a-3)))*u

theorem modulus (r a x c s : ℝ) (u : c^2+s^2=1) :
    (J r a x c s)^2+(H r a x c s)^2 = (x^2-a)^2+(r*a*x)^2 := by
  unfold J H
  linear_combination ((x^2-a)^2+(r*a*x)^2)*u

theorem realNode (r a x c s : ℝ) (hr : 0<r) (ha : 0<a)
    (hg : 3 ≤ r^2*a) (hx : x ≠ 0) (u : c^2+s^2=1) (v : H r a x c s=0) :
    0 < J r a x c s * Hp r a x c s := by
  have z := phase r a x c s u
  rw [v, zero_mul, sub_zero] at z
  rw [z]
  have h := sq_pos_of_ne_zero hx
  exact mul_pos (mul_pos hr h)
    (add_pos_of_pos_of_nonneg h (mul_nonneg ha.le (sub_nonneg.mpr hg)))

theorem splitSquare (r a x c s : ℝ) (u : c^2+s^2=1) :
    2*(H r a x c s)^2 = (x^2-a)^2+(r*a*x)^2 +
      ((r*a*x)^2-(x^2-a)^2)*(c^2-s^2)+2*r*a*x*(x^2-a)*(2*c*s) := by
  unfold H
  linear_combination ((x^2-a)^2+(r*a*x)^2)*u

theorem num (a r q t : ℝ) :
    ((q^2+a)^2-(r*a*q)^2)-t^2*(q^2+a+r*a*q)^2 =
    (q^2+a+r*a*q)*((q^2+a)*(1-t^2)-r*a*q*(1+t^2)) := by ring

theorem denominator (a r t m s c U V d : ℝ)
    (i : a*U=1) (j : r*t*c=(1+t^2*V)*s) (k : U-V=(t^2-m^2)*d) :
    (t^2+a)*s-r*a*t*c=a*t^2*s*(t^2-m^2)*d := by
  rw [show r*a*t*c=a*(r*t*c) by ring,j,
      show a*t^2*s*(t^2-m^2)*d=a*t^2*s*((t^2-m^2)*d) by ring,← k]
  linear_combination -t^2*s*i

theorem simplifyWeight (p a t v c d E : ℝ) (hp : p≠0) (ha : a≠0)
    (ht : t≠0) (hc : c≠0) (hd : d≠0) :
    (p*a*c*E*v*d/t)/(8*p^2*(a*c*d)^2) = E*v/(8*p*t*a*c*d) := by
  field_simp
  ring

theorem interpolation (a j b s : ℝ) (ha : a ≠ 0) (hj : j ≠ 0) :
    ((1+s^2/a^2)/j - 1/j)*j*a^2*b = s^2*b := by
  field_simp
  ring

#print axioms phase
#print axioms modulus
#print axioms realNode
#print axioms splitSquare
#print axioms num
#print axioms denominator
#print axioms simplifyWeight
#print axioms interpolation
end GapResidues
