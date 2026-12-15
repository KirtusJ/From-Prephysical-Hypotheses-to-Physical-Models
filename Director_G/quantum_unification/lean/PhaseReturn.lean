import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace PhaseReturn

/- In a finite reversible Markov chain, a weighted column norm is a
two-step return probability. The two powers of the invariant law are
different in the transition matrix and its kernel relative to the law. -/
open Finset

variable {ι : Type*} (s : Finset ι) (μ : ι → ℝ) (P : ι → ι → ℝ)

theorem return_column (j : ι)
    (balance : ∀ i ∈ s, μ i * P i j = μ j * P j i) :
    ∑ i ∈ s, μ i * P i j ^ 2 =
      μ j * (∑ i ∈ s, P j i * P i j) := by
  rw [mul_sum]
  refine sum_congr rfl ?_
  intro i hi
  rw [sq, ← mul_assoc, balance i hi, mul_assoc]

theorem column_bound (j : ι) (hμ : ∀ i ∈ s, 0 ≤ μ i)
    (hP : ∀ i ∈ s, 0 ≤ P i j ∧ P i j ≤ 1)
    (stationary : ∑ i ∈ s, μ i * P i j = μ j) :
    ∑ i ∈ s, μ i * P i j ^ 2 ≤ μ j := by
  refine le_trans ?_ stationary.le
  refine sum_le_sum ?_
  intro i hi
  have hp := hP i hi
  exact mul_le_mul_of_nonneg_left (by nlinarith [hp.1,hp.2]) (hμ i hi)

theorem index_bound (a b : ι → ℝ) (ha : ∑ i ∈ s, a i^2 = 1) :
    (∑ i ∈ s, a i * b i)^2 ≤ ∑ i ∈ s, b i^2 := by
  have h := sum_mul_sq_le_sq_mul_sq s a b
  rwa [ha,one_mul] at h

theorem spin_parameter (s : ℝ) :
    2*((1-s)/2)*(1-(1-s)/2) = (1-s^2)/2 := by ring

theorem conditional_compose (a b : ℝ) :
    (1-a)/2 * (1+b)/2 + (1+a)/2 * (1-b)/2 = (1-a*b)/2 := by ring

theorem geometric (x : ℝ) (n : ℕ) :
    (1-x)*(∑ i ∈ range n, x^i) = 1-x^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, mul_add, ih, pow_succ]
    ring

theorem occupancy_ceiling (x : ℝ) (hx : 0 ≤ x) (h : x < 1) (n : ℕ) :
    (∑ i ∈ range n, x^i) ≤ 1/(1-x) := by
  rw [le_div_iff₀ (by linarith : 0 < 1-x), mul_comm, geometric]
  linarith [pow_nonneg hx n]

#print axioms return_column
#print axioms column_bound
#print axioms index_bound
#print axioms spin_parameter
#print axioms conditional_compose
#print axioms geometric
#print axioms occupancy_ceiling
end PhaseReturn
