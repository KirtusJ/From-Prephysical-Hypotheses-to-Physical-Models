import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.FiniteDimensional.Basic

namespace DriveChain

/- Stabilization on the right for increasing finite-memory subspaces,
then the support argument for a vector distribution at its first point. -/
open Module
variable {K : Type*} [AddCommGroup K] [Module ℝ K] [FiniteDimensional ℝ K]

theorem right_stable (E : ℝ → Submodule ℝ K) (inc : Monotone E)
    (a T : ℝ) (ha : a<T)
    (at_a : ∀ x, (∀ s, a<s → s<T → x ∈ E s) → x ∈ E a) :
    ∃ s, a<s ∧ s<T ∧ E s = E a := by
  classical
  let U := fun n : ℕ => ∃ s : ℝ, a<s ∧ s<T ∧ finrank ℝ (E s) = n
  have hex : ∃ n, U n := by
    obtain ⟨s,h₁,h₂⟩ := exists_between ha
    exact ⟨_,s,h₁,h₂,rfl⟩
  obtain ⟨s,h₁,h₂,hs⟩ := Nat.find_spec hex
  refine ⟨s,h₁,h₂,le_antisymm ?_ (inc h₁.le)⟩
  intro x hx
  apply at_a x
  intro t ht ht'
  rcases le_total s t with h | h
  · exact inc h hx
  · have hr : finrank ℝ (E s) ≤ finrank ℝ (E t) := by
      rw [hs]; exact Nat.find_min' hex ⟨t,ht,ht',rfl⟩
    have he := Submodule.eq_of_le_of_finrank_le (inc h) hr
    rw [he]
    exact hx

variable {V : Type*} [AddCommGroup V]

omit [AddCommGroup V] in
theorem matrix_products (A B C D : V → V) (v : V)
    (p : A v = B v) (q : C (A v) = D (B v)) :
    C (B v) = D (B v) := by rw [← p,q,p]

theorem kernel_value (R : V →+ V) (v : V)
    (right : R v = v) (jump : R v = 0) : v=0 := by
  exact right.symm.trans jump

theorem first_support {I : Type*} (R : V →+ V) (d : I → V) (top : I → ℝ)
    (a s : ℝ) (hs : a<s)
    (support : ∀ b, a<b → ∃ i, top i < b ∧ d i ≠ 0)
    (freeze : ∀ i, top i < (a+s)/2 → R (d i) = d i)
    (nojump : ∀ i, R (d i) = 0) : False := by
  obtain ⟨i,hi,hn⟩ := support ((a+s)/2) (by linarith)
  exact hn (kernel_value R _ (freeze i hi) (nojump i))

theorem gap (a s : ℝ) (hs : a<s) : a < (a+s)/2 ∧ (a+s)/2 < s := by
  constructor <;> linarith

#print axioms right_stable
#print axioms matrix_products
#print axioms kernel_value
#print axioms first_support
#print axioms gap
end DriveChain
