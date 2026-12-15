import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination

namespace TimingOverlap

/- Weighted overlap for groups stopped at the first eightfold fall of
mean conditional variance. All indices, including those past the last
tested scale, are allowed. The coefficients are multiplied by c. -/
open Finset

theorem quarter_sum (n : ℕ) :
    (∑ k ∈ range n, (8:ℝ)*(1/4)^(k+1))+(8/3)*(1/4)^n = 8/3 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, pow_succ]
    linear_combination ih

theorem geometric (n : ℕ) :
    (∑ k ∈ range n, (8:ℝ)*(1/4)^(k+1)) ≤ 8/3 := by
  have e : 0 ≤ (8:ℝ)/3*(1/4)^n := by positivity
  linarith only [quarter_sum n, e]

theorem from_first (w : ℕ → ℝ) (hw : ∀ i, w i ≤ 1)
    (hd : ∀ i k, 0 < w i → w (i+(k+1)) ≤ 8*(1/4)^(k+1)) (m n : ℕ) :
    (∑ i ∈ range n, w (m+i)) ≤ 11/3 := by
  induction n generalizing m with
  | zero => simp; norm_num
  | succ n ih =>
    rw [sum_range_succ', Nat.add_zero]
    by_cases ha : 0 < w m
    · have h : (∑ k ∈ range n, w (m+(k+1))) ≤ 8/3 :=
        (sum_le_sum fun k _ => hd m k ha).trans (geometric n)
      linarith only [h, hw m]
    · have h := ih (m+1)
      have he : (∑ k ∈ range n, w (m+(k+1))) = ∑ k ∈ range n, w (m+1+k) := by
        apply sum_congr rfl
        intro k _
        rw [show m+(k+1) = m+1+k by omega]
      rw [he]
      linarith

noncomputable def wt (c : ℝ) (u : ℕ → ℝ) (stop : ℕ → ℕ) (n i j : ℕ) : ℝ :=
  if i < n ∧ i ≤ j ∧ j < stop i then c/u i else 0

theorem overlap (c : ℝ) (hc : 0 < c) (u : ℕ → ℝ) (s : ℕ → ℕ) (n j : ℕ)
    (hu : ∀ i, i < n → c ≤ u i)
    (hs : ∀ i k, i < n → i+(k+1) < s i →
      u i/8 < (1/4:ℝ)^(k+1)*u (i+(k+1))) :
    (∑ i ∈ range n, wt c u s n i j) ≤ 4 := by
  have low : ∀ i, i < n → 0 < u i := fun i hi => lt_of_lt_of_le hc (hu i hi)
  have bound : ∀ i, wt c u s n i j ≤ 1 := by
    intro i
    unfold wt
    split
    · rename_i he
      exact div_le_one_of_le₀ (hu i he.1) (low i he.1).le
    · norm_num
  have decay : ∀ i k, 0 < wt c u s n i j →
      wt c u s n (i+(k+1)) j ≤ 8*(1/4)^(k+1) := by
    intro i k h
    unfold wt at h ⊢
    split at h
    · rename_i h₁
      split
      · rename_i h₂
        rw [div_le_iff₀ (low _ h₂.1)]
        linarith only [hu i h₁.1,hs i k h₁.1 (lt_of_le_of_lt h₂.2.1 h₁.2.2)]
      · positivity
    · exact (lt_irrefl _ h).elim
  have h := from_first (fun i => wt c u s n i j) bound decay 0 n
  simp only [Nat.zero_add] at h
  linarith only [h]

theorem count (w : ℕ → ℕ → ℝ) (d : ℕ → ℝ) (n m : ℕ)
    (hd : ∀ j, 0 ≤ d j)
    (hw : ∀ j, (∑ i ∈ range n, w i j) ≤ 4) :
    (∑ i ∈ range n, ∑ j ∈ range m, w i j * d j)
      ≤ 4*(∑ j ∈ range m, d j) := by
  rw [sum_comm, mul_sum]
  refine sum_le_sum ?_
  intro j _
  rw [← sum_mul]
  exact mul_le_mul_of_nonneg_right (hw j) (hd j)

#print axioms quarter_sum
#print axioms geometric
#print axioms from_first
#print axioms overlap
#print axioms count
end TimingOverlap
