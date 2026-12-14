import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- A quadratic estimate on the negative output projection.
   Inputs are realifications. The hypotheses include the commutation
   of pure environment operators with the register projection, in its
   matrix element form. -/
namespace SignedRows
open scoped RealInnerProductSpace
open Finset
variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem compare (x y z w : E) (k : ℝ)
    (identity : ⟪x,y⟫ = ⟪z,w⟫) (bound : ‖z‖ ≤ k) :
    ‖x‖^2 ≤ ‖x-y‖^2 + 2*k*‖w‖ := by
  have hi := (real_inner_le_norm z w).trans
     (mul_le_mul_of_nonneg_right bound (norm_nonneg w))
  rw [norm_sub_sq_real, identity]
  linarith [sq_nonneg ‖y‖]

variable {I : Type} (s : Finset I) (d α : I → ℝ)

theorem absorb (q k err neg : ℝ) (p : I → ℝ)
    (hd : ∀ i ∈ s, 0 ≤ d i)
    (hp : ∀ i ∈ s, p i ≤ α i + 2*k*q)
    (mass : neg ≤ (∑ i ∈ s, d i * p i) - q^2 + err) :
    neg ≤ (∑ i ∈ s, d i * α i) + k^2 * (∑ i ∈ s, d i)^2 + err := by
  have h : (∑ i ∈ s, d i * p i) ≤ ∑ i ∈ s, d i * (α i + 2*k*q) :=
     sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (hp i hi) (hd i hi))
  simp_rw [mul_add] at h
  rw [sum_add_distrib,← sum_mul] at h
  linarith [sq_nonneg (q-k*(∑ i ∈ s, d i))]

theorem uniform_output (w : E) (x y z : I → E) (k err neg : ℝ)
    (hd : ∀ i ∈ s, 0 ≤ d i)
    (matrix_element : ∀ i ∈ s, ⟪x i,y i⟫ = ⟪z i,w⟫)
    (energy : ∀ i ∈ s, ‖z i‖ ≤ k)
    (trial : ∀ i ∈ s, ‖x i-y i‖^2 ≤ α i)
    (mass : neg ≤ (∑ i ∈ s, d i * ‖x i‖^2) - ‖w‖^2 + err) :
    neg ≤ (∑ i ∈ s, d i * α i) + k^2 * (∑ i ∈ s, d i)^2 + err := by
  refine absorb s d α ‖w‖ k err neg (fun i => ‖x i‖^2) hd ?_ mass
  intro i hi
  exact (compare (x i) (y i) (z i) w k (matrix_element i hi)
    (energy i hi)).trans (add_le_add_right (trial i hi) _)

theorem signed_input (d c : ℝ) (hd : 0 ≤ d) (half : 2*d < c) :
    let z := -d/(c-d);
    -1 < z ∧ z ≤ 0 ∧ (1+z)*c = (1-z)*(c-2*d) := by
  have hc : 0 < c-d := by linarith
  dsimp only
  refine ⟨(lt_div_iff₀ hc).mpr (by linarith),div_nonpos_of_nonpos_of_nonneg
    (by linarith) hc.le,?_⟩
  field_simp
  ring

#print axioms compare
#print axioms absorb
#print axioms uniform_output
#print axioms signed_input
end SignedRows
