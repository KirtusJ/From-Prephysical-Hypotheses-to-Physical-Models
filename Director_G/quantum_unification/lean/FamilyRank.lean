import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace FamilyRank

/- Rank tests and signed sums. The upper right 2 × 2 cofactor
   controls the new family matrix in the chosen order. -/
def det3 (a b c d e f : ℝ) :=
  a*d*f + 2*b*c*e - a*e^2 - d*c^2 - f*b^2

theorem split_radical (u v : ℝ) :
    det3 0 u v 0 0 0=0 ∧ u*v+v*(-u)=0 := by
  unfold det3
  constructor <;> ring

theorem determinant (q x y z : ℝ) :
    det3 0 q 0 x y z= -q^2*z := by unfold det3; ring

theorem nonsplit (q x y t l : ℝ) (h : q^2=4) (ht : t≠0) (hl : l≠0) :
    det3 0 q 0 x y (22*t*l)≠0 := by
  rw [determinant,h]
  exact mul_ne_zero (by norm_num) (mul_ne_zero (mul_ne_zero (by norm_num) ht) hl)

theorem residue (t : ℤ) : -11*t + 0 + 0 + -11*t = -(22*t) := by ring

theorem twisted_count (z s : ℤ) (hz : z=1 ∨ z= -1) (hs : s=1 ∨ s= -1) :
    3-z-s-z*s = (if z=1 ∧ s=1 then 0 else 4) := by
  rcases hz with rfl|rfl <;> rcases hs with rfl|rfl <;> norm_num

theorem width (b c : ℝ) (hb : b≠0) (hc : c≠0) :
    0 < (2*b^2*4+38*c^2)*(2*b^2+4*38*c^2)-(-2*2*b^2-2*38*c^2)^2 := by
  have e : (2*b^2*4+38*c^2)*(2*b^2+4*38*c^2)-(-2*2*b^2-2*38*c^2)^2 =
      684*b^2*c^2 := by ring
  rw [e]
  positivity

#print axioms split_radical
#print axioms determinant
#print axioms nonsplit
#print axioms residue
#print axioms twisted_count
#print axioms width
end FamilyRank
