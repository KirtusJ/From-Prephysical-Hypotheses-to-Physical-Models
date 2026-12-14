import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Weighted allocation with a capacity. Application: w is decreasing,
   cap is the exponential majorant, the comparator fills k ≥ K. -/
namespace WeightedTail
open MeasureTheory

theorem fill {α : Type} [MeasurableSpace α] (μ : Measure α) (x y w : α → ℝ)
    (ix : Integrable x μ) (iy : Integrable y μ)
    (iwx : Integrable (fun k => w k * x k) μ)
    (iwy : Integrable (fun k => w k * y k) μ)
    {c : ℝ} (hc : 0 < c)
    (order : ∀ k, 0 ≤ (w k-c)*(x k-y k))
    (cost : (∫ k, w k*x k ∂μ) ≤ (∫ k, w k*y k ∂μ)) :
    (∫ k, x k ∂μ) ≤ (∫ k, y k ∂μ) := by
  have h : (∫ k, c*x k - c*y k ∂μ) ≤ (∫ k, w k*x k - w k*y k ∂μ) := by
    apply integral_mono ((ix.const_mul c).sub (iy.const_mul c)) (iwx.sub iwy)
    intro k
    change c*x k - c*y k ≤ w k*x k - w k*y k
    linarith only [order k]
  rw [integral_sub (ix.const_mul c) (iy.const_mul c),
      integral_sub iwx iwy,integral_const_mul,integral_const_mul] at h
  by_contra hn
  have b := mul_lt_mul_of_pos_left (lt_of_not_ge hn) hc
  linarith only [cost,h,b]

theorem order {x w : ℝ → ℝ} (cap : ℝ → ℝ) (K : ℝ)
    (nn : ∀ k, 0 ≤ x k) (bd : ∀ k, x k ≤ cap k) (mono : Antitone w) (k : ℝ) :
    0 ≤ (w k-w K)*(x k-(if K ≤ k then cap k else 0)) := by
  by_cases s : K ≤ k
  · rw [if_pos s]
    exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr (mono s)) (sub_nonpos.mpr (bd k))
  · rw [if_neg s,sub_zero]
    exact mul_nonneg (sub_nonneg.mpr (mono (le_of_not_ge s))) (nn k)

#print axioms fill
#print axioms order
end WeightedTail
