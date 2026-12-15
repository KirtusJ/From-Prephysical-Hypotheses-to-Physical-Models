import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace WardKernel

/- The mass contraction in the quadratic density and the symplectic
conservation identity in scalar coordinates. Matrix rows include the
input quadrature weight. -/
open Finset

variable {ι : Type*} (s : Finset ι) (k u m : ι → ℝ)

theorem mass_reproduction (a z : ℝ) (hu : ∑ i ∈ s, k i * u i = z)
    (hm : ∑ i ∈ s, k i * (m i ^ 2 * u i) = a^2*z) :
    ∑ i ∈ s, k i * ((a^2 + m i ^ 2)/2) * u i = a^2*z := by
  calc
    _ = (a^2/2) * (∑ i ∈ s, k i * u i) +
           (1/2) * (∑ i ∈ s, k i * (m i ^ 2 * u i)) := by
      rw [mul_sum, mul_sum, ← sum_add_distrib]
      refine sum_congr rfl ?_
      intro i _
      ring
    _ = _ := by rw [hu, hm]; ring

theorem contraction (p g r v y : ℝ)
    (h : ∑ i ∈ s, k i * u i = y) :
    (∑ i ∈ s, k i * (p*g + r*v) * u i) = p*g*y + r*v*y := by
  rw [← h, mul_sum, mul_sum, ← sum_add_distrib]
  refine sum_congr rfl ?_
  intro i _
  ring

theorem symplectic (p dp ddp u du ddu w : ℝ)
    (ha : ddp = -w*p) (hb : ddu = -w*u) :
    dp*du+p*ddu-(ddp*u+dp*du) = 0 := by
  rw [ha,hb]
  ring

theorem initial (p dp u du : ℝ) (hu : u = 0) (hv : du = 1) :
    p*du-dp*u = p := by rw [hu,hv]; ring

theorem unequal_frequency (p u r s : ℝ) :
    p*(-s*u)-(-r*p)*u = (r-s)*p*u := by ring

theorem difference_weight (p r : ℝ) (hr : 0 ≤ r) :
    1+p ≤ (1+r)*(1+|p-r|) := by
  nlinarith [le_abs_self (p-r), mul_nonneg hr (abs_nonneg (p-r))]

theorem frequency_type (x y u v k : ℝ)
    (hre : u^2-v^2=x^2-y^2-k^2) (him : u*v=x*y) :
    v^2 ≤ y^2+k^2 := by
  by_contra! hb
  have hx : x^2 < u^2 := by linarith
  have hy : y^2 < v^2 := by nlinarith [sq_nonneg k]
  have h := mul_lt_mul_of_pos_right hx (lt_of_le_of_lt (sq_nonneg _) hy)
  have h' := mul_le_mul_of_nonneg_left hy.le (sq_nonneg x)
  have hsq : u^2*v^2 = x^2*y^2 := by rw [← mul_pow, him, mul_pow]
  linarith

#print axioms mass_reproduction
#print axioms contraction
#print axioms symplectic
#print axioms initial
#print axioms unequal_frequency
#print axioms difference_weight
#print axioms frequency_type
end WardKernel
