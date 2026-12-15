import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace TimingWindows

/- A zero outcome passes the decision to the next pair.
The first identity requires the product law conditional on a schedule. -/
open Finset

theorem combine {ι κ : Type*} [Fintype ι] [Fintype κ]
    (p b u : ι → ℝ) (q d : κ → ℝ) (hq : ∑ k, q k = 1) :
    (∑ i, ∑ k, p i * q k * (b i + u i * d k)) =
    (∑ i, p i*b i) + (∑ i, p i*u i) * ∑ k, q k*d k := by
  rw [sum_mul, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  calc
    _ = ∑ k, ((p i*b i)*q k+(p i*u i)*(q k*d k)) := by
      apply sum_congr rfl
      intro k _
      ring
    _ = _ := by rw [sum_add_distrib, ← mul_sum, ← mul_sum, hq, mul_one]

theorem desired (f wrong good silent : ℝ)
    (hp : good + wrong + silent = 1) (h : f = good-wrong) :
    f = 1-silent-2*wrong := by linarith

theorem preemption (a b u e : ℝ) (hb : b ≤ 1) (hu : u ≤ 1)
    (ha : 1-u-2*e ≤ a) : b-2*e ≤ a+u*b := by
  linarith only [ha,mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hb)]

theorem covered (a b u e : ℝ) (hu : 1-e ≤ u) (hu₁ : u ≤ 1)
    (ha : u-1 ≤ a) (hb : 1-6*e ≤ b) (he : 0 ≤ e) (hu₀ : 0 ≤ u) :
    1-8*e ≤ a+u*b := by
  linarith only [ha,hu,mul_le_mul_of_nonneg_left hb hu₀,
    mul_le_mul_of_nonneg_right hu₁ he]

theorem inactive (a b f u v e : ℝ) (he : 0 ≤ e)
    (ha : -8*e ≤ a) (hb : -8*e ≤ b) (hf : 0 ≤ f)
    (hu : 0 ≤ u) (hu₁ : u ≤ 1) (hv : 0 ≤ v) :
    -16*e ≤ a+u*(b+v*f) := by
  linarith only [ha,mul_le_mul_of_nonneg_left hb hu,
    mul_nonneg hu (mul_nonneg hv hf), mul_le_mul_of_nonneg_right hu₁ he]

theorem mixture (D e p a b : ℝ) (hp : p = D+32*e) (h₀ : 0 ≤ p) (h₁ : p ≤ 1)
    (he : 0 ≤ e) (ha : 1-8*e ≤ a) (hb : -16*e ≤ b) :
    D+16*e ≤ p*a+(1-p)*b := by
  linarith only [hp,mul_le_mul_of_nonneg_left ha h₀,mul_nonneg h₀ he,
    mul_le_mul_of_nonneg_left hb (sub_nonneg.mpr h₁)]

theorem early (D e p q a b f : ℝ) (h : 40*e ≤ 1-D) (hp : 0 ≤ p) (hp' : p ≤ 1)
    (hq : 0 ≤ q) (hq' : q ≤ 1)
    (ha : 1-p-2*e ≤ a) (hb : 1-q-2*e ≤ b) (hf : (1+D)/2 ≤ f)
    (hD : D ≤ 1) (he : 0 ≤ e) :
    D+16*e ≤ a+p*(b+q*f) := by
  have h₁ : (1+D)/2-2*e ≤ b+q*f := by
    linarith only [preemption b ((1+D)/2) q e (by linarith) hq' hb,
      mul_le_mul_of_nonneg_left hf hq]
  have h₂ := preemption a ((1+D)/2-2*e) p e (by linarith) hp' ha
  linarith only [h,h₂,mul_le_mul_of_nonneg_left h₁ hp]

theorem net (D e x y z : ℝ) (he : 0 ≤ e) (h : D+16*e ≤ x)
    (h₁ : x-y ≤ 2*e) (h₂ : y-z ≤ e) : D ≤ z := by linarith

#print axioms combine
#print axioms desired
#print axioms preemption
#print axioms covered
#print axioms inactive
#print axioms mixture
#print axioms early
#print axioms net
end TimingWindows
