import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace AssessmentHierarchy

theorem common_pair (u v p : ℝ) :
    218*(23/6*u + 3*v - p) - 115*(109/15*u + 6*v + 2/5*p) =
    -36*v - 264*p := by ring

theorem hierarchy_lower (x y u v z a b c r h : ℝ)
    (hx : x = 109/15*u + 6*v - 2/5*z + a - b)
    (hy : y = 23/6*u + 3*v + z + b - c)
    (hh : z+v ≤ 3*h) (ha : -r ≤ a) (hb : b ≤ r) (hc : -r ≤ c) :
    32*y - 10*x - 50*u ≤ 108*h + 84*r := by linarith

theorem optimal_direction (x y u v z r : ℝ)
    (hx : x = 109/15*u + 6*v - 2/5*z)
    (hy : y = 23/6*u + 3*v + z) :
    x = 109/15*u + 6*(v+r/6) - 2/5*(z-5*r/2) - 2*r ∧
    y = 23/6*u + 3*(v+r/6) + (z-5*r/2) + 2*r := by
  constructor <;> linarith

theorem optimal_spectrum (v z r : ℝ) (hz : z ≤ 2*v)
    (hr : 0 ≤ r) (hu : 7*r ≤ 3*(v+z)) :
    let w := v+r/6
    let f := z-5*r/2
    let p := (2*w-f)/3
    0 ≤ p ∧ p ≤ w ∧ 2*w-3*p=f ∧ 108*(w-p)=36*(z+v)-84*r := by
  dsimp
  exact ⟨by linarith,by linarith,by ring,by ring⟩

theorem absent_cost (v z : ℝ) :
    let r := 3*(z-v)/8
    z-5*r/2 = v+r/6 := by dsimp; ring

theorem zero_gap (v z : ℝ) :
    let r := 3*(z+v)/7
    z-5*r/2 = -(v+r/6) := by dsimp; ring

theorem equality_case (w t s p q h : ℝ)
    (hs : s ≤ w) (ht : w-t ≤ h) (hp : w-p ≤ h) (hq : w-q ≤ h)
    (hh : w+(w+s-t-p-q)=3*h) :
    s = w ∧ w-t=h ∧ w-p=h ∧ w-q=h := by
  exact ⟨by linarith,by linarith,by linarith,by linarith⟩

#print axioms common_pair
#print axioms hierarchy_lower
#print axioms optimal_direction
#print axioms optimal_spectrum
#print axioms absent_cost
#print axioms zero_gap
#print axioms equality_case
end AssessmentHierarchy
