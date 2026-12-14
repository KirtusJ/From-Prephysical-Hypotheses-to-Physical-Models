import Mathlib.Algebra.Module.Submodule.Basic
import Mathlib.Algebra.Module.Equiv.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RemoteRead

variable {X : Type} [AddCommGroup X] [Module ℝ X]

theorem recover (dot : X →ₗ[ℝ] X →ₗ[ℝ] ℝ)
    (sense remote near : Submodule ℝ X)
    (C A B adjA adjB : X →ₗ[ℝ] X)
    (anti : ∀ x ∈ near, (∀ g ∈ remote, dot x (C g) = 0) → x = 0)
    (a : ∀ f q, dot (adjA f) q = dot f (A q))
    (b : ∀ f q, dot (adjB f) q = dot f (B q))
    (loc : ∀ f ∈ sense, adjA f - adjB f ∈ near)
    (eq : ∀ f ∈ sense, ∀ g ∈ remote, dot f (A (C g)) = dot f (B (C g)))
    (f : X) (hf : f ∈ sense) (q : X) :
    dot f (A q) = dot f (B q) := by
  have h : adjA f - adjB f = 0 := by
    apply anti _ (loc f hf)
    intro g hg
    rw [map_sub, LinearMap.sub_apply, a, b, eq f hf g hg, sub_self]
  rw [← a, ← b, sub_eq_zero.mp h]

theorem read (dot : X →ₗ[ℝ] X →ₗ[ℝ] ℝ)
    (C : X →ₗ[ℝ] X)
    (adj : X → X × X)
    (g : X) (h : adj g = (g,0)) (f : X)
    (P : X →ₗ[ℝ] X →ₗ[ℝ] ℝ) :
    dot (adj f).1 (C (adj g).1) + P (adj f).2 (adj g).2 =
      dot (adj f).1 (C g) := by
  simp [h]

theorem cancel (a b u v : ℝ) :
    a*b*u*v + (a*u)*(-b*v) = 0 ∧
    0 ≤ (a*u)^2 + 2*((a*u)*(-b*v)) + (-b*v)^2 := by
  constructor
  · ring
  · nlinarith [sq_nonneg (a*u + -b*v)]

#print axioms recover
#print axioms read
#print axioms cancel
end RemoteRead
