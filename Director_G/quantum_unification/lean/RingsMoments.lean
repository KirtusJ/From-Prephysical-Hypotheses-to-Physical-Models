import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Finset.Card

namespace RingsMoments

/- The coefficient of shape order 2j imposes a triangular linear
equation on inverse frequency moments. Only the first |s| orders
are needed for a putative relation supported on s. -/
open Finset
variable {ι : Type*}

theorem separate (s : Finset ι) (x b : ι → ℝ)
    (hinj : ∀ i ∈ s, ∀ j ∈ s, x i = x j → i = j)
    (hm : ∀ j : ℕ, j < s.card → ∑ i ∈ s, b i * x i ^ j = 0) :
    ∀ i ∈ s, b i = 0 := by
  classical
  induction s using Finset.induction_on generalizing b with
  | empty => simp
  | @insert a s ha ih =>
    rw [card_insert_of_not_mem ha] at hm
    have q (i) (hi : i ∈ s) : x i ≠ x a := by
      intro e
      have eq := hinj i (mem_insert_of_mem hi) a (mem_insert_self a s) e
      exact ha (eq ▸ hi)
    let f : ι → ℝ := fun i => b i * (x i-x a)
    have h (j : ℕ) (hj : j < s.card) : ∑ i ∈ s, f i * x i ^ j = 0 := by
      have t := hm j (by omega)
      have u := hm (j+1) (by omega)
      rw [sum_insert ha] at t u
      calc
        _ = (∑ i ∈ s, b i * x i ^ (j+1)) - x a * (∑ i ∈ s, b i * x i ^ j) := by
          rw [Finset.mul_sum, ← sum_sub_distrib]
          apply sum_congr rfl
          intro i _
          dsimp [f]
          ring
        _ = 0 := by
          rw [pow_succ] at u
          linear_combination u - x a * t
    have hf := ih f (fun i hi j hj => hinj i (mem_insert_of_mem hi) j
       (mem_insert_of_mem hj)) h
    have hzero (i) (hi : i ∈ s) : b i = 0 :=
      (mul_eq_zero.mp (hf i hi)).resolve_right (sub_ne_zero.mpr (q i hi))
    intro i hi
    rcases mem_insert.mp hi with rfl|hh
    · have t := hm 0 (by omega)
      rw [sum_insert ha, sum_eq_zero (fun j hj => by rw [hzero j hj, zero_mul])] at t
      simpa using t
    · exact hzero i hh

theorem triangular (m a : ℕ → ℝ) (c : ℕ → ℕ → ℝ) (N : ℕ)
    (ha : ∀ j < N, a j ≠ 0)
    (h : ∀ j < N, a j * m j + ∑ k ∈ range j, c j k * m k = 0) :
    ∀ j < N, m j = 0 := by
  intro j
  induction j using Nat.strong_induction_on with
  | h j ih =>
    intro hj
    have e := h j hj
    rw [sum_eq_zero (fun k hk => by
      have ltj := mem_range.mp hk
      rw [ih k ltj (lt_trans ltj hj), mul_zero]), add_zero] at e
    exact (mul_eq_zero.mp e).resolve_left (ha j hj)

theorem independence (s : Finset ι) (x b : ι → ℝ)
    (hinj : ∀ i ∈ s, ∀ j ∈ s, x i = x j → i = j)
    (a : ℕ → ℝ) (c : ℕ → ℕ → ℝ)
    (ha : ∀ j < s.card, a j ≠ 0)
    (h : ∀ j < s.card, a j * (∑ i ∈ s, b i * x i ^ j) +
      ∑ k ∈ range j, c j k * (∑ i ∈ s, b i * x i ^ k) = 0) :
    ∀ i ∈ s, b i = 0 :=
  separate s x b hinj (triangular (fun j => ∑ i ∈ s, b i * x i ^ j) a c s.card ha h)

#print axioms separate
#print axioms triangular
#print axioms independence
end RingsMoments
