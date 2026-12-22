import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Patching in an arbitrary real Hilbert pre-space.
u i represents Q_i f. The patch hypothesis is the already averaged
quadratic-form bound. Symmetric row losses are computed separately.
-/
namespace Patch
open Finset
open scoped RealInnerProductSpace
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {ι : Type*} [Fintype ι]

theorem pair_loss (u v : E) :
    -(‖u‖^2 + ‖v‖^2) ≤ 2 * ⟪u,v⟫ := by
  have h := sq_nonneg ‖u + v‖
  rw [norm_add_sq_real] at h
  linarith

theorem charge_rows (f : ι → ℝ) (loss : ι → ι → ℝ) (δ : ℝ)
    (hsymm : ∀ i j, loss i j = loss j i)
    (hrow : ∀ i, ∑ j, loss i j = δ) :
    (∑ i, ∑ j, loss i j * (f i + f j)) = 2 * δ * ∑ i, f i := by
  have first : (∑ i, ∑ j, loss i j * f i) = δ * ∑ i, f i := by
    simp only [← Finset.sum_mul, hrow, Finset.mul_sum]
  have second : (∑ i, ∑ j, loss i j * f j) = δ * ∑ i, f i := by
    rw [sum_comm]
    refine Eq.trans ?_ first
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro j _
    rw [hsymm j i]
  simp only [mul_add, sum_add_distrib, first, second]
  ring

theorem square_patch (u : ι → E) (a loss : ι → ι → ℝ) (δ l : ℝ)
    (ha : ∀ i j, a i j ≤ 1) (h0 : ∀ i j, 0 ≤ loss i j)
    (hsymm : ∀ i j, loss i j = loss j i)
    (hrow : ∀ i, ∑ j, loss i j = δ)
    (near_or_commute : ∀ i j, loss i j = 1 - a i j ∨ 0 ≤ ⟪u i, u j⟫)
    (patches : l * (∑ i, ‖u i‖^2) ≤ ∑ i, ∑ j, a i j * ⟪u i, u j⟫) :
    (l - δ) * (∑ i, ‖u i‖^2) ≤ ‖∑ i, u i‖^2 := by
  have pair (i j : ι) : 2 * (a i j * ⟪u i, u j⟫) ≤
        2 * ⟪u i, u j⟫ + loss i j * (‖u i‖^2 + ‖u j‖^2) := by
    rcases near_or_commute i j with h | h
    · have key := mul_le_mul_of_nonneg_left (pair_loss (u i) (u j)) (h0 i j)
      rw [h] at key ⊢
      linarith
    · have key := mul_le_mul_of_nonneg_right (ha i j) h
      have cost := mul_nonneg (h0 i j) (add_nonneg (sq_nonneg ‖u i‖) (sq_nonneg ‖u j‖))
      linarith
  have all := sum_le_sum (s := univ) (fun i _ =>
    sum_le_sum (s := univ) (fun j _ => pair i j))
  have charged := charge_rows (fun i => ‖u i‖^2) loss δ hsymm hrow
  simp only [sum_add_distrib, ← Finset.mul_sum] at all
  rw [charged] at all
  have gram : (∑ i, ∑ j, ⟪u i, u j⟫) = ‖∑ i, u i‖^2 := by
    simp only [← inner_sum, ← sum_inner, real_inner_self_eq_norm_sq]
  rw [gram] at all
  linarith

end Patch
#print axioms Patch.square_patch
