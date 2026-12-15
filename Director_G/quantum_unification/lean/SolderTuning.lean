import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Module.LinearMap.Basic

namespace SolderTuning

/- Normal-form consequences for the tuned quadratic term at B=0.
   Identify L with the injective map into the dual in the nonsingular case.
   j inserts the normal, p contracts after L, s is its squared norm. -/

variable {V W U : Type*}
  [AddCommGroup V] [Module ℝ V]
  [AddCommGroup W] [Module ℝ W]
  [AddCommGroup U] [Module ℝ U]

theorem radical (L : V →ₗ[ℝ] U) (j : W →ₗ[ℝ] V) (p : V →ₗ[ℝ] W)
    (hL : Function.Injective L) (s : ℝ) (hs : s ≠ 0)
    (pair : ∀ w, p (j w) = s • w) (a : V) :
    s • L a - L (j (p a)) = 0 ↔ ∃ w, a = j w := by
  constructor
  · intro h
    have hx : s • a = j (p a) := hL (by rw [map_smul, sub_eq_zero.mp h])
    refine ⟨s⁻¹ • p a, ?_⟩
    rw [map_smul, ← hx, inv_smul_smul₀ hs]
  · rintro ⟨w, rfl⟩
    rw [pair, map_smul, map_smul, sub_self]

theorem nullRadical (L : V →ₗ[ℝ] U) (j : W →ₗ[ℝ] V) (p : V →ₗ[ℝ] W)
    (hL : Function.Injective L) (hj : Function.Injective j) (a : V) :
    (0:ℝ) • L a - L (j (p a)) = 0 ↔ p a = 0 := by
  rw [zero_smul, zero_sub, neg_eq_zero]
  constructor
  · intro h
    apply hj
    apply hL
    rw [h, map_zero, map_zero]
  · intro h
    rw [h, map_zero, map_zero]

theorem cost (b e t : ℝ) :
    (1+e^2)*(1-t*b^2)-(1-b^2)*(1+t*e^2) = (1-t)*(b^2+e^2) := by ring1

theorem common (a b r x y : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hr : r ≠ 0) (h : r^2 < a^2)
    (hx : b*x=a) (hy : (a^2-r^2)*y=a*b) :
    1 < x ∨ 1 < y := by
  have h1 : a ≤ b ∨ 1 < x := by
    by_cases ax : 1 < x
    · exact Or.inr ax
    · left
      nlinarith
  rcases h1 with ab|gt
  · right
    have h2 := mul_le_mul_of_nonneg_left ab ha.le
    by_contra! cy
    nlinarith [sq_pos_of_ne_zero hr, mul_le_mul_of_nonneg_left cy (sub_nonneg.mpr h.le)]
  · exact Or.inl gt

theorem critical (b : ℝ) (h : b^2 = 1) :
    1-b^2=0 ∧ ∀ z : ℝ, (1-b^2)*z=0 := by
  simp [h]

theorem squareTerm (s a f t u : ℝ) :
    -(s*a-t^2)-(s*f-2*t*u)+u^2 = -(s*(a+f)-(t+u)^2) := by ring1

#print axioms radical
#print axioms nullRadical
#print axioms cost
#print axioms common
#print axioms critical
#print axioms squareTerm
end SolderTuning
