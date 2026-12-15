import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace PhaseDamping

/- Split a positive damping observable into contributions below and above
a cutoff, controlling both from the same concentration operator. -/
open Finset
variable {ι : Type*} (s : Finset ι) (p w g : ι → ℝ)

theorem sandwich (a : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hs : ∑ i ∈ s, p i = 1)
    (lo : ∀ i ∈ s, a*g i ≤ w i)
    (hi : ∀ i ∈ s, w i ≤ a + (1-a)*g i) :
    a * (∑ i ∈ s, p i*g i) ≤ (∑ i ∈ s, p i*w i) ∧
    (∑ i ∈ s, p i*w i) ≤ a+(1-a)*(∑ i ∈ s, p i*g i) := by
  constructor
  · rw [mul_sum]
    refine sum_le_sum ?_
    intro i h
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (lo i h) (hp i h)
  calc
    _ ≤ ∑ i ∈ s, p i * (a+(1-a)*g i) :=
      sum_le_sum fun i h => mul_le_mul_of_nonneg_left (hi i h) (hp i h)
    _ = ∑ i ∈ s, (p i*a+(1-a)*(p i*g i)) := by
      refine sum_congr rfl ?_
      intro i _
      ring
    _ = _ := by rw [sum_add_distrib, ← sum_mul, hs, one_mul, ← mul_sum]

theorem high_sheet (a l s : ℝ) (ha : a ≤ 1) (hl : l ≤ 1/2)
    (h : s^2 ≤ a+(1-a)*l) : s^2 ≤ 1-(1-a)/2 := by
  nlinarith

theorem low_sheet (a l s e : ℝ) (ha : 0 ≤ a) (hl : 1-e ≤ l)
    (h : a*l ≤ s^2) : a-a*e ≤ s^2 := by
  nlinarith

theorem strict_all (b m x : ℝ) (hb : 0 < b) (hm : m < 1)
    (h : x^2 ≤ 1-b*(1-m^2)) (hm0 : 0 ≤ m) : x < 1 := by
  have hpos : 0 < 1-m^2 := by nlinarith
  nlinarith [mul_pos hb hpos]

theorem damping_gap (a δ : ℝ) (ha : 0 ≤ a) (hu : a ≤ 1)
    (hd : 0 ≤ δ) :
    a*(1-δ) ≤ a ∧ a ≤ a+(1-a)*δ ∧
    a+(1-a)*δ-a*(1-δ) = δ := by
  constructor
  · nlinarith
  exact ⟨by nlinarith, by ring⟩

#print axioms sandwich
#print axioms high_sheet
#print axioms low_sheet
#print axioms strict_all
#print axioms damping_gap
end PhaseDamping
