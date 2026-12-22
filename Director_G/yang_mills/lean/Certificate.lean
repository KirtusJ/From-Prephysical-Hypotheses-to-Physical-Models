import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Selected finite and Hilbert space steps in the spectral gap study.
The real-valued data below are arbitrary. These lemmas do not formalize
the infinite-volume limit or supply a conditional mixing estimate.
-/

namespace SpectralWindow
open Finset

/-- A positive weighted observation of a pointwise inequality. -/
theorem average_le {ι : Type*} [Fintype ι] (p f g : ι → ℝ)
    (hp : ∀ i, 0 ≤ p i) (h : ∀ i, f i ≤ g i) :
    ∑ i, p i * f i ≤ ∑ i, p i * g i := by
  exact sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (h i) (hp i))

/-- Finite-measure version of the upper dual certificate.
The pointwise bounds come from the spectral kernel. -/
theorem interval_mass {ι κ : Type*} [Fintype ι] [Fintype κ]
    (p w K : ι → ℝ) (q J : κ → ℝ) (B C δ : ℝ)
    (p0 : ∀ i, 0 ≤ p i) (q0 : ∀ j, 0 ≤ q j)
    (pt : ∑ i, p i = 1) (qt : ∑ j, q j = 1)
    (c : 0 < C)
    (low : ∀ i, C * w i ≤ K i + B)
    (high : ∀ j, J j ≤ B)
    (data : ∑ i, p i * K i - ∑ j, q j * J j ≤ δ) :
    ∑ i, p i * w i ≤ (2 * B + δ) / C := by
  have h₁ := average_le p (fun i => C * w i) (fun i => K i + B) p0 low
  have h₂ := average_le q J (fun _ => B) q0 high
  have move : (∑ i, p i * (C * w i)) = (∑ i, p i * w i) * C := by
    rw [sum_mul]
    apply sum_congr rfl
    intro i _
    ring
  simp only [move, mul_add, sum_add_distrib, ← sum_mul, pt, one_mul] at h₁
  rw [← sum_mul, qt, one_mul] at h₂
  apply (le_div_iff₀ c).mpr
  linarith

/-- The two masses and both transforms after a shared padding atom.
Here p,n are the positive and negative transforms and z is the padding reading. -/
theorem pad_pair (m n M ε ρ x p r z : ℝ) (h : m = 1 + n)
    (h₀ : 0 < M) (big : m ≤ M) (budget : 2 * ρ ≤ M * ε)
    (herr : |x - (p - r)| ≤ 2 * ρ) :
    0 ≤ M - m ∧
    (1 + n + (M - m)) / M = 1 ∧
    (m + (M - m)) / M = 1 ∧
    |(x + r + (M - m)*z)/M - (p + (M - m)*z)/M| ≤ ε := by
  refine ⟨sub_nonneg.mpr big, ?_, ?_, ?_⟩
  · rw [← h, add_sub_cancel, div_self h₀.ne']
  · rw [add_sub_cancel, div_self h₀.ne']
  · rw [← sub_div, add_sub_add_right_eq_sub, abs_div, abs_of_pos h₀]
    apply (div_le_iff₀ h₀).mpr
    rw [show x + r - p = x - (p - r) by ring, mul_comm ε]
    exact herr.trans budget

/-- The local-to-global loss computation for a four-dimensional patch.
λ = 1/16 when ρ = 1/4. -/
theorem patch_positive :
    (0 : ℝ) < ((1 - 2*(1/4))^4 - (81 - (3-2/4096)^4)) := by
  norm_num

/-- A per-step conditional variance bound gives an explicit contraction.
v is the variance of a conditional expectation and w the total variance. -/
theorem step_bound {v w K : ℝ} (hk : 0 ≤ K)
    (h : v ≤ K * (w - v)) : v ≤ (K / (1 + K)) * w := by
  rw [div_mul_eq_mul_div]
  apply (le_div_iff₀ (by linarith : 0 < 1 + K)).mpr
  linarith

/-- The scalar part of the detectability estimate after summation. -/
theorem sweep {g D input output : ℝ} (hg : 0 < g)
    (h : g * output ≤ D^2 * (input - output)) :
    output ≤ D^2 / (D^2 + g) * input := by
  rw [div_mul_eq_mul_div]
  apply (le_div_iff₀ (by nlinarith [sq_nonneg D] : 0 < D^2 + g)).mpr
  linarith

end SpectralWindow

#print axioms SpectralWindow.interval_mass
#print axioms SpectralWindow.pad_pair
#print axioms SpectralWindow.patch_positive
#print axioms SpectralWindow.step_bound
#print axioms SpectralWindow.sweep
