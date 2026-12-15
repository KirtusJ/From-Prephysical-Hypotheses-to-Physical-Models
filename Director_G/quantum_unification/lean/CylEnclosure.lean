import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Positivity

namespace CylEnclosure

/- One-sided coefficient enclosures after replacing the individual jump
   energies by lattice values. Includes outward errors in the recurrence. -/
open Finset

noncomputable def step (w x : ℕ → ℝ) (n : ℕ) :=
    ∑ j ∈ range n, (↑j+1)*w (j+1)*x (n-1-j)

theorem step_mono {w z x y : ℕ → ℝ} (n : ℕ) (hw : ∀ i, 0 ≤ w i)
    (hx : ∀ i, 0 ≤ x i) (hz : ∀ i, w i ≤ z i) (hy : ∀ i<n, x i ≤ y i) :
    step w x n ≤ step z y n := by
  unfold step
  apply sum_le_sum
  intro j hj
  have hj' := mem_range.mp hj
  have hj'' : 0≤(j:ℝ)+1 := by positivity
  exact mul_le_mul (mul_le_mul_of_nonneg_left (hz _) hj'')
    (hy _ (by omega)) (hx _) (mul_nonneg hj'' ((hw _).trans (hz _)))

theorem law_mono {w z x y : ℕ → ℝ}
    (hw : ∀ i, 0 ≤ w i) (hx : ∀ i, 0 ≤ x i) (hz : ∀ i, w i ≤ z i)
    (start : x 0 ≤ y 0)
    (h1 : ∀ n : ℕ, n>0 → (n:ℝ)*x n ≤ step w x n)
    (h2 : ∀ n : ℕ, n>0 → step z y n ≤ (n:ℝ)*y n) (n : ℕ) : x n ≤ y n := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases hn : n=0
    · exact hn.symm ▸ start
    have hp := Nat.pos_of_ne_zero hn
    apply le_of_mul_le_mul_left _ (Nat.cast_pos.mpr hp : 0<(n:ℝ))
    exact (h1 n hp).trans ((step_mono n hw hx hz ih).trans (h2 n hp))

noncomputable def scaled (cost x : ℕ → ℝ) (n : ℕ) := 1 - ∑ j ∈ range n, (1-cost j)*x j

theorem bracket {x y f : ℕ → ℝ} (n : ℕ) (h : ∀ j<n, x j ≤ y j)
    (hc : ∀ j<n, f j ≤ 1) : scaled f y n ≤ scaled f x n := by
  apply sub_le_sub_left
  apply sum_le_sum
  intro i hi
  exact mul_le_mul_of_nonneg_left (h i (mem_range.mp hi))
    (sub_nonneg.mpr (hc i (mem_range.mp hi)))

theorem shift {x f g : ℕ → ℝ} (n : ℕ) (h : ∀ j<n, f j ≤ g j)
    (hx : ∀ j<n, 0 ≤ x j) : scaled f x n ≤ scaled g x n := by
  apply sub_le_sub_left
  apply sum_le_sum
  intro i hi
  exact mul_le_mul_of_nonneg_right (sub_le_sub_left (h i (mem_range.mp hi)) 1)
    (hx i (mem_range.mp hi))

theorem kernel (s a t : ℝ) :
    (a-t)^3 = (a^3 - 3*a*s^2) + (s^2-3*a^2)*t + (3*a-t)*(s^2+t^2) := by ring

#print axioms step_mono
#print axioms law_mono
#print axioms bracket
#print axioms shift
#print axioms kernel
end CylEnclosure
