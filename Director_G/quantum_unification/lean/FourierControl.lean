import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace FourierControl
open Finset

theorem shells (s x r : ℝ) (hs : 0 < s) (minus : s*r = 0)
    (plus : x - s*r = 0) : x = 0 ∧ r = 0 :=
  ⟨by linarith,(mul_eq_zero.mp minus).resolve_left hs.ne'⟩

theorem transfer (a k v n t : ℝ) (ht : 0 ≤ t)
    (noise : v^2 ≤ 2*k*n*t) (bound : a^2*k*n ≤ 1) :
    (a*v)^2 ≤ 2*t := by
  rw [mul_pow]
  calc
    _ ≤ a^2 * (2*k*n*t) := mul_le_mul_of_nonneg_left noise (sq_nonneg a)
    _ = (a^2*k*n)*(2*t) := by ring
    _ ≤ 2*t := mul_le_of_le_one_left (by linarith) bound

theorem partials {I : Type} (v n w k : I → ℝ) {M t : ℝ} (ht : 0 ≤ t)
    (noise : ∀ i, (v i)^2 ≤ 2*k i*n i*t)
    (s : Finset I) (limit : (∑ i ∈ s, (w i)^2*k i*n i) ≤ M) :
    (∑ i ∈ s, (w i * v i)^2) ≤ 2*t*M := by
  calc
    _ ≤ ∑ i ∈ s, (2*t)*((w i)^2*k i*n i) := by
      apply sum_le_sum
      intro i _
      rw [mul_pow]
      exact (mul_le_mul_of_nonneg_left (noise i) (sq_nonneg _)).trans_eq (by ring)
    _ = 2*t * (∑ i ∈ s, (w i)^2*k i*n i) := (mul_sum _ _ _).symm
    _ ≤ _ := mul_le_mul_of_nonneg_left limit (by linarith)

#print axioms shells
#print axioms transfer
#print axioms partials
end FourierControl
