import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PlanarShell

-- Projection on a direction and its perpendicular is injective.
theorem proj {p q a b c d : ℝ}
    (h : p^2 + q^2 ≠ 0) (s : p*a + q*b = p*c + q*d)
    (t : p*b - q*a = p*d - q*c) : a = c ∧ b = d := by
  constructor
  · apply mul_left_cancel₀ h
    linear_combination p*s - q*t
  · apply mul_left_cancel₀ h
    linear_combination q*s + p*t

-- Equal radii and equal nonzero sum (p,q) force a unique unordered pair.
theorem chord {p q a b c d L : ℝ} (h : p^2 + q^2 ≠ 0)
    (ha : a^2 + b^2 = L) (hc : c^2 + d^2 = L)
    (ha' : (p-a)^2 + (q-b)^2 = L) (hc' : (p-c)^2 + (q-d)^2 = L) :
    (a = c ∧ b = d) ∨ (a = p-c ∧ b = q-d) := by
  have s : p*a + q*b = p*c + q*d := by
    linear_combination (ha - ha' - hc + hc') / 2
  have t : (p*b - q*a)^2 = (p*d - q*c)^2 := by
    linear_combination (p^2+q^2)*ha - (p^2+q^2)*hc - (p*a+q*b+p*c+q*d)*s
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp t with e | e
  · exact Or.inl (proj h s e)
  · right
    apply proj h
    · linear_combination (ha - ha' + hc - hc') / 2
    · linear_combination e

theorem twice (a b : ℝ) :
    (a^2-b^2)^2 + (2*a*b)^2 = (a^2+b^2)^2 := by ring

theorem projective {a b c d : ℝ} (h : a^2+b^2 = c^2+d^2)
    (i : a^2-b^2 = c^2-d^2) (j : 2*a*b = 2*c*d) :
    (a = c ∧ b = d) ∨ (a = -c ∧ b = -d) := by
  have ha : a^2 = c^2 := by linear_combination (h+i)/2
  have hb : b^2 = d^2 := by linear_combination (h-i)/2
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp ha with h₁|h₁ <;>
    rcases sq_eq_sq_iff_eq_or_eq_neg.mp hb with h₂|h₂
  · exact Or.inl ⟨h₁,h₂⟩
  · rw [h₁,h₂] at j
    have hz : c*d = 0 := by linear_combination -j/4
    rcases mul_eq_zero.mp hz with e|e
    · right; exact ⟨by rw [h₁,e,neg_zero],h₂⟩
    · left; exact ⟨h₁,by rw [h₂,e,neg_zero]⟩
  · rw [h₁,h₂] at j
    have hz : c*d = 0 := by linear_combination -j/4
    rcases mul_eq_zero.mp hz with e|e
    · left; exact ⟨by rw [h₁,e,neg_zero],h₂⟩
    · right; exact ⟨h₁,by rw [h₂,e,neg_zero]⟩
  · exact Or.inr ⟨h₁,h₂⟩

theorem variance {a b c d e f L x y z : ℝ}
    (h : a^2 + b^2 = L) (i : c^2 + d^2 = L) (j : e^2 + f^2 = L)
    (ab : (a-c)^2 + (b-d)^2 ≠ 0) (s : x + y + z = 0)
    (t : x*a+y*c+z*e = 0) (u : x*b+y*d+z*f = 0) : x*y = 0 := by
  apply mul_left_cancel₀ ab
  linear_combination x*(x+y)*h + y*(x+y)*i - z^2*j +
    L*(x+y-z)*s - (x*a+y*c-z*e)*t - (x*b+y*d-z*f)*u

theorem affine {a b c d e f L x y z : ℝ}
    (h : a^2 + b^2 = L) (i : c^2 + d^2 = L) (j : e^2 + f^2 = L)
    (ab : (a-c)^2 + (b-d)^2 ≠ 0) (bc : (c-e)^2 + (d-f)^2 ≠ 0)
    (ca : (e-a)^2 + (f-b)^2 ≠ 0) (s : x + y + z = 0)
    (t : x*a+y*c+z*e = 0) (u : x*b+y*d+z*f = 0) :
    x = 0 ∧ y = 0 ∧ z = 0 := by
  have xy := variance h i j ab s t u
  have yz : y*z = 0 := variance (z := x) i j h bc (by linarith) (by linarith) (by linarith)
  have zx : z*x = 0 := variance (z := y) j h i ca (by linarith) (by linarith) (by linarith)
  rcases mul_eq_zero.mp xy with hx|hy
  · rcases mul_eq_zero.mp yz with hy|hz <;> exact ⟨hx,by linarith,by linarith⟩
  · rcases mul_eq_zero.mp zx with hz|hx <;> exact ⟨by linarith,hy,by linarith⟩

#print axioms proj
#print axioms chord
#print axioms twice
#print axioms projective
#print axioms variance
#print axioms affine
end PlanarShell
