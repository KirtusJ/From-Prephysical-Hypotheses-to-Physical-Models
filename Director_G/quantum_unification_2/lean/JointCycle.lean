import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic

namespace JointCycle

/- Finite consequences of the weight calculation, transverse estimate,
   and exact sequences. Analytic hypotheses are separate in JointCycle.md. -/
open Module

/-- Exponents are A, B and C degrees. All three coordinates scale by t. -/
theorem wtA (i j k : ℕ)
    (x : (i : ℤ) - k = -1) (y : (j : ℤ) - k = 0) :
    j = i+1 ∧ k = i+1 ∧ i+j+k = 2+3*i := by omega

theorem wtB (i j k : ℕ)
    (x : (i : ℤ) - k = 0) (y : (j : ℤ) - k = -1) :
    i = j+1 ∧ k = j+1 ∧ i+j+k = 2+3*j := by omega

theorem wtC (i j k : ℕ)
    (x : (i : ℤ) - k = 1) (y : (j : ℤ) - k = 1) :
    i = k+1 ∧ j = k+1 ∧ i+j+k = 2+3*k := by omega

/-- At a zero of the odd equations the linear term and the remainder
    have equal norm. A strict gap between the two estimates excludes
    any nonzero odd coordinate, including a base variation. -/
theorem transverse (low err z d r : ℝ) (hz : 0 ≤ z) (gap : err < low)
    (lower : low*z ≤ d) (upper : r ≤ err*z) (root : d = r) : z = 0 := by
  by_contra h
  have pos : 0 < z := lt_of_le_of_ne hz (Ne.symm h)
  have := mul_lt_mul_of_pos_right gap pos
  linarith

/-- A homogeneous triangular perturbation cannot populate the
    lower blocks if the level of the perturbation is small. -/
theorem absorb (C eps z d : ℝ) (hc : 0 ≤ C) (hz : 0 ≤ z) (gap : C*eps < 1)
    (estimate : z ≤ C*d) (homogeneous : d ≤ eps*z) : z = 0 := by
  have h := estimate.trans (mul_le_mul_of_nonneg_left homogeneous hc)
  rw [← mul_assoc] at h
  exact transverse 1 (C*eps) z z z hz gap (by simp) h rfl

section Sequences
variable {K A B C : Type} [Field K]
  [AddCommGroup A] [Module K A] [FiniteDimensional K A]
  [AddCommGroup B] [Module K B] [FiniteDimensional K B]
  [AddCommGroup C] [Module K C] [FiniteDimensional K C]

omit [FiniteDimensional K B] in
theorem onto (p : A →ₗ[K] B) (hp : Function.Surjective p) :
    finrank K B ≤ finrank K A := by
  have h := p.finrank_range_le
  rw [LinearMap.range_eq_top.mpr hp,finrank_top] at h
  exact h

omit [FiniteDimensional K A] [FiniteDimensional K C] in
theorem exact_sum (i : A →ₗ[K] B) (p : B →ₗ[K] C)
    (hi : Function.Injective i) (hp : Function.Surjective p)
    (hex : LinearMap.range i = LinearMap.ker p) :
    finrank K B = finrank K A + finrank K C := by
  have e := p.finrank_range_add_finrank_ker
  rw [← hex,LinearMap.range_eq_top.mpr hp,finrank_top,
      LinearMap.finrank_range_of_inj hi] at e
  exact e.symm.trans (Nat.add_comm _ _)

end Sequences

/-- H² of the last quotient has a contribution from E⊗L6
    and another from L3⊗L6. The full color index is six. -/
theorem residual_pair {K U V W F : Type} [Field K]
    [AddCommGroup U] [Module K U] [FiniteDimensional K U]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K W]
    [AddCommGroup F] [Module K F] [FiniteDimensional K F]
    (i : U →ₗ[K] V) (p : V →ₗ[K] W) (q : F →ₗ[K] V)
    (hi : Function.Injective i) (hp : Function.Surjective p)
    (hex : LinearMap.range i = LinearMap.ker p)
    (hq : Function.Surjective q) (hu : 4 ≤ finrank K U)
    (hw : finrank K W = 3) (h₁ : ℕ)
    (idx : finrank K F = h₁ + 6) :
    7 ≤ finrank K F ∧ 1 ≤ h₁ := by
  have a := exact_sum i p hi hp hex
  have b := onto q hq
  omega

/-- If the first block has dimension only three the same data can
    leave no excess. The dimension-four input matters. -/
theorem sharp_arithmetic : ∃ u w f h : ℕ, u = 3 ∧ w = 3 ∧ u+w ≤ f ∧ f = h+6 ∧ h = 0 :=
  ⟨3,3,6,0,by decide⟩

#print axioms wtA
#print axioms wtB
#print axioms wtC
#print axioms transverse
#print axioms absorb
#print axioms onto
#print axioms exact_sum
#print axioms residual_pair
#print axioms sharp_arithmetic

end JointCycle
