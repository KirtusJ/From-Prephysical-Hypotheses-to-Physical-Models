import Mathlib.Algebra.Module.Submodule.Basic
import Mathlib.Algebra.Module.Equiv.Basic
import Mathlib.Data.Real.Basic

namespace LateSymplectic

variable {Q P : Type} [AddCommGroup Q] [Module ℝ Q]
  [AddCommGroup P] [Module ℝ P]

def form (dot : Q →ₗ[ℝ] P →ₗ[ℝ] ℝ) (x y : Q × P) : ℝ :=
  dot x.1 y.2 - dot y.1 x.2

theorem vertical (W : Submodule ℝ (Q × P))
    (energyQ : Q → ℝ) (energyP : P → ℝ)
    (q0 : energyQ 0 = 0) (p0 : ∀ p, energyP p = 0 → p = 0)
    (equip : ∀ x ∈ W, energyQ x.1 = energyP x.2)
    (x : Q × P) (hx : x ∈ W) (hz : x.1 = 0) : x = 0 := by
  have h := (equip x hx).symm
  rw [hz, q0] at h
  exact Prod.ext hz (p0 _ h)

theorem reconstruct
    (dot : Q →ₗ[ℝ] P →ₗ[ℝ] ℝ)
    (sep : ∀ p q, (∀ f, dot f p = dot f q) → p = q)
    (W : Submodule ℝ (Q × P))
    (hQ : ∀ x ∈ W, x.1 = 0 → x = 0)
    (hP : ∀ x ∈ W, x.2 = 0 → x = 0)
    (A B : (Q × P) ≃ₗ[ℝ] Q × P)
    (hA : ∀ x, A x - x ∈ W) (hB : ∀ x, B x - x ∈ W)
    (sA : ∀ x y, form dot (A x) (A y) = form dot x y)
    (sB : ∀ x y, form dot (B x) (B y) = form dot x y)
    (known : ∀ f, (A (f,0)).1 = (B (f,0)).1) : A = B := by
  have same : ∀ f, A (f,0) = B (f,0) := by
    intro f
    apply sub_eq_zero.mp
    apply hQ
    · simpa only [sub_sub_sub_cancel_right] using W.sub_mem (hA (f,0)) (hB (f,0))
    · exact sub_eq_zero.mpr (known f)
  apply LinearEquiv.ext
  intro x
  obtain ⟨y, hy⟩ := B.surjective (A x)
  have p : x.2 = y.2 := by
    apply sep
    intro f
    have h := sA (f,0) x
    rw [same, ← hy, sB] at h
    simpa [form] using h.symm
  have z : x - y ∈ W := by
    have h := hB y
    rw [hy] at h
    simpa only [sub_sub_sub_cancel_left] using W.sub_mem h (hA x)
  have e : x = y := sub_eq_zero.mp (hP _ z (sub_eq_zero.mpr p))
  exact hy.symm.trans (congrArg B e.symm)

#print axioms vertical
#print axioms reconstruct
end LateSymplectic
