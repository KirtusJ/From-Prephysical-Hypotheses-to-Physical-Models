import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Push

namespace CylHistory

/- The degree 2n condition gives vanishing mixed Gram entries between
   different first-time labels. The remaining columns are arbitrary. -/
open scoped InnerProductSpace
open Finset
variable {T V J : Type*} [Fintype T] [Fintype J]
variable [NormedAddCommGroup V] [InnerProductSpace ℂ V]

theorem component (v : T → V) (i : T)
    (h : ∀ j, j ≠ i → ⟪v i,v j⟫_ℂ = 0) :
    ⟪v i,∑ j, v j⟫_ℂ = ⟪v i,v i⟫_ℂ := by
  rw [inner_sum]
  exact sum_eq_single i (fun j _ hj => h j hj)
    (fun hn => (hn (mem_univ _)).elim)

theorem complete (v : T → V) (h : ∀ i j, i ≠ j → ⟪v i,v j⟫_ℂ = 0)
    (cancel : ∑ i, v i = 0) (i : T) : v i = 0 := by
  apply (inner_self_eq_zero (𝕜 := ℂ)).mp
  rw [← component v i (fun j hj => h i j (Ne.symm hj)),cancel,inner_zero_right]

omit [Fintype T] in
theorem summed (v : T → J → V) (i j : T)
    (h : ∀ k l, ⟪v i k, v j l⟫_ℂ = 0) (a : T → J → ℂ) :
    ⟪∑ k, a i k • v i k, ∑ k, a j k • v j k⟫_ℂ = 0 := by
  simp [sum_inner,inner_sum,inner_smul_left,inner_smul_right,h]

omit [Fintype J] in
theorem column (v : T → J → V) (h : ∀ i j, i ≠ j → ∀ k l,
    ⟪v i k,v j l⟫_ℂ = 0) (a : T → J → ℂ)
    (phase : ∀ i k, a i k ≠ 0)
    (cancel : ∀ k, ∑ i, a i k • v i k = 0) (i : T) (k : J) : v i k = 0 := by
  have vanish : a i k • v i k = 0 := by
    apply complete (fun t => a t k • v t k) _ (cancel k) i
    intro t s hts
    simp [inner_smul_left,inner_smul_right,h t s hts k k]
  exact (smul_eq_zero.mp vanish).resolve_left (phase i k)

omit [Fintype J] in
theorem rigidity (v : T → J → V) (h : ∀ i j, i ≠ j → ∀ k l,
    ⟪v i k,v j l⟫_ℂ = 0) (a : T → J → ℂ)
    (phase : ∀ i k, a i k ≠ 0) (hv : ∃ i k, v i k ≠ 0) :
    ∃ k, ∑ i, a i k • v i k ≠ 0 := by
  by_contra hn
  push_neg at hn
  obtain ⟨i,k,hk⟩ := hv
  exact hk (column v h a phase hn i k)

theorem balance (v : T → V) (h : ∀ i j, i ≠ j → ⟪v i,v j⟫_ℂ = 0) :
    ⟪∑ i, v i,∑ i,v i⟫_ℂ = ∑ i, ⟪v i,v i⟫_ℂ := by
  rw [sum_inner]
  exact sum_congr rfl (fun i _ => component v i (fun j hj => h i j (Ne.symm hj)))

#print axioms component
#print axioms complete
#print axioms summed
#print axioms column
#print axioms rigidity
#print axioms balance
end CylHistory
