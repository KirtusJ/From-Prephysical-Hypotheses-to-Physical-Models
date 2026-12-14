import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace WidthBudget
open Finset

-- x = (n-1)/n. The envelope and the raw entries here are already raised to d.
theorem step (n x a b r : ℝ) (d : ℕ)
    (hn : 1 ≤ n) (hx : 0 ≤ x) (h : n*x = n-1)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : x ^ d * b ≤ a)
    (hr : r ≤ max b (x^2*a)) :
    (n+1)*r ≤ (n-1)*a + (d+2)*b := by
  have h1 : x ≤ 1 := by nlinarith
  rcases le_max_iff.mp hr with small | big
  · have t := one_add_mul_le_pow (a:=x-1) (by linarith) (d+1)
    rw [show 1+(x-1)=x by ring,Nat.cast_add,Nat.cast_one] at t
    have hn0 : 0 ≤ n := by linarith
    have l : n-1-(d:ℝ) ≤ n*x^(d+1) := by
      calc
        _ = n*(1+((d:ℝ)+1)*(x-1)) := by linear_combination -((d:ℝ)+1)*h
        _ ≤ _ := mul_le_mul_of_nonneg_left t hn0
    have u : (n-1-(d:ℝ))*b ≤ (n-1)*a := by
      calc
        _ ≤ n*x^(d+1)*b := mul_le_mul_of_nonneg_right l hb
        _ = (n-1)*(x^d*b) := by rw [← h,pow_succ]; ring
        _ ≤ _ := mul_le_mul_of_nonneg_left hs (by linarith)
    linarith [mul_le_mul_of_nonneg_left small (show 0 ≤ n+1 by linarith)]
  · have hg : (n+1)*x^2 ≤ n-1 := by
      nlinarith [mul_nonneg (sub_nonneg.mpr h1) hx,congrArg (· * x) h]
    have hg' := mul_le_mul_of_nonneg_right hg ha
    have hk := mul_le_mul_of_nonneg_left big (show 0 ≤ n+1 by linarith)
    linarith [show 0 ≤ ((d:ℝ)+2)*b by positivity]

theorem forward (a b : ℕ → ℝ) (K : ℝ) (ha : ∀ j, 0 ≤ a j)
    (he : ∀ j : ℕ, ((j:ℝ)+2)*a (j+1) ≤ j*a j + K*b (j+1)) (m : ℕ) :
    ∑ i ∈ range m, a (i+1) ≤ K * ∑ i ∈ range m, b (i+1) := by
  suffices h : ∑ i ∈ range m, a (i+1) + (m:ℝ)*a m ≤ K * ∑ i ∈ range m, b (i+1) by
    exact le_trans (le_add_of_nonneg_right (mul_nonneg (Nat.cast_nonneg m) (ha _))) h
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ,sum_range_succ,Nat.cast_succ]
    linarith [he m]

theorem power_gap (x y : ℝ) (hy : 0 ≤ y) (h : y ≤ x) (k : ℕ) :
    x^(k+1) - y^(k+1) ≤ ((k:ℝ)+1)*(x-y)*x^k := by
  induction k with
  | zero => simp
  | succ k ih =>
    have p := mul_le_mul_of_nonneg_left ih (hy.trans h)
    have q := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hy h (k+1)) (sub_nonneg.mpr h)
    rw [Nat.cast_succ]
    simp only [pow_succ] at p q ⊢
    linarith

theorem tail_step (x y n : ℝ) (hy : 0 ≤ y) (h : y ≤ x) (hn : 0 ≤ n) (k : ℕ) :
    x^(k+1) + 2*(n-1)*x^(k+1) ≤ 2*n*y^(k+1) + (2*((k:ℝ)+1)*n*(x-y))^(k+1) := by
  let z := 2*((k:ℝ)+1)*n*(x-y)
  have hx : 0 ≤ x := hy.trans h
  have hz : 0 ≤ z := by unfold z; have := sub_nonneg.mpr h; positivity
  have p : 2*n*(x^(k+1)-y^(k+1)) ≤ z*x^k := by
    unfold z
    linarith [mul_le_mul_of_nonneg_left (power_gap x y hy h k) (show 0 ≤ 2*n by positivity)]
  change _ ≤ 2*n*y^(k+1) + z^(k+1)
  rcases le_total z x with l | l
  · have r := mul_le_mul_of_nonneg_right l (pow_nonneg hx k)
    linarith [pow_succ x k, pow_nonneg hz (k+1)]
  · have r := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx l k) hz
    linarith [pow_succ z k,pow_nonneg hx (k+1)]

theorem backward (a b : ℕ → ℝ) (he : ∀ j,
    a j + 2*j*a j ≤ 2*((j:ℝ)+1)*a (j+1) + b j) (m : ℕ) :
    ∑ i ∈ range m, a i ≤ 2*m*a m + ∑ i ∈ range m, b i := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ,sum_range_succ,Nat.cast_succ]
    linarith [he m]

theorem tails (w : ℕ → ℝ) (hw : ∀ j, 0 ≤ w j) (hd : ∀ j, w (j+1) ≤ w j)
    (K n : ℕ) (hz : w n = 0) :
    ∑ j ∈ range n, (w j)^(K+1) ≤
      ∑ j ∈ range n, (2*((K:ℝ)+1)*(j+1)*(w j-w (j+1)))^(K+1) := by
  have h := backward (fun j => (w j)^(K+1))
    (fun j => (2*((K:ℝ)+1)*(j+1)*(w j-w (j+1)))^(K+1))
    (fun j => by
      simpa using tail_step (w j) (w (j+1)) ((j:ℝ)+1) (hw _) (hd _) (by positivity) K) n
  simpa [hz] using h

#print axioms tails
#print axioms step
#print axioms forward
#print axioms power_gap
#print axioms tail_step
#print axioms backward
end WidthBudget
