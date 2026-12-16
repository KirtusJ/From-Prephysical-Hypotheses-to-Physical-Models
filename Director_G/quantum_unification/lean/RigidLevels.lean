import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace RigidLevels

/- c is the residual central charge. The Gram entries are obtained by
   Virasoro commutation on the guest. Here the full contraction is algebraic. -/
noncomputable def gram (c x y z w : ℝ) : ℝ :=
  35/2*c*x^2+(5/2*c^2+8*c)*y^2+(8*c^2+36*c)*z^2+
  (3/4*c^3+18*c^2+96*c)*w^2+
  2*(5*c*x*y+18*c*x*z+24*c*x*w+14*c*y*z+(9/2*c^2+24*c)*y*w+30*c*z*w)

theorem vacuum_contraction (c : ℝ) :
    gram c (-108) (-264) 93 64=12*c*(2*c-1)*(128*c+6943) := by
  unfold gram
  ring

theorem vacuum_gap (c : ℝ) (h : 0<c) (hpos : ∀ x y z w, 0≤gram c x y z w) :
    1≤2*c := by
  have f := hpos (-108) (-264) 93 64
  rw [vacuum_contraction] at f
  by_contra! hn
  have p : 0<12*c*(1-2*c)*(128*c+6943) :=
    mul_pos (mul_pos (by positivity) (sub_pos.mpr hn)) (by positivity)
  linarith

theorem exclude_four_one (hpos : ∀ x y z w, 0≤gram (22-55*4/(4+9)-45/(1+8)) x y z w) :
    False := by
  have h := vacuum_gap _ (by norm_num : (0:ℝ)<22-55*4/(4+9)-45/(1+8)) hpos
  norm_num at h

theorem left_max (k l : ℕ) (hl : 1≤l)
    (hc : 55*k*(l+8)+45*l*(k+9)≤22*(k+9)*(l+8)) : k≤4 := by
  by_contra! hk
  nlinarith [Nat.mul_le_mul_left k hl]

theorem right_max (k l : ℕ) (hk : 2≤k)
    (hc : 55*k*(l+8)+45*l*(k+9)≤22*(k+9)*(l+8)) : l≤2 := by
  by_contra! hl
  nlinarith [Nat.mul_le_mul_right l hk]

theorem admissible (k l : ℕ) (hk : 2≤k) (hl : 1≤l)
    (hc : 55*k*(l+8)+45*l*(k+9)≤22*(k+9)*(l+8))
    (hpos : ∀ x y z w, 0≤gram (22-55*(k:ℝ)/(k+9)-45*(l:ℝ)/(l+8)) x y z w) :
    (k=2 ∧ l=1) ∨ (k=2 ∧ l=2) ∨ (k=3 ∧ l=1) := by
  have a := left_max k l hl hc
  have b := right_max k l hk hc
  have e : k=2 ∨ k=3 ∨ k=4 := by omega
  have f : l=1 ∨ l=2 := by omega
  rcases e with rfl|rfl|rfl <;> rcases f with rfl|rfl <;> norm_num at hc hpos ⊢
  have t := vacuum_gap _ (by norm_num : (0:ℝ)<1/13) hpos
  norm_num at t

#print axioms vacuum_contraction
#print axioms vacuum_gap
#print axioms exclude_four_one
#print axioms left_max
#print axioms right_max
#print axioms admissible
end RigidLevels
