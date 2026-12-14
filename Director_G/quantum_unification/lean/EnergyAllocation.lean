import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace EnergyAllocation
open Finset
open scoped RealInnerProductSpace

theorem inverse (c x e : ℝ) (hc : 0 < c) (hx : 0 ≤ x) (he : 0 < e) :
    1 / (x/(1+c*x)+e) =
    c/(1+c*e) + 1/((1+c*e)^2*(x+e/(1+c*e))) := by
  field_simp
  ring

theorem pair {E F : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [NormedAddCommGroup F] [InnerProductSpace ℝ F]
    (Z : E →ₗ[ℝ] F) (p q : E) (u v : F) (c e : ℝ)
    (hc : 0 < c) (he : 0 < e) (hz : Z q = v)
    (hz' : ∀ y, ⟪p,y⟫ = ⟪u,Z y⟫)
    (k t : ℝ) (rel : k = c/(1+c*e)*t + 1/(1+c*e)^2*⟪u,v⟫) :
    ⟪p,q⟫ = (1+c*e)^2*(k-c/(1+c*e)*t) := by
  rw [hz' q,hz,rel,add_sub_cancel_left]
  field_simp

theorem cancelled (gain g z energy t a : ℝ)
    (ha : 0 ≤ a) (ht : 0 ≤ t) (norm : g ≤ z)
    (cost : 2*energy ≤ (1-2*z)*t) (env : gain ≤ a*(t*g+energy)) :
    2*gain ≤ t*a := by
  have h : 2*(t*g+energy) ≤ t := by
    linarith [mul_le_mul_of_nonneg_left norm ht]
  linarith [mul_le_mul_of_nonneg_left h ha]

theorem small (gain energy t a : ℝ) (ha : 0 ≤ a)
    (cost : 2*energy ≤ t) (env : gain ≤ a*energy) :
    2*gain ≤ t*a := by
  linarith [mul_le_mul_of_nonneg_left cost ha]

theorem combine {I : Type} (s : Finset I) (g t : I → ℝ) (b r k : ℝ)
    (slope : 0 ≤ k) (budget : ∑ i ∈ s, t i ≤ s.card*b)
    (envelope : ∀ i ∈ s, 2*g i ≤ r + (t i-b)*k) :
    2*(∑ i ∈ s, g i) ≤ s.card*r := by
  rw [mul_sum]
  refine (sum_le_sum envelope).trans ?_
  rw [sum_add_distrib,← sum_mul,sum_sub_distrib, sum_const,sum_const,
    nsmul_eq_mul,nsmul_eq_mul]
  exact add_le_of_nonpos_right (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr budget) slope)

theorem split (q b a : ℝ) (hq : 0 < q) (hb : 0 ≤ b) :
    (b/q)/(1+b/q) * (a*(b+q)) = b*a := by
  field_simp
  ring

#print axioms inverse
#print axioms pair
#print axioms cancelled
#print axioms small
#print axioms combine
#print axioms split
end EnergyAllocation
