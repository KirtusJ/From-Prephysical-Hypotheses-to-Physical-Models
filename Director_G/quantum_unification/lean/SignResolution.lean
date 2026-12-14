import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace SignResolution
open Finset

theorem ordered_cost (A B w : ℕ → ℝ) (h0 : A 0 = B 0)
    (h : ∀ i, A i ≤ B i) (dec : ∀ i, w (i+1) ≤ w i) (n : ℕ) :
    (∑ i ∈ range n, w i * (A (i+1) - A i)) + w n * (B n - A n) ≤
      ∑ i ∈ range n, w i * (B (i+1) - B i) := by
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    rw [sum_range_succ,sum_range_succ]
    linarith [mul_le_mul_of_nonneg_right (dec n) (sub_nonneg.mpr (h (n+1)))]

-- Any eventually linear entropy growth would consume infinite budget.
-- C in this statement is a bound for the cost of a fixed profile.
theorem sublinear (H w : ℕ → ℝ) (hz : H 0 = 0) (hp : ∀ i, 0 ≤ H i)
    (hw : ∀ i, 0 ≤ w i) (dec : ∀ i, w (i+1) ≤ w i)
    (C : ℝ) (cost : ∀ n, ∑ i ∈ range n, w i * (H (i+1)-H i) ≤ C)
    (large : ∀ K : ℝ, ∃ n, K < ∑ i ∈ range n, w i)
    {c : ℝ} (hc : 0 < c) (N : ℕ) :
    ∃ n ≥ N, H n < c * n := by
  by_contra! bad
  let A' : ℕ → ℝ := fun i => c * i
  let B' : ℕ → ℝ := fun i => H i + if i = 0 then 0 else c * N
  have hh : ∀ i, A' i ≤ B' i := by
    intro i
    by_cases he : i = 0
    · simp [he,A',B',hz]
    simp only [A',B',if_neg he]
    rcases le_total N i with hi|hi
    · exact (bad i hi).trans (le_add_of_nonneg_right (mul_nonneg hc.le (Nat.cast_nonneg N)))
    · exact (mul_le_mul_of_nonneg_left (Nat.cast_le.mpr hi) hc.le).trans (le_add_of_nonneg_left (hp i))
  obtain ⟨n,hn⟩ := large ((C + w 0 * (c*N))/c)
  have comp := ordered_cost A' B' w (by simp [A',B',hz]) hh dec (n+1)
  have ht : 0 ≤ w (n+1)*(B' (n+1)-A' (n+1)) := mul_nonneg (hw _) (sub_nonneg.mpr (hh _))
  have ha : (∑ i ∈ range (n+1), w i * (A' (i+1)-A' i)) = (∑ i ∈ range (n+1),w i)*c := by
    rw [sum_mul]
    apply sum_congr rfl
    intro i _
    have hh' : A' (i+1)-A' i = c := by simp [A',mul_add]
    rw [hh']
  have hb : (∑ i ∈ range (n+1), w i * (B' (i+1)-B' i)) =
      (∑ i ∈ range (n+1), w i * (H (i+1)-H i)) + w 0 * (c*N) := by
    rw [sum_range_succ',sum_range_succ']
    simp [B']
    ring
  rw [ha,hb] at comp
  rw [div_lt_iff₀ hc] at hn
  rw [sum_range_succ w] at comp
  linarith [cost (n+1),mul_nonneg (hw n) hc.le]

theorem three_patch (x y h : ℝ) :
    (x-h*y) + h*y = x ∧ (1-h)*((1+h)*y)+h*(h*y)=y := by
  constructor <;> ring

theorem error_budget (a b c : ℝ) (ha : |a| ≤ 1/32) (hb : |b| ≤ 1/32)
    (hc : |c| ≤ 8/64) : |a+b+c| ≤ 1/4 := by
  rw [abs_le] at *
  constructor <;> linarith

#print axioms ordered_cost
#print axioms sublinear
#print axioms three_patch
#print axioms error_budget
end SignResolution
