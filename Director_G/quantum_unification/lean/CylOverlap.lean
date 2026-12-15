import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity

namespace CylOverlap

/- Modewise scalar factor in the damped Weyl translation and a
   finite-operator Schur estimate. -/
open Finset

theorem shift (u t v : ℝ) :
    let d := t*u/(1+t^2);
    d+t^2*(v+d) = t*(u+t*v) := by
  dsimp
  field_simp
  ring

theorem normal (u t v : ℝ) :
    let d := t*u/(1+t^2);
    -(u^2)/2-u*(t*v) =
     -u^2*(1-t^2)/(2*(1+t^2))-d^2-d*v-d*(t^2*(v+d)) := by
  dsimp
  field_simp
  ring

theorem positive (u t : ℝ) (hu : u ≠ 0) (ht : t^2<1) :
    0 < u^2*(1-t^2)/(2*(1+t^2)) :=
  div_pos (mul_pos (sq_pos_of_ne_zero hu) (sub_pos.mpr ht)) (by positivity)

variable {J : Type*} [Fintype J]

theorem rows (a : J → J → ℝ) (K : ℝ)
    (h : ∀ i, ∑ j, a i j ≤ K) (u : J → ℝ) :
    ∑ i, ∑ j, a i j * (u i)^2 ≤ K * ∑ i, u i ^ 2 := by
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  rw [← sum_mul]
  exact mul_le_mul_of_nonneg_right (h i) (sq_nonneg _)

theorem schur (a : J → J → ℝ) (K : ℝ) (nn : ∀ i j, 0 ≤ a i j)
    (sym : ∀ i j, a i j = a j i) (h : ∀ i, ∑ j, a i j ≤ K) (u : J → ℝ) :
    ∑ i, ∑ j, a i j * (u i*u j) ≤ K * ∑ i, u i ^ 2 := by
  have h1 : 2*(∑ i, ∑ j, a i j * (u i*u j)) ≤
        (∑ i, ∑ j, a i j * (u i)^2) + (∑ i, ∑ j, a j i * (u j)^2) := by
    rw [mul_sum,← sum_add_distrib]
    apply sum_le_sum
    intro i _
    rw [mul_sum,← sum_add_distrib]
    apply sum_le_sum
    intro j _
    rw [sym j i]
    nlinarith only [mul_nonneg (nn i j) (sq_nonneg (u i-u j))]
  have h2 := rows a K h u
  have h3 : (∑ i, ∑ j, a j i * (u j)^2) = (∑ i, ∑ j, a i j * (u i)^2) :=
    sum_comm
  linarith only [h1,h2,h3]

theorem finish (x y k : ℝ) (hk : 0 ≤ k) (h1 : x^2 ≤ k*y)
    (h2 : y≤x) : x≤k := by
  by_contra! h
  nlinarith only [h1,mul_le_mul_of_nonneg_left h2 hk,mul_lt_mul_of_pos_right h (lt_of_le_of_lt hk h)]

#print axioms shift
#print axioms normal
#print axioms positive
#print axioms rows
#print axioms schur
#print axioms finish
end CylOverlap
