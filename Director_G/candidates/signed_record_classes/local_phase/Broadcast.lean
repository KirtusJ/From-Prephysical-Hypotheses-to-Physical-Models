import Mathlib

namespace Broadcast
open Finset

/-- Guessing the public word. A column is the unnormalized success mass
    of a fixed-message protocol under the original, unconditioned source. -/
theorem guess {X M : Type*} [Fintype X] [Fintype M]
    (a : X → M → ℝ) (send : X → M) (s : ℝ) (ha : ∀ x m, 0 ≤ a x m)
    (col : ∀ m, ∑ x, a x m ≤ s) :
    ∑ x, a x (send x) ≤ (Fintype.card M : ℝ)*s := by
  calc
    _ ≤ ∑ x, ∑ m, a x m := by
      apply sum_le_sum
      intro x _
      exact single_le_sum (f := a x) (fun m _ => ha x m) (mem_univ (send x))
    _ = ∑ m, ∑ x, a x m := sum_comm
    _ ≤ ∑ _m : M, s := sum_le_sum (fun m _ => col m)
    _ = _ := by simp

/-- A message can give an unusually good match to at most one hub orbit.
    Pairwise testing supplies the hypothesis pair. -/
theorem finiteBudget {X M : Type*} [Fintype X] [Fintype M] (k : ℕ)
    (r : X → ℝ) (send : X → M) (z u : ℝ)
    (hr : ∀ x, 0 ≤ r x) (hu : ∀ x, r x ≤ u) (hz : 0 ≤ z) (hc : z ≤ u)
    (pair : ∀ x y, send x = send y → x ≠ y → r x + r y ≤ 2*z) :
    ∑ x, r x ^ k ≤ (Fintype.card X : ℝ)*z^k +
        (Fintype.card M : ℝ)*(u^k-z^k) := by
  classical
  let good := univ.filter (fun x => z < r x)
  have hi : good.card ≤ Fintype.card M := by
    rw [← card_univ]
    refine card_le_card_of_injOn send (fun _ _ => mem_univ _) ?_
    intro x hx y hy hxy
    by_contra hne
    have hx' : z < r x := (mem_filter.mp hx).2
    have hy' : z < r y := (mem_filter.mp hy).2
    linarith only [pair x y hxy hne,hx',hy']
  have count : (good.card : ℝ) ≤ (Fintype.card M : ℝ) := by exact_mod_cast hi
  have hdiff := sub_nonneg.mpr (pow_le_pow_left₀ hz hc k)
  calc
    _ ≤ ∑ x, (z^k + if z < r x then u^k-z^k else 0) := by
      refine sum_le_sum (fun x _ => ?_)
      split
      · linarith only [pow_le_pow_left₀ (hr x) (hu x) k]
      · next h =>
          rw [add_zero]
          exact pow_le_pow_left₀ (hr x) (le_of_not_gt h) k
    _ = (Fintype.card X : ℝ)*z^k + (good.card : ℝ)*(u^k-z^k) := by
      rw [sum_add_distrib, ← sum_filter, sum_const, sum_const,card_univ,
          nsmul_eq_mul,nsmul_eq_mul]
    _ ≤ _ := add_le_add le_rfl (mul_le_mul_of_nonneg_right count hdiff)

-- Scores here require all k outputs to agree with a designated original.
-- The denominator is 4 * 4000^k. The competing policies are given in message.md.
def keep (k : ℕ) : ℕ := 4*3800^k
def majority (k : ℕ) : ℕ := 3971^k + 2*3629^k + 371^k
def flag (k : ℕ) : ℕ := 3971^k + 3*3800^k
def parity (k : ℕ) : ℕ := 2*3971^k + 2*3629^k

theorem grow (k L c : ℕ) (hk : L ≤ k) (base : c*3800^L < 3971^L) :
    c*3800^k < 3971^k := by
  induction k, hk using Nat.le_induction with
  | base => exact base
  | succ k _ ih =>
    rw [pow_succ,pow_succ,← mul_assoc]
    exact lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right ih (by decide))
      (Nat.mul_le_mul_left _ (by decide))

theorem noMessageSmall (k : ℕ) (h : 1 ≤ k) (j : k ≤ 28) : majority k < keep k := by
  interval_cases k <;> decide

theorem noMessageLarge (k : ℕ) (h : 29 ≤ k) : keep k < majority k := by
  by_cases hj : k ≤ 31
  · interval_cases k <;> decide
  unfold keep majority
  exact (grow k 32 4 (by omega) (by decide)).trans_le
    ((Nat.le_add_right _ _).trans (Nat.le_add_right _ _))

theorem oneBitSmall (k : ℕ) (h : 1 ≤ k) (j : k ≤ 16) : parity k < flag k := by
  interval_cases k <;> decide

theorem oneBitLarge (k : ℕ) (h : 17 ≤ k) : flag k < parity k := by
  by_cases hj : k ≤ 24
  · interval_cases k <;> decide
  unfold flag parity
  have hh := grow k 25 3 (by omega) (by decide)
  exact lt_of_lt_of_le (Nat.add_lt_add_left hh (3971^k))
    (by rw [← two_mul]; exact Nat.le_add_right _ _)

#print axioms guess
#print axioms finiteBudget
#print axioms noMessageSmall
#print axioms noMessageLarge
#print axioms oneBitSmall
#print axioms oneBitLarge
end Broadcast
