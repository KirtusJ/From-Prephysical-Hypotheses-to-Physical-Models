import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Basic

/- G6 candidate ontology — givens and stipulations, partial v0.1.
   Consequences of a stipulated binary orientation and record equality. -/
namespace SignedRecordClasses

def orient (s : Bool) : ℤ := if s then -1 else 1

def crossTerm {α : Type*} [DecidableEq α] (a b : α) (s t : Bool) : ℤ :=
  if a = b then orient s * orient t else 0

theorem lower_face {α : Type*} [DecidableEq α] (a b c : α) (s t u : Bool) :
    0 ≤ 1 + crossTerm b c t u - crossTerm c a u s - crossTerm a b s t := by
  by_cases hab : a = b <;> by_cases hbc : b = c <;> by_cases hca : c = a <;>
    cases s <;> cases t <;> cases u <;>
    simp_all [crossTerm, orient, eq_comm]

/-- A weighted finite ensemble, without a stochastic independence assumption. -/
theorem ensemble_face {ι α : Type*} [Fintype ι] [DecidableEq α]
    (p : ι → ℝ) (hp : ∀ k, 0 ≤ p k) (a b c : ι → α) (s t u : ι → Bool) :
    0 ≤ ∑ k, p k * ((1 + crossTerm (b k) (c k) (t k) (u k)
      - crossTerm (c k) (a k) (u k) (s k)
      - crossTerm (a k) (b k) (s k) (t k) : ℤ) : ℝ) := by
  apply Finset.sum_nonneg
  intro k _
  exact mul_nonneg (hp k) (by exact_mod_cast lower_face (a k) (b k) (c k) (s k) (t k) (u k))

end SignedRecordClasses
