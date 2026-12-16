import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace FamilySlope

/- Four dual Kähler coordinates built by reflection in the diagonal. -/
theorem dual (a b c d : ℝ) (s : ℝ) (hs : s=a+b+c+d) :
    4*((s/2-b)*(s/2-c)+(s/2-b)*(s/2-d)+(s/2-c)*(s/2-d)) =
      s^2-2*(a^2+b^2+c^2+d^2)+4*a^2 := by
  subst s
  ring

theorem visible (x : ℝ) :
    -3*(4-x)-(-12)+2*(-8-x) = -16+x ∧
    (4-x)+(-12) = -8-x ∧
    (4-x)-(-12)-(-8-x) = 24 ∧
    (4-x)+(-12)-(-8-x) = 0 := by
  refine ⟨?_,?_,?_,?_⟩ <;> ring

theorem hidden (x : ℝ) :
    -2*(-12)+(-8-x) = 16-x ∧
    -2*(-24)+(-16-x) = 32-x ∧
    2*(-24)-2*(-16-x)= -16+2*x := by
  refine ⟨?_,?_,?_⟩ <;> ring

theorem disjoint (x : ℝ) (hB : -8-x< -12) (hL : -8+2*x<0) : False := by
  linarith

theorem point (x : ℝ) (hx : 0<x) (hu : x<4) :
    0<x ∧ 0<32-x ∧ 0<16-2*x ∧ -8-x> -12 ∧ -8+2*x<0 ∧ -16+2*x<0 := by
  refine ⟨hx,?_,?_,?_,?_,?_⟩ <;> linarith

theorem sign_control (x : ℝ) : 0 < ((4-x)-(-12)-(-8-x)) := by linarith

#print axioms dual
#print axioms visible
#print axioms hidden
#print axioms disjoint
#print axioms point
#print axioms sign_control
end FamilySlope
