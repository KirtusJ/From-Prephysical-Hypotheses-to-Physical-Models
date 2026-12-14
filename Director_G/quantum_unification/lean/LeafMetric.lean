import Mathlib.Algebra.Module.Equiv.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

namespace LeafMetric
open Finset

variable {I : Type} [Fintype I]

-- L i j k l is the covariant derivative in slot i of the connecting
-- tensor with upper slot j and lower slots k,l.
theorem palatini (g : I → I → ℝ) (L : I → I → I → I → ℝ) :
    (∑ a, ∑ b, g a b *
      (∑ c, (L c c a b - L b c a c))) =
      ∑ c, ((∑ a, ∑ b, g a b * L c c a b) -
             ∑ a, ∑ b, g a c * L c b a b) := by
  simp only [sum_sub_distrib, mul_sub, mul_sum]
  congr 1
  · conv_rhs => rw [sum_comm]
    apply sum_congr rfl
    intro a _
    rw [sum_comm]
  · conv_rhs => rw [sum_comm]

theorem selectorEquation (g : I → I → ℝ) (L : I → I → I → I → ℝ)
    (ρ : I → I → ℝ) (D : I → ℝ) (k : ℝ)
    (ric : ∀ a b, ρ a b = (∑ c, (L c c a b - L b c a c)) / k)
    (flux : ∀ c, D c = ((∑ a, ∑ b, g a b * L c c a b) -
                         ∑ a, ∑ b, g a c * L c b a b)/(2*k)) :
    (∑ c, D c) = (∑ a, ∑ b, g a b * ρ a b) / 2 := by
  simp only [ric, flux, ← mul_div_assoc, ← sum_div]
  rw [palatini g L, div_div, mul_comm k 2]

variable {U V : Type} [AddCommGroup U] [Module ℝ U]
    [AddCommGroup V] [Module ℝ V]

def extension (G : U →ₗ[ℝ] U →ₗ[ℝ] ℝ) (B : V →ₗ[ℝ] U)
    (D : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (x y : U × V) : ℝ :=
  G (x.1 + B x.2) (y.1 + B y.2) + D x.2 y.2

theorem blocks (G : U →ₗ[ℝ] U →ₗ[ℝ] ℝ) (B : V →ₗ[ℝ] U)
    (D : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (x y : U) (v : V) :
    extension G B D (x,0) (y,0) = G x y ∧
    extension G B D (0,v) (x,0) = G (B v) x := by
  simp [extension]

theorem positive (G : U →ₗ[ℝ] U →ₗ[ℝ] ℝ) (B : V →ₗ[ℝ] U)
    (D : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (hg : ∀ x, x ≠ 0 → 0 < G x x)
    (hd : ∀ y, y ≠ 0 → 0 < D y y) (z : U × V) (hz : z ≠ 0) :
    0 < extension G B D z z := by
  rcases z with ⟨x,v⟩
  by_cases h : v = 0
  · subst v
    have hx : x ≠ 0 := by
      intro hx
      subst x
      exact hz rfl
    simpa [extension] using hg x hx
  · have hh : 0 ≤ G (x + B v) (x + B v) := by
      by_cases w : x + B v = 0
      · simp [w]
      · exact (hg _ w).le
    exact add_pos_of_nonneg_of_pos hh (hd _ h)

#print axioms palatini
#print axioms selectorEquation
#print axioms blocks
#print axioms positive
end LeafMetric
