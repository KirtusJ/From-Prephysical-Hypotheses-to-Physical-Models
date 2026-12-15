import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace MotionWall

/- Algebraic force and time conversions in wave time. Set L = ℓ(R).
   s is the cavity endpoint sign, u and W are vacuum and cavity factors. -/
theorem force {s u l W D f a : ℝ} (hu : u ≠ 0) (hw : W ≠ 0) (hl : l ≠ 0)
    (hs : s^2 = 1) (h : W=u+s*l)
    (hp : s*(a/u-(a+D)/W) = -f) :
    a/W = u/(l*W)*(s*D-W*f) := by
  field_simp at hp
  have h0 : a*l = u*(s*D-W*f) := by
    rw [h] at hp ⊢
    linear_combination hp - (a*l)*hs
  field_simp
  linear_combination W*h0

theorem constraint {s u l W w D f a : ℝ} (hu : u ≠ 0) (hw : W ≠ 0)
    (hl : l ≠ 0) (hs : s^2 = 1) (h : W=u+s*l)
    (ha : a = u/(l*W)*(s*D-W*f)) :
    (l+s*u)*f*(w/W)+s*l*w*a/u=(w/W)*D := by
  rw [ha]
  field_simp
  rw [h]
  have zz : (s-1)*(s+1)=0 := by nlinarith
  rcases mul_eq_zero.mp zz with h1|h1
  · rw [show s = 1 by linarith]
    ring
  · rw [show s = -1 by linarith]
    ring

theorem cone {W w c : ℝ} (hw : W ≠ 0) (h : c^2=W^2-w^2) :
    1-(w/W)^2=c^2/W^2 := by
  rw [h]
  field_simp

theorem acceleration {s u l W w c D f a : ℝ} (hu : u ≠ 0)
    (hw : W ≠ 0) (hl : l ≠ 0) (hc : c ≠ 0) (h : c^2=W^2-w^2)
    (hp : l*W/(u*c^2)*a+W*f*(w/W)^2/c^2= -f/W+s*D/c^2) :
    a=u/(l*W)*(s*D-W*f) := by
  field_simp at hp ⊢
  have hm : W^3*c^4 ≠ 0 := mul_ne_zero (pow_ne_zero _ hw) (pow_ne_zero _ hc)
  apply mul_left_cancel₀ hm
  linear_combination hp - (f*u*W^2*c^4) * h

#print axioms force
#print axioms constraint
#print axioms cone
#print axioms acceleration
end MotionWall
