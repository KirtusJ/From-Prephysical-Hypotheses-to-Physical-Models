import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.InnerProductSpace.Basic

namespace WardBound

/- An orthogonal family of centered product vectors for disjoint mass filters.
The Hilbert space may be the realification of a complex one. -/
open scoped InnerProductSpace
open Finset

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {ι : Type*} (s : Finset ι) (x : ι → E) (v : E) (a d : ι → ℝ)

theorem diagonal (ho : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ⟪x i, x j⟫_ℝ = 0) :
    ‖∑ i ∈ s, a i • x i‖ ^ 2 = ∑ i ∈ s, a i ^ 2 * ‖x i‖ ^ 2 := by
  classical
  rw [← real_inner_self_eq_norm_sq, sum_inner]
  refine sum_congr rfl ?_
  intro i hi
  rw [inner_sum, sum_eq_single i]
  · rw [real_inner_smul_left, real_inner_smul_right, real_inner_self_eq_norm_sq]
    ring
  · intro j hj hji
    rw [real_inner_smul_left, real_inner_smul_right, ho i hi j hj (Ne.symm hji)]
    ring
  · intro h
    exact (h hi).elim

theorem linear_term (hd : ∀ i ∈ s, d i = 2 * ⟪x i, v⟫_ℝ) :
    2 * ⟪∑ i ∈ s, a i • x i, v⟫_ℝ = ∑ i ∈ s, a i * d i := by
  rw [sum_inner, mul_sum]
  refine sum_congr rfl ?_
  intro i hi
  rw [real_inner_smul_left, hd i hi]
  ring

theorem dual (y : E) (hy : ‖y‖ ^ 2 = 2 * ⟪y, v⟫_ℝ) :
    ‖y‖ ^ 2 ≤ 4 * ‖v‖ ^ 2 := by
  nlinarith [real_inner_le_norm y v, sq_nonneg (‖y‖ - 2 * ‖v‖)]

theorem weighted_bessel (ho : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ⟪x i, x j⟫_ℝ = 0)
    (hne : ∀ i ∈ s, 0 < ‖x i‖)
    (hd : ∀ i ∈ s, d i = 2 * ⟪x i, v⟫_ℝ) :
    ∑ i ∈ s, d i ^ 2 / ‖x i‖ ^ 2 ≤ 4 * ‖v‖ ^ 2 := by
  let b := fun i => d i / ‖x i‖ ^ 2
  let y := ∑ i ∈ s, b i • x i
  have hy : ‖y‖ ^ 2 = ∑ i ∈ s, d i ^ 2 / ‖x i‖ ^ 2 := by
    rw [show y = ∑ i ∈ s, b i • x i from rfl, diagonal s x b ho]
    refine sum_congr rfl ?_
    intro i hi
    dsimp [b]
    have hp := (hne i hi).ne'
    field_simp
    ring
  rw [← hy]
  apply dual
  rw [hy, show y = ∑ i ∈ s, b i • x i from rfl, linear_term s x v b d hd]
  refine sum_congr rfl ?_
  intro i _
  dsimp [b]
  ring

theorem finite_floor (ho : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ⟪x i, x j⟫_ℝ = 0)
    (hne : ∀ i ∈ s, 0 < ‖x i‖)
    (hd : ∀ i ∈ s, d i = 2 * ⟪x i, v⟫_ℝ)
    (hsize : ∀ i ∈ s, ‖x i‖ ^ 2 ≤ 2)
    (c : ℝ) (hc : 0 ≤ c) (hl : ∀ i ∈ s, c ≤ d i) :
    (s.card : ℝ) * c ^ 2 ≤ 8 * ‖v‖ ^ 2 := by
  have hlower : ∑ _i ∈ s, c ^ 2 / 2 ≤ ∑ i ∈ s, d i ^ 2 / ‖x i‖ ^ 2 := by
    refine sum_le_sum ?_
    intro i hi
    rw [div_le_div_iff₀ (by norm_num : (0:ℝ) < 2) (pow_pos (hne i hi) 2)]
    have h0 := mul_le_mul_of_nonneg_left (hsize i hi) (sq_nonneg c)
    nlinarith [hl i hi]
  rw [sum_const, nsmul_eq_mul] at hlower
  linarith [weighted_bessel s x v d ho hne hd]

#print axioms diagonal
#print axioms linear_term
#print axioms dual
#print axioms weighted_bessel
#print axioms finite_floor
end WardBound
