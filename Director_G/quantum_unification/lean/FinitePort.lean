import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Quantitative interpolation on separated complex displacements.
   The decoder can have vector-valued output. -/
namespace FinitePort
open Finset
variable {I E : Type} [Fintype I] [DecidableEq I]
  [NormedAddCommGroup E] [NormedSpace ℂ E]

noncomputable def filtered (z : I → ℂ) (v : I → E) (s : Finset I) (j : ℕ) :=
  ∑ i, (z i ^ j * ∏ l ∈ s, (z i - z l)) • v i

theorem recurrence (z : I → ℂ) (v : I → E) {s : Finset I}
    {k : I} (hk : k ∉ s) (j : ℕ) :
    filtered z v (insert k s) j = filtered z v s (j+1) - z k • filtered z v s j := by
  unfold filtered
  rw [smul_sum,← sum_sub_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [prod_insert hk,smul_smul,← sub_smul]
  congr 1
  ring

theorem propagated (z : I → ℂ) (v : I → E) {ε : ℝ}
    (hs : ∀ j : ℕ, j < Fintype.card I → ‖∑ i, z i ^ j • v i‖ ≤ ε)
    (s : Finset I) (j : ℕ) (h : j+s.card < Fintype.card I) :
    ‖filtered z v s j‖ ≤ ε * ∏ l ∈ s, (1+‖z l‖) := by
  induction s using Finset.induction_on generalizing j with
  | empty => simpa [filtered] using hs j (by simpa using h)
  | @insert k s hk ih =>
    rw [card_insert_of_not_mem hk] at h
    rw [recurrence z v hk,prod_insert hk]
    refine (norm_sub_le _ _).trans ?_
    rw [norm_smul]
    exact (add_le_add (ih (j+1) (by omega))
      (mul_le_mul_of_nonneg_left (ih j (by omega)) (norm_nonneg _))).trans (by exact le_of_eq (by ring))

theorem selected (z : I → ℂ) (v : I → E) {ε : ℝ}
    (hs : ∀ j : ℕ, j < Fintype.card I → ‖∑ i, z i ^ j • v i‖ ≤ ε) (i : I) :
    ‖∏ l ∈ univ.erase i, (z i - z l)‖ * ‖v i‖ ≤
      ε * ∏ l ∈ univ.erase i, (1+‖z l‖) := by
  have h := propagated z v hs (univ.erase i) 0 (by
    have := card_erase_add_one (mem_univ i)
    rw [card_univ] at this
    omega)
  unfold filtered at h
  rw [sum_eq_single i, pow_zero, one_mul, norm_smul] at h
  · exact h
  · intro k _ hki
    rw [prod_eq_zero (mem_erase.mpr ⟨hki,mem_univ k⟩) (sub_self (z k)),mul_zero,zero_smul]
  · simp

theorem rigid {z : I → ℂ} (hz : Function.Injective z)
    (v : I → E) (hs : ∀ j : ℕ, j < Fintype.card I → ∑ i, z i ^ j • v i = 0) :
    v = 0 := by
  funext i
  have h := selected z v (ε := 0) (fun j hj => by rw [hs j hj,norm_zero]) i
  rw [zero_mul] at h
  have hp : 0 < ‖∏ l ∈ univ.erase i, (z i - z l)‖ := by
    apply norm_pos_iff.mpr
    refine prod_ne_zero_iff.mpr fun l hl => sub_ne_zero.mpr ?_
    exact fun he => (mem_erase.mp hl).1 (hz he).symm
  exact norm_eq_zero.mp (le_antisymm (nonpos_of_mul_nonpos_right h hp) (norm_nonneg _))

#print axioms recurrence
#print axioms propagated
#print axioms selected
#print axioms rigid
end FinitePort
