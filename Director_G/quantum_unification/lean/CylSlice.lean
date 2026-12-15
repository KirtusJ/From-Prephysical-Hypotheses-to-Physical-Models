import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas

namespace CylSlice

/- The rank-one test after continuation, in an arbitrary complex Hilbert
   space. No finite-dimensionality of the field space is used. -/
open scoped InnerProductSpace
open Finset
variable {E J : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [Fintype J]

theorem full (u : E) (h : ∀ z, ⟪z,u⟫_ℂ = 0) : u = 0 :=
  inner_self_eq_zero.mp (h u)

theorem test (A : J → E →ₗ[ℂ] E) (v : J → E) (x y z : E) :
    ⟪z,∑ i, ⟪x,A i y⟫_ℂ • v i⟫_ℂ =
    ⟪x,∑ i, A i (⟪z,v i⟫_ℂ • y)⟫_ℂ := by
  simp only [inner_sum,inner_smul_right,map_smul]
  exact sum_congr rfl (fun i _ => mul_comm _ _)

theorem slice_vector (A : J → E →ₗ[ℂ] E) (v : J → E)
    (h : ∀ y z, ∑ i, A i (⟪z,v i⟫_ℂ • y) = 0) (x y : E) :
    ∑ i, ⟪x,A i y⟫_ℂ • v i = 0 := by
  apply full
  intro z
  rw [test,h,inner_zero_right]

theorem independent (A : J → E →ₗ[ℂ] E) (v : J → E)
    (h : ∀ y z, ∑ i, A i (⟪z,v i⟫_ℂ • y) = 0) (hv : LinearIndependent ℂ v)
    (j : J) : A j = 0 := by
  apply LinearMap.ext
  intro y
  change A j y = 0
  apply full
  intro x
  exact Fintype.linearIndependent_iff.mp hv (fun i => ⟪x,A i y⟫_ℂ)
    (slice_vector A v h x y) j

theorem centered (A : J → E →ₗ[ℂ] E) (v : J → E) (w u : E)
    (norm : ⟪u,u⟫_ℂ = 1) (hu : ∀ i, ⟪u,A i u⟫_ℂ = 0)
    (h : ∀ y z, ∑ i, A i (⟪z,v i⟫_ℂ • y) = ⟪z,w⟫_ℂ • y) : w = 0 := by
  apply full
  intro z
  have hh := congrArg (fun x => ⟪u,x⟫_ℂ) (h u z)
  simpa [inner_sum,inner_smul_right,hu,norm] using hh.symm

theorem scalar (A : E →ₗ[ℂ] E) (v w u : E) (norm : ⟪u,u⟫_ℂ = 1)
    (h : ∀ y z, A (⟪z,v⟫_ℂ • y) = ⟪z,w⟫_ℂ • y) :
    w = ⟪u,A u⟫_ℂ • v := by
  apply sub_eq_zero.mp
  apply full
  intro z
  rw [inner_sub_right,inner_smul_right,sub_eq_zero]
  have hh := congrArg (fun x => ⟪u,x⟫_ℂ) (h u z)
  simp [inner_smul_right,norm] at hh
  exact hh.symm.trans (mul_comm _ _)

#print axioms full
#print axioms test
#print axioms slice_vector
#print axioms independent
#print axioms centered
#print axioms scalar
end CylSlice
