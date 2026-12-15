import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace TimingSchur

/- The block Schur estimate after taking the lengths of the components.
No relation between different block dimensions is needed. -/
open Finset
variable {ι : Type*} [Fintype ι]
variable (a : ι → ι → ℝ) (x y : ι → ℝ) (K : ℝ)

omit [Fintype ι] in
theorem entry (i j : ι) (ha : 0 ≤ a i j) :
    2 * K * y i * (a i j * x j) ≤ a i j * (y i)^2 + K^2 * (a i j * (x j)^2) := by
  linarith only [mul_nonneg ha (sq_nonneg (y i - K*x j))]

theorem row (i : ι) (hk : 0 ≤ K) (ha : ∀ j, 0 ≤ a i j)
    (hr : ∑ j, a i j ≤ K) (hy : 0 ≤ y i) (hb : y i ≤ ∑ j, a i j * x j) :
    K * (y i)^2 ≤ K^2 * ∑ j, a i j * (x j)^2 := by
  have h1 : 2 * K * y i * (∑ j, a i j * x j) ≤
      (∑ j, a i j) * (y i)^2 + K^2 * ∑ j, a i j * (x j)^2 := by
    rw [mul_sum, sum_mul, mul_sum, ← sum_add_distrib]
    exact sum_le_sum (fun j _ => entry a x y K i j (ha j))
  linarith only [h1, mul_le_mul_of_nonneg_right hr (sq_nonneg (y i)),
    mul_le_mul_of_nonneg_left hb (show 0 ≤ 2 * K * y i by
      exact mul_nonneg (by linarith) hy)]

theorem columns (hc : ∀ j, ∑ i, a i j ≤ K) :
    (∑ i, ∑ j, a i j * (x j)^2) ≤ K * (∑ j, (x j)^2) := by
  rw [sum_comm, mul_sum]
  refine sum_le_sum ?_
  intro j _
  rw [← sum_mul]
  exact mul_le_mul_of_nonneg_right (hc j) (sq_nonneg _)

theorem block_bound (hk : 0 < K) (ha : ∀ i j, 0 ≤ a i j)
    (hr : ∀ i, ∑ j, a i j ≤ K) (hc : ∀ j, ∑ i, a i j ≤ K)
    (hy : ∀ i, 0 ≤ y i) (hb : ∀ i, y i ≤ ∑ j, a i j * x j) :
    (∑ i, (y i)^2) ≤ K^2 * (∑ j, (x j)^2) := by
  have h := sum_le_sum (s := univ) fun i _ =>
    row a x y K i hk.le (ha i) (hr i) (hy i) (hb i)
  rw [← mul_sum, ← mul_sum] at h
  apply le_of_mul_le_mul_left _ hk
  linarith only [h, mul_le_mul_of_nonneg_left (columns a x K hc) (sq_nonneg K)]

/- Right restriction to the high singular values of the diagonal block. -/
theorem cross (b e u v : ℝ) (hc : u^2 + v^2 ≤ b^2)
    (hq : (1-e) * b^2 ≤ v^2) : u^2 ≤ e * b^2 := by
  linarith only [hc,hq]

#print axioms entry
#print axioms row
#print axioms columns
#print axioms block_bound
#print axioms cross
end TimingSchur
