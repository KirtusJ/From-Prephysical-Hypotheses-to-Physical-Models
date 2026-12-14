import Mathlib.Algebra.Module.BigOperators
import Mathlib.Algebra.Module.Submodule.LinearMap
import Mathlib.Algebra.Module.Equiv.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace PureBridge
open Finset
variable {E : Type} [AddCommGroup E] [Module ℝ E]
abbrev Pairing (E : Type) [AddCommGroup E] [Module ℝ E] :=
  E →ₗ[ℝ] E →ₗ[ℝ] ℝ

def ω (d : Pairing E) (x y : E × E) : ℝ := d x.1 y.2 - d y.1 x.2

theorem shear (d : Pairing E) (K : E →ₗ[ℝ] E)
    (h : ∀ x y, d (K x) y = d (K y) x) (x y : E × E) :
    ω d (x.1 + K x.2, x.2) (y.1 + K y.2, y.2) = ω d x y := by
  simp only [ω, map_add, LinearMap.add_apply, h x.2 y.2]
  ring

theorem inverse (K : E →ₗ[ℝ] E) (x y : E) :
    x + K y - K y = x ∧ x - K y + K y = x := by
  simp

noncomputable def J (L : E ≃ₗ[ℝ] E) (x : E × E) : E × E :=
  (-(L.symm x.2), L x.1)

theorem complex_structure (d : Pairing E) (L : E ≃ₗ[ℝ] E) (x y : E × E) :
    J L (J L x) = -x ∧
    ω d x (J L y) = d x.1 (L y.1) + d (L.symm y.2) x.2 := by
  rcases x with ⟨a,b⟩
  simp [J,ω]

variable {I : Type} [Fintype I] [DecidableEq I]

theorem weighted (X : Pairing E) (v : I → E)
    (gram : ∀ i j, X (v i) (v j) = if i = j then 1 else 0) (a b : I → ℝ) :
    X (∑ i, a i • v i) (∑ j, b j • v j) = ∑ i, a i * b i := by
  simp [map_sum, LinearMap.sum_apply, LinearMap.smul_apply, gram, smul_eq_mul, mul_comm]

theorem separate (X P : Pairing E) (K : E →ₗ[ℝ] E)
    (v : I → E)
    (gram : ∀ i j, X (v i) (v j) = if i = j then 1 else 0)
    (a b : I → ℝ) (x y p q : E)
    (hx : ∀ j, X x (v j) = 0) (hy : ∀ i, X (v i) y = 0)
    (hxy : X x y = 0) (hp : K p = ∑ i, a i • v i)
    (hq : K q = ∑ j, b j • v j)
    (off : ∑ i, a i * b i = -P p q) :
    X (x + K p) (y + K q) + P p q = 0 := by
  have h1 : X x (K q) = 0 := by simp [hq, map_sum, hx]
  have h2 : X (K p) y = 0 := by
    simp [hp, map_sum, LinearMap.sum_apply, LinearMap.smul_apply,hy]
  have h3 : X (K p) (K q) = -P p q := by rw [hp,hq,weighted X v gram a b,off]
  simp [map_add, hxy,h1,h2,h3]

#print axioms shear
#print axioms inverse
#print axioms complex_structure
#print axioms weighted
#print axioms separate
end PureBridge
