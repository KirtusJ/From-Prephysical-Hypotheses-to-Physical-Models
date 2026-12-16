import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Abel

namespace WeakPairs

/- Abstract finite-dimensional parts of the weak-pair argument.
   Bases, analytic lifts, and the displayed numerical ranks are external. -/
open Module

section Affine
variable {K E U Z H P B : Type} [Field K]
  [AddCommGroup E] [Module K E] [AddCommGroup U] [Module K U]
  [AddCommGroup Z] [Module K Z] [AddCommGroup H] [Module K H]
  [AddCommGroup P] [Module K P] [AddCommGroup B] [Module K B]

/-- Every prescribed ambient response modulo a row of A gives the
    prescribed response on the kernel. The constraint P is fixed. -/
theorem augmented (A : U →ₗ[K] Z) (H₀ : E →ₗ[K] P) (G : E → U →ₗ[K] H)
    (surj : ∀ (p : P) (L : U →ₗ[K] H),
      ∃ (e : E) (z : Z →ₗ[K] H), H₀ e = p ∧ G e + z.comp A = L)
    (p : P) (L : U →ₗ[K] H) :
    ∃ e : E, H₀ e = p ∧ ∀ v ∈ LinearMap.ker A, G e v = L v := by
  obtain ⟨e,z,h,hz⟩ := surj p L
  refine ⟨e,h,?_⟩
  intro v hv
  have hv' : A v = 0 := hv
  rw [← hz, LinearMap.add_apply, LinearMap.comp_apply, hv', map_zero, add_zero]

omit [AddCommGroup E] [Module K E] [AddCommGroup P] [Module K P] in
/-- The fixed contraction through the first extension can be invertible.
    Then the residual freedom in the second extension is enough. -/
theorem affine (T : H ≃ₗ[K] B) (d : B) (f : E → P) (g : E → H)
    (s : ∀ (p : P) (h : H), ∃ e, f e = p ∧ g e = h) (p : P) (target : B) :
    ∃ e, f e = p ∧ d + T (g e) = target := by
  obtain ⟨e,h,k⟩ := s p (T.symm (target-d))
  refine ⟨e,h,?_⟩
  rw [k,T.apply_symm_apply]
  abel

/-- Auxiliary columns used to change the first three rows can be
    taken entirely in the kernel of the fixed constraint. -/
theorem directions (f : E →ₗ[K] P) (g : E →ₗ[K] H)
    (s : ∀ (p : P) (h : H), ∃ e, f e = p ∧ g e = h)
    (x : E) (h : H) :
    ∃ e ∈ LinearMap.ker f, f (x+e) = f x ∧ g (x+e) = h := by
  obtain ⟨e,p,k⟩ := s 0 (h - g x)
  refine ⟨e,p,?_,?_⟩
  · rw [map_add,p,add_zero]
  · rw [map_add,k]
    abel

/-- Adding any linear combination of the three old rows to the
    extra row leaves a test in their common kernel unchanged. -/
theorem row_test (L : U →ₗ[K] K) (D : U →ₗ[K] H) (z : H →ₗ[K] K) (v : U)
    (d : D v = 0) (l : L v ≠ 0) : (L + z.comp D) v ≠ 0 := by
  rwa [LinearMap.add_apply,LinearMap.comp_apply,d,map_zero,add_zero]

/-- A vector in the kernel of the prescribed rows with nonzero last
    reading makes the combined map onto the product of the images. -/
theorem final_row (f : U →ₗ[K] H) (g : U →ₗ[K] K) (surj : Function.Surjective f)
    (v : U) (h : f v = 0) (k : g v ≠ 0) : Function.Surjective (f.prod g) := by
  rintro ⟨u,w⟩
  obtain ⟨x,rfl⟩ := surj u
  refine ⟨x + ((w-g x) / g v) • v,?_⟩
  change (f (x + ((w-g x) / g v) • v), g (x + ((w-g x) / g v) • v)) = (f x,w)
  simp only [map_add, map_smul, h, smul_zero,
    add_zero, smul_eq_mul, div_mul_cancel₀ _ k]
  congr 1
  abel

/-- Rank-nullity after removing coordinates set to zero. -/
theorem nullity [FiniteDimensional K U] [FiniteDimensional K H]
    (f : U →ₗ[K] H) (hf : Function.Surjective f) (m d : ℕ)
    (src : finrank K U = 3+m) (dst : finrank K H = d+m) :
    finrank K (LinearMap.ker f) + d = 3 := by
  have h := f.finrank_range_add_finrank_ker
  rw [LinearMap.range_eq_top.mpr hf,finrank_top] at h
  omega
end Affine

theorem count (m d n w : ℕ) (a : n+d = 3) (b : w = m+n) : w+d = 3+m := by omega

theorem one (m : ℕ) (h : m ≤ 1) : ∃ d n : ℕ, d ≤ 3 ∧ n+d = 3 ∧ m+n = 1 := by
  refine ⟨2+m, 1-m, ?_⟩
  omega

theorem dimensions (m a b c : ℕ) (h : m ≤ 1)
    (g : a+m=3) (j : b=3+3*(3+m)) (k : c = 16+3*a) :
    b+3*a = 21 ∧ c ≥ 21 ∧ 16-b = c-21 := by omega

#print axioms augmented
#print axioms affine
#print axioms directions
#print axioms row_test
#print axioms final_row
#print axioms nullity
#print axioms count
#print axioms one
#print axioms dimensions

end WeakPairs
