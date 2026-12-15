import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- Scalar spectral moments on a finite union of supports.
The extraction of moments from differentiated functions is analytic. -/
namespace DensitySpectrum

open Finset

def weighted (x : Finset ℝ) (w : ℝ → ℝ) (s : Finset ℝ) (k : ℕ) : ℝ :=
  ∑ t ∈ x, w t * t^k * ∏ a ∈ s, (t-a)

theorem addRoot (x s : Finset ℝ) (w : ℝ → ℝ) (k : ℕ)
    (b : ℝ) (hb : b ∉ s) :
    weighted x w (insert b s) k =
       weighted x w s (k+1) - b*weighted x w s k := by
  unfold weighted
  rw [mul_sum, ← sum_sub_distrib]
  apply sum_congr rfl
  intro t _
  rw [prod_insert hb, pow_succ]; ring

theorem vanishing (x : Finset ℝ) (w : ℝ → ℝ) (s : Finset ℝ) (k : ℕ)
    (h : ∀ j : ℕ, j ≤ k+s.card → ∑ t ∈ x, w t * t^j = 0) :
    weighted x w s k = 0 := by
  induction s using Finset.induction_on generalizing k with
  | empty => simpa [weighted] using h k (by simp)
  | @insert b s hb ih =>
    rw [addRoot x s w k b hb]
    rw [card_insert_of_not_mem hb] at h
    have a := ih (k+1) (by intro j hj; apply h; linarith)
    have b' := ih k (by intro j hj; apply h; linarith)
    rw [a,b',mul_zero,sub_zero]

theorem isolate (x : Finset ℝ) (w : ℝ → ℝ) (b : ℝ) (hb : b ∈ x) :
    weighted x w (x.erase b) 0 = w b * ∏ a ∈ x.erase b, (b-a) := by
  unfold weighted
  rw [sum_eq_single_of_mem b hb]
  · simp
  intro t ht hn
  rw [prod_eq_zero (mem_erase.mpr ⟨hn,ht⟩) (by simp),mul_zero]

theorem uniqueness (x : Finset ℝ) (w : ℝ → ℝ)
    (h : ∀ j : ℕ, j < x.card → ∑ t ∈ x, w t * t^j = 0)
    (b : ℝ) (hb : b ∈ x) : w b = 0 := by
  have hcard := card_erase_add_one hb
  have hv := vanishing x w (x.erase b) 0 (by intro j hj; apply h; linarith)
  rw [isolate x w b hb] at hv
  have nz : ∏ a ∈ x.erase b, (b-a) ≠ 0 := by
    apply prod_ne_zero_iff.mpr
    intro a ha
    exact sub_ne_zero.mpr (mem_erase.mp ha).1.symm
  exact (mul_eq_zero.mp hv).resolve_right nz

theorem multiplicities (x : Finset ℝ) (u v : ℝ → ℝ) (n : ℕ)
    (hn : x.card ≤ 2*n)
    (h : ∀ j : ℕ, j < 2*n → ∑ t ∈ x, u t * t^j = ∑ t ∈ x, v t * t^j)
    (b : ℝ) (hb : b ∈ x) : u b = v b := by
  apply sub_eq_zero.mp
  apply uniqueness x (fun t => u t - v t) _ b hb
  intro j hj
  simp only [sub_mul, sum_sub_distrib]
  exact sub_eq_zero.mpr (h j (lt_of_lt_of_le hj hn))

#print axioms addRoot
#print axioms vanishing
#print axioms isolate
#print axioms uniqueness
#print axioms multiplicities
end DensitySpectrum
