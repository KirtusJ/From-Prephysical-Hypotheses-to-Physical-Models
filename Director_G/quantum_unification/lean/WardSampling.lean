import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace WardSampling

/- A real Hilbert-space trace estimate for mass sampling. x stands for
P J* e and b for the time-limited probes. -/
open scoped InnerProductSpace
open Finset

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {ι : Type*} (s : Finset ι) (x b : ι → E)

omit [InnerProductSpace ℝ E] in
theorem energy_sum (C : ℝ) (h : ∀ i ∈ s, ‖b i‖^2 ≤ C) :
    ∑ i ∈ s, ‖b i‖^2 ≤ (s.card : ℝ)*C := by
  have u : ∑ i ∈ s, ‖b i‖^2 ≤ ∑ _i ∈ s, C := sum_le_sum h
  rwa [sum_const, nsmul_eq_mul] at u

theorem sampling_trace (c C : ℝ) (hc : 0 ≤ c)
    (hn : 0 < (s.card : ℝ)) (hC : ∀ i ∈ s, ‖b i‖^2 ≤ C)
    (h : c*(s.card : ℝ) ≤ ∑ i ∈ s, ⟪x i,b i⟫_ℝ) :
    c^2*(s.card : ℝ) ≤ C*(∑ i ∈ s, ‖x i‖^2) := by
  have ha : c*(s.card : ℝ) ≤ ∑ i ∈ s, ‖x i‖*‖b i‖ := by
    apply h.trans
    exact sum_le_sum fun i _ => real_inner_le_norm _ _
  have hpos := mul_nonneg hc hn.le
  have hs := sum_mul_sq_le_sq_mul_sq s (fun i => ‖x i‖) (fun i => ‖b i‖)
  have hu := mul_le_mul_of_nonneg_left (energy_sum s b C hC)
    (show 0 ≤ ∑ i ∈ s, ‖x i‖^2 from sum_nonneg fun _ _ => sq_nonneg _)
  apply le_of_mul_le_mul_right _ hn
  calc
    _ = (c*(s.card : ℝ))^2 := by ring
    _ ≤ (∑ i ∈ s, ‖x i‖*‖b i‖)^2 := by nlinarith
    _ ≤ _ := hs.trans (hu.trans (by exact le_of_eq (by ring)))

theorem operator_diagonal (a : ι → ℝ) (K : ℝ)
    (h : ∀ t : ι → ℝ, (∑ i ∈ s, t i*a i)^2 ≤ K*(∑ i ∈ s, t i^2))
    (hk : 0 ≤ K) : ∑ i ∈ s, a i^2 ≤ K := by
  specialize h a
  simp only [← pow_two] at h
  by_contra! hz
  nlinarith

theorem spectral_row {κ : Type*} (t : Finset κ) (a : ι → κ → ℝ) (w : κ → ℝ)
    (K : κ → ℝ) (hw : ∀ j ∈ t, 0 ≤ w j)
    (hk : ∀ j ∈ t, 0 ≤ K j)
    (hh : ∀ j ∈ t, ∀ c : ι → ℝ, (∑ i ∈ s, c i*a i j)^2 ≤ K j*(∑ i ∈ s, c i^2)) :
    ∑ i ∈ s, ∑ j ∈ t, w j*(a i j)^2 ≤ ∑ j ∈ t, w j*K j := by
  rw [sum_comm]
  refine sum_le_sum ?_
  intro j hj
  rw [← mul_sum]
  exact mul_le_mul_of_nonneg_left
    (operator_diagonal s (fun i => a i j) (K j) (hh j hj) (hk j hj)) (hw j hj)

#print axioms energy_sum
#print axioms sampling_trace
#print axioms operator_diagonal
#print axioms spectral_row
end WardSampling
