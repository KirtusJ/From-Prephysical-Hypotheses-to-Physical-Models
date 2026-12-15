import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/- Two null directions n and m in a fixed orthonormal frame,
x and y their first spatial components, z their spatial dot product. -/
namespace DensityRoute

def middle (a b x y z : ℝ) :=
    1+a^2+b^2-2*a*x-2*b*y+2*a*b*z-(a+b)^2

theorem identity (a b x y z : ℝ) :
    middle a b x y z = 1-2*a*x-2*b*(y+a*(1-z)) := by
  unfold middle
  ring

theorem solve (a x y z : ℝ) (h : y+a*(1-z) ≠ 0) :
    middle a ((1-2*a*x)/(2*(y+a*(1-z)))) x y z = 0 := by
  rw [identity]
  field_simp
  ring

theorem straight :
    middle (1/4) (1/4) 1 1 1 = 0 ∧
    (1:ℝ)-2*(1/4) > 0 ∧ (2:ℝ)*(1+1/4*(1-1)) ≠ 0 := by
  norm_num [middle]

theorem transverse (a b x y z h : ℝ) :
    middle (a+h) b x y z - middle a b x y z = -2*h*(x+b*(1-z)) ∧
    middle a (b+h) x y z - middle a b x y z = -2*h*(y+a*(1-z)) := by
  unfold middle; constructor <;> ring

theorem separate (a h : ℝ) (hp : 0 < h) (hh : h<a) :
    0 < a^2-(a-h)^2 := by nlinarith

theorem detector (a b z : ℝ) :
    a*b+(-a*b+a*b*z)/2 = a*b*(1+z)/2 := by ring

theorem zeroFactor (a b z : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) :
    a*b+(-a*b+a*b*z)/2 = 0 ↔ z = -1 := by
  rw [detector]
  constructor
  · intro h
    have g : a*b*(1+z)=0 := by linarith
    have t := (mul_eq_zero.mp g).resolve_left (mul_ne_zero ha hb)
    linarith
  intro h
  rw [h]; ring

theorem legAssignments (g h k j : ℝ) :
    (2*g)*(2*h)*(2*k)*(2*j)=16*(g*h*k*j) := by ring

#print axioms identity
#print axioms solve
#print axioms straight
#print axioms transverse
#print axioms separate
#print axioms detector
#print axioms zeroFactor
#print axioms legAssignments
end DensityRoute
