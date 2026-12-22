import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.InnerProductSpace.Basic

/-!
Finite spectral readout. x_i is exp(-s E_i). The difference of two
moments removes x = 1, and x = 0. No diagonalization is assumed proved.
-/
namespace MovingBand
open Finset
variable {ι : Type*} [Fintype ι]

noncomputable def inside (a x : ℝ) : ℝ := if a ≤ x ∧ x ≤ 1-a then 1 else 0

theorem kernel_le (a x : ℝ) (ha : 0 ≤ a) (h1 : x ≤ 1) :
    x - x*x ≤ a + inside a x := by
  unfold inside
  split
  · nlinarith [sq_nonneg x]
  · rename_i h
    by_cases h' : a ≤ x
    · have hh : 1-a < x := lt_of_not_ge (fun k => h ⟨h', k⟩)
      nlinarith [sq_nonneg (1-x)]
    · have hh := lt_of_not_ge h'
      nlinarith [sq_nonneg x]

theorem mass_in_band (p x : ι → ℝ) (δ : ℝ)
    (hδ : 0 < δ) (hp : ∀ i, 0 ≤ p i)
    (hm : ∑ i, p i ≤ 1)
    (hx1 : ∀ i, x i ≤ 1)
    (hs : δ ≤ (∑ i, p i * x i) - ∑ i, p i * (x i * x i)) :
    3 * δ / 4 ≤ ∑ i, p i * inside (δ/4) (x i) := by
  have ha : 0 ≤ δ/4 := by linarith
  have he : δ ≤ ∑ i, (p i * (δ/4) + p i * inside (δ/4) (x i)) := by
    apply hs.trans
    rw [← sum_sub_distrib]
    apply sum_le_sum
    intro i _
    rw [← mul_sub, ← mul_add]
    exact mul_le_mul_of_nonneg_left (kernel_le _ _ ha (hx1 i)) (hp i)
  rw [sum_add_distrib, ← sum_mul] at he
  have h := mul_le_mul_of_nonneg_right hm ha
  linarith

/-- If two Gaussian covariances differ by d and both transfers are
within e, the nontrivial difference is at least d - 2 e. -/
theorem signal (a b x y d e : ℝ)
    (h : d ≤ a - b) (ha : a - x ≤ e) (hb : y - b ≤ e) :
    d - 2 * e ≤ x - y := by linarith
#print axioms kernel_le
#print axioms mass_in_band
#print axioms signal
end MovingBand
