import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace AssessmentScales

theorem pair_difference (v D T : ℝ) :
    (6*v + (3/5)*D + (2/5)*T - D = 6*v - (2/5)*(D-T)) ∧
    (D - (-3*v+T) = 3*v + (D-T)) := by
  constructor <;> ring

theorem inverse (x y u v z : ℝ) :
    (x = 109/15*u + 6*v - 2/5*z ∧ y = 23/6*u + 3*v + z) ↔
    (36*v = 5*x + 2*y - 44*u ∧ 36*z = 30*y - 15*x - 6*u) := by
  constructor <;> rintro ⟨a,b⟩ <;> constructor <;> linarith

theorem common_scale (u v : ℝ) :
    218*(23/6*u + 2*v) - 115*(109/15*u + 32/5*v) = -300*v := by ring

theorem minimum_cost (x y u v r a b c : ℝ)
    (hx : x = 109/15*u + 32/5*v + a - b)
    (hy : y = 23/6*u + 2*v + b - c)
    (ha : -r ≤ a) (hb : b ≤ r) (hc : -r ≤ c) :
    218*y - 115*x + 300*v ≤ 666*r := by linarith

theorem cost_attained (x y v : ℝ) :
    let u := (x+y-42/5*v)/(111/10)
    let r := (218*y-115*x+300*v)/666
    x = 109/15*u + 32/5*v - 2*r ∧ y = 23/6*u + 2*v + 2*r := by
  dsimp
  constructor <;> ring

theorem absent_pair (x y u v z r a b c : ℝ)
    (hx : x = 109/15*u + 6*v - 2/5*z + a - b)
    (hy : y = 23/6*u + 3*v + z + b - c)
    (h : z ≤ v) (ha : -r ≤ a) (hb : b ≤ r) (hc : -r ≤ c) :
    28*y - 20*x + 38*u ≤ 96*r := by linarith

#print axioms pair_difference
#print axioms inverse
#print axioms common_scale
#print axioms minimum_cost
#print axioms cost_attained
#print axioms absent_pair
end AssessmentScales
