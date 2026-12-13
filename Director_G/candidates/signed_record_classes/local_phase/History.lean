import Mathlib

namespace History
open Finset

/-- Each trial admits a clue on AT or BT. A fixed choice covers
    at least half even when the visible side changes on every trial. -/
theorem cover {ι : Type} [DecidableEq ι] (s t : Finset ι) (n : ℕ)
    (full : (s ∪ t).card = n) :
    (n+1)/2 ≤ max s.card t.card := by
  have h := card_union_le s t
  omega

/-- A selected label with conditional hit probability one is bounded
    by the target probability plus the visible distance. -/
theorem atom {ι : Type} (s : Finset ι) (i : ι) (p hit : ι → ℝ)
    (hi : i ∈ s) (pos : ∀ j ∈ s, 0 ≤ p j * hit j)
    (certain : hit i = 1) (m : ℕ) (η : ℝ)
    (test : ∑ j ∈ s, p j * hit j ≤ (1/2:ℝ)^m + η) :
    p i ≤ (1/2:ℝ)^m + η := by
  have h := single_le_sum pos hi
  rw [certain, mul_one] at h
  exact h.trans test

/-- A local defect in full contrast pays at most its half in
    squared failure probability for the proper-part sign test. -/
theorem missed (d l z : ℝ)
    (hl : 0 ≤ l) (hb : 2*l ≤ 1) (hz : 0 ≤ z)
    (root : z^2 + 4*d^2 = 1) (floorBound : 1-z ≤ 4*l^2) :
    (1/2-l)^2 ≤ (1-2*d)/2 := by
  have small : 1-2*l ≤ z := by
    nlinarith [mul_nonneg hl (sub_nonneg.mpr hb)]
  have bound : (1-2*l)^2 ≤ z^2 := by nlinarith
  nlinarith [sq_nonneg (1-2*d)]

theorem productLoss {ι : Type} (s : Finset ι) (f : ι → ℝ)
    (hf : ∀ i, 0 ≤ f i) (h1 : ∀ i, f i ≤ 1) :
    1 - ∏ i ∈ s, f i ≤ ∑ i ∈ s, (1-f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [prod_insert hi, sum_insert hi]
    have h : ∏ j ∈ s, f j ≤ 1 :=
      prod_le_one (fun j _ => hf j) (fun j _ => h1 j)
    nlinarith [mul_nonneg (sub_nonneg.mpr (h1 i)) (sub_nonneg.mpr h)]

/-- Scalar stable version. H is the hit probability conditional on
    the selected label, and B includes the number of queried trials. -/
theorem stable (p H B a : ℝ) (hp : 0 ≤ p)
    (loss : p * (1-H)^2 ≤ B) (hit : p * H ≤ a) :
    p ≤ a + Real.sqrt (B*p) := by
  have sq : (p * (1-H))^2 ≤ B*p := by
    nlinarith [mul_le_mul_of_nonneg_right loss hp]
  have h := Real.le_sqrt_of_sq_le sq
  linarith

/-- Two finite address facts for disjoint seven-tick runs. -/
theorem addresses (i j : Fin 8) (x y : Fin 7) :
    7*i.val+x.val < 64 ∧
    ((7*i.val+x.val = 7*j.val+y.val) → (i=j ∧ x=y)) ∧
    ((7*i.val%8 = 7*j.val%8) → i=j) := by
  omega

#print axioms addresses
#print axioms cover
#print axioms atom
#print axioms missed
#print axioms productLoss
#print axioms stable
end History
