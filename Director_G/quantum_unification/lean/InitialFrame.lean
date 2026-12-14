import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace InitialFrame
open Finset

variable {I : Type} [Fintype I]

omit [Fintype I] in
theorem momentum (h : I → ℝ) (pos : ∀ i, 0 < h i) (p : ℝ) (d : I → ℝ) :
    ∀ i, h i * (-(p * d i) / h i) + p * d i = 0 := by
  intro i
  have ne := (pos i).ne'
  field_simp
  ring

theorem energy (h : I → ℝ) (q : I → ℝ) (p g A b : ℝ) (ha : 0 < A)
    (room : (∑ i, h i * (q i)^2) + p^2 + g < A*b^2) :
    ∃ v : ℝ, 0 < v ∧ A*v^2 + (∑ i, h i * (q i)^2) + p^2 + g = A*b^2 := by
  let n := A*b^2 - ((∑ i, h i * (q i)^2) + p^2 + g)
  have hn : 0 < n := sub_pos.mpr room
  refine ⟨Real.sqrt (n / A), Real.sqrt_pos.2 (div_pos hn ha), ?_⟩
  rw [Real.sq_sqrt (div_pos hn ha).le, mul_div_cancel₀ _ ha.ne']
  unfold n
  ring

theorem energy_flow (h : I → ℝ) (q : I → ℝ) (p g A b v : ℝ)
    (nh : ∀ i, 0 ≤ h i) (ng : 0 ≤ g) (ha : 0 < A) (hb : 0 < b) (hv : 0 < v)
    (eq : A*v^2 + (∑ i, h i * (q i)^2) + p^2 + g = A*b^2) :
    0 ≤ b-v ∧ b-v ≤ ((∑ i, h i * (q i)^2) + p^2 + g)/(A*b) := by
  have hz : 0 ≤ ∑ i, h i * (q i)^2 :=
    sum_nonneg fun i _ => mul_nonneg (nh i) (sq_nonneg _)
  have hh : A * v^2 ≤ A * b^2 := by nlinarith
  have hvb : v ≤ b := by nlinarith [(mul_le_mul_left ha).mp hh]
  refine ⟨by linarith, ?_⟩
  rw [le_div_iff₀ (mul_pos ha hb)]
  nlinarith [mul_nonneg (mul_pos ha hv).le (sub_nonneg.mpr hvb)]

theorem flow_bound {J : Type} [Fintype J] (a : I → ℝ) (b : J → I → ℝ) :
    (∑ j, (∑ i, a i * b j i)^2) ≤
       (((∑ i, (a i)^2) + ∑ j, ∑ i, (b j i)^2) / 2)^2 := by
  let A := ∑ i, (a i)^2
  let B := ∑ j, ∑ i, (b j i)^2
  have c : (∑ j, (∑ i, a i * b j i)^2) ≤ A * B := by
    unfold B
    rw [mul_sum]
    exact sum_le_sum fun j _ => sum_mul_sq_le_sq_mul_sq univ a (b j)
  exact c.trans (by change A * B ≤ ((A+B)/2)^2; nlinarith [sq_nonneg (A-B)])

#print axioms flow_bound
#print axioms momentum
#print axioms energy
#print axioms energy_flow
end InitialFrame
