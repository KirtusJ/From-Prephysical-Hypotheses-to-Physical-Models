import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Contrapose
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

namespace FluxCharge

/- Smearing and the contradiction for a relatively local shell.
The product rule and spatial divergence are supplied as explicit inputs. -/
open Finset

theorem trace_sign (e spatial : ℝ) : -e-(2*(-e)+spatial)/2= -spatial/2 := by
  ring

theorem spatial_trace (R1212 R1313 R2323 : ℝ) :
    (R2323 + R1313 + R1212) =
      (R1212 + R1313 + R1212 + R2323 + R1313 + R2323)/2 := by
  ring

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem divergence (S D : ι → ι → ℝ) (x : ι → ℝ)
    (div : ∀ j, ∑ i, D i j = 0) :
    (∑ i, ∑ j, ((if i=j then S i j else 0) + x j*D i j)) =
      ∑ i, S i i := by
  simp only [sum_add_distrib]
  have h : (∑ i, ∑ j, x j * D i j) = 0 := by
    rw [sum_comm]
    simp [← mul_sum,div]
  rw [h,add_zero]
  simp

omit [DecidableEq ι] in
theorem shell (S I : ι → ι → ℝ) (T : ℝ)
    (constraint : T = -(∑ i, S i i))
    (parts : ∀ j, S j j + ∑ i, I i j = 0) :
    T = ∑ i, ∑ j, I i j := by
  rw [constraint, ← sum_neg_distrib, sum_comm]
  apply sum_congr rfl
  intro j _
  linarith [parts j]

omit [DecidableEq ι] in
theorem locality_obstruction (S I : ι → ι → ℝ) (T : ℝ)
    (constraint : T = -(∑ i, S i i))
    (parts : ∀ j, S j j + ∑ i, I i j = 0) (translation : T ≠ 0) :
    ∃ i j, I i j ≠ 0 := by
  by_contra! h
  apply translation
  rw [shell S I T constraint parts]
  simp [h]

theorem buffer (r h d R x t s y u : ℝ) (margin : r+h+d<R)
    (cone : x+|t-s|<r) (shift : |s|≤d) (during : |u|≤h) (outer : R≤y) :
    |t-u| < y-x := by
  have tri : |t-u| ≤ |t-s| + |s| + |u| := by
    calc
      |t-u| ≤ |t|+|u| := abs_sub _ _
      _ ≤ (|t-s| + |s|) + |u| := by
        have h1 := abs_add_le (t-s) s
        rw [sub_add_cancel] at h1
        exact add_le_add h1 le_rfl
  linarith

#print axioms trace_sign
#print axioms spatial_trace
#print axioms divergence
#print axioms shell
#print axioms locality_obstruction
#print axioms buffer
end FluxCharge
