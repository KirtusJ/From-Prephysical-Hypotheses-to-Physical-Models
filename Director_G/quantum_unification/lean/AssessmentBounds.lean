import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace AssessmentBounds

theorem light_limit (x y u v z : ℝ)
    (hv : 36*v = 5*x + 2*y - 44*u)
    (hz : 36*z = 30*y - 15*x - 6*u) :
    z ≤ 2*v ↔ 82*u ≤ 25*x - 26*y := by constructor <;> intro <;> linarith

theorem extremal_spread (x y p q t z h : ℝ)
    (he : z = x+y-p-q-t)
    (hx : x-p ≤ h) (hy : y-q ≤ h) (ht : 0 ≤ t) :
    z ≤ 2*h := by linarith

theorem sharp_spread (z v : ℝ) (hz : 0 ≤ z) (hv : z ≤ 2*v) :
    0 ≤ z/2 ∧ z/2 ≤ v ∧ z/2+z/2-(0+0+0)=z := by
  exact ⟨by linarith,by linarith,by ring⟩

theorem fixed_doublet (v y p q t z h : ℝ)
    (hy : y ≤ v) (he : z = v+y-p-q-t)
    (hp : v-p ≤ h) (hq : v-q ≤ h) (ht : v-t ≤ h) :
    z+v ≤ 3*h := by linarith

theorem sharp_fixed (z v : ℝ) (hz : 0 ≤ z) (hv : z ≤ 2*v) :
    let p := (2*v-z)/3
    0 ≤ p ∧ p ≤ v ∧ v+v-p-p-p=z ∧ v-p=(v+z)/3 := by
  dsimp
  exact ⟨by linarith,by linarith,by ring,by ring⟩

theorem positive_common (t g u v : ℝ) (ht : t ≤ 3*v) (hg : 0 < g) (hu : 0 ≤ u) :
    0 < g + 7*u + 3*v - t := by linarith

theorem product_gap (x y p q t z : ℝ)
    (he : z = x+y-p-q-t) (hq : 0 ≤ q) (ht : 0 ≤ t) (hx : x ≤ p) :
    z ≤ y := by linarith

#print axioms light_limit
#print axioms extremal_spread
#print axioms sharp_spread
#print axioms fixed_doublet
#print axioms sharp_fixed
#print axioms positive_common
#print axioms product_gap
end AssessmentBounds
