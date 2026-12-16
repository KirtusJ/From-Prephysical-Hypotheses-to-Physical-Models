import Mathlib.Algebra.Lie.Semisimple.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.LinearAlgebra.TensorProduct.Basic

namespace HiddenHolonomy

/- Algebraic end of the holonomy projection argument.
   Geometric inputs: a compact-base gap, the transported forms
   and the generating set identified by the root calculation. -/
section Projector
variable {K L : Type*} [Field K] [LieRing L] [LieAlgebra K L]

def commuting (P : L →ₗ[K] L) : LieSubalgebra K L where
  carrier := {x | ∀ y, P ⁅x,y⁆ = ⁅x,P y⁆}
  add_mem' := by
    intro x y hx hy z
    rw [add_lie, map_add, hx, hy, add_lie]
  zero_mem' := by intro z; simp
  smul_mem' := by
    intro r x hx z
    rw [smul_lie, map_smul, hx, smul_lie]
  lie_mem' := by
    intro x y hx hy z
    rw [lie_lie, map_sub, hx, hy, hy, hx, lie_lie]

theorem projector_rigid [LieAlgebra.IsSimple K L] (P : L →ₗ[K] L)
    (idem : ∀ x, P (P x) = P x) (S : Set L)
    (gen : ∀ W : LieSubalgebra K L, S ⊆ W → W = ⊤)
    (comm : ∀ x ∈ S, ∀ y, P ⁅x,y⁆ = ⁅x,P y⁆) :
    P = 0 ∨ P = LinearMap.id := by
  have all : ∀ x y : L, P ⁅x,y⁆ = ⁅x,P y⁆ := by
    intro x
    change x ∈ commuting P
    rw [gen (commuting P) (fun x hx => comm x hx)]
    exact LieSubalgebra.mem_top x
  let W : LieIdeal K L := {
    LinearMap.range P with
    lie_mem := by
      intro x y hy
      obtain ⟨z, rfl⟩ := hy
      exact ⟨⁅x,z⁆, all x z⟩ }
  rcases LieAlgebra.IsSimple.eq_bot_or_eq_top W with h|h
  · left
    ext x
    have q : P x ∈ W := ⟨x, rfl⟩
    rw [h, LieSubmodule.mem_bot] at q
    exact q
  · right
    ext x
    have q : x ∈ W := by rw [h]; exact LieSubmodule.mem_top x
    obtain ⟨z, rfl⟩ := q
    exact idem z
end Projector

theorem gap_forces_parallel {g e r : ℝ} (hg : 0 < g)
    (small : e < g)
    (estimate : r^2 ≤ (e/g)*r^2) : r = 0 := by
  by_contra h
  have hlt := mul_lt_mul_of_pos_right ((div_lt_one hg).mpr small) (sq_pos_of_ne_zero h)
  linarith


section Kernel
variable {K U V : Type*} [Field K]
variable [AddCommGroup U] [Module K U] [FiniteDimensional K U]
variable [AddCommGroup V] [Module K V] [FiniteDimensional K V]

omit [FiniteDimensional K U] in
theorem deficit (L : U →ₗ[K] V) (small : Module.finrank K V < Module.finrank K U) :
    ∃ x : U, x ≠ 0 ∧ L x = 0 := by
  by_contra! h
  have inj : Function.Injective L := by
    intro x y he
    by_contra ne
    apply h (x-y) (sub_ne_zero.mpr ne)
    rw [map_sub, he, sub_self]
  exact (not_le.mpr small) (LinearMap.finrank_le_finrank_of_injective inj)

theorem common_pair (N₀ N₁ : U →ₗ[K] K) (M₀ M₁ : U →ₗ[K] V)
    (hu : Module.finrank K U = 3) (hv : Module.finrank K V = 3) :
    ∃ x y : U, (x,y) ≠ 0 ∧ N₀ x = 0 ∧ N₁ y = 0 ∧ M₀ x + M₁ y = 0 := by
  let L := (N₀.prodMap N₁).prod (M₀.coprod M₁)
  obtain ⟨⟨x,y⟩,hne,he⟩ := deficit L (by simp [Module.finrank_prod,hu,hv])
  change ((N₀ x,N₁ y), M₀ x + M₁ y) = ((0,0),0) at he
  simp only [Prod.mk.injEq] at he
  exact ⟨x,y,hne,he.1.1,he.1.2,he.2⟩

omit [FiniteDimensional K U] in
theorem independent_partner (N inner : U →ₗ[K] K) (hu : Module.finrank K U = 3) :
    ∃ w : U, w ≠ 0 ∧ N w = 0 ∧ inner w = 0 := by
  obtain ⟨w,hne,hw⟩ := deficit (N.prod inner) (by simp [Module.finrank_prod,hu])
  change (N w,inner w) = (0,0) at hw
  exact ⟨w,hne,(Prod.mk.inj hw).1,(Prod.mk.inj hw).2⟩
end Kernel


/- Test the whole Cartan vector by an arbitrary linear functional. -/
theorem hidden_balance (p e q u r s j a₀ b₀ a₁ b₁ g₀ g₁ h₀ h₁ x y : ℝ)
    (cross : a₀+b₁=a₁+b₀)
    (orig : a₀+b₁+g₀+g₁ = y)
    (pair : r+s = x)
    (extra : h₀+h₁ = r+s+a₀+b₁+j) :
    (p-q)*(r+s) +
      (e-q)*((1-u)*a₀ + u*b₀ + u*a₁ + (1-u)*b₁) +
      e*(g₀+g₁) + q*(h₀+h₁) - q*j =
    p*x + e*y := by
  linear_combination p * pair + e * orig + q * extra - (e-q)*u*cross

theorem fixed_beta_bound {u e q : ℝ} (h : q < e) :
    (e-q)/2 ≤ (e-q)*u ∨ (e-q)/2 ≤ (e-q)*(1-u) := by
  rcases le_total 1 (2*u) with k|k
  · left
    nlinarith
  · right
    nlinarith

theorem scaling {a b e q : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hu : a^2+b^2=1) (hq : q < e) :
    (Real.sqrt (e-q)*a)^2+(Real.sqrt (e-q)*b)^2=e-q ∧
    (Real.sqrt (e-q)*a)*Real.sqrt e=(Real.sqrt (e-q)*Real.sqrt e)*a ∧
    (Real.sqrt (e-q)*b)*Real.sqrt e=(Real.sqrt (e-q)*Real.sqrt e)*b ∧
    (Real.sqrt (e-q)*a ≥ 0 ∧ Real.sqrt (e-q)*b ≥ 0) := by
  have k := Real.sq_sqrt (sub_nonneg.mpr hq.le)
  refine ⟨?_,?_,?_,by constructor <;> positivity⟩
  · rw [mul_pow, mul_pow,k]
    linear_combination (e-q)*hu
  · ring
  · ring


/- Two orthogonal multiplicity profiles prevent a nonzero
   Hermitian mixing generator from fixing this doublet. -/
section Two
variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

theorem no_mixing (v w : V) (sep : ∀ a b : K, a • v + b • w = 0 → a = 0 ∧ b = 0)
    (p q r s : K) (h₀ : p • v + q • w = 0) (h₁ : r • v + s • w = 0) :
    p = 0 ∧ q = 0 ∧ r = 0 ∧ s = 0 :=
  ⟨(sep p q h₀).1,(sep p q h₀).2,sep r s h₁⟩

theorem separate_terms (a b : K) (ha : a ≠ 0) (hb : b ≠ 0)
    (v w : V) (h₀ : a • v = 0) (h₁ : b • w = 0) :
    v = 0 ∧ w = 0 :=
  ⟨(smul_eq_zero.mp h₀).resolve_left ha, (smul_eq_zero.mp h₁).resolve_left hb⟩
end Two


section Profiles
open scoped TensorProduct
variable {K A V : Type*} [RCLike K] [NormedAddCommGroup A] [InnerProductSpace K A]
  [AddCommGroup V] [Module K V]

def profile (K : Type*) {A : Type*} [RCLike K] [NormedAddCommGroup A]
    [InnerProductSpace K A] (x : A) : A →ₗ[K] K where
  toFun := fun y => inner x y
  map_add' := fun _ _ => inner_add_right _ _ _
  map_smul' := by intro c y; simp [inner_smul_right]

/- The relation is a tensor, not a list of coordinatewise equations. -/
theorem orthogonal_profiles {a b : A} (ha : a ≠ 0) (hb : b ≠ 0)
    (orth : inner (𝕜 := K) a b = 0) {x y : V}
    (eqn : a ⊗ₜ[K] x + b ⊗ₜ[K] y = 0) :
    x = 0 ∧ y = 0 := by
  have applyProfile (c : A) : inner (𝕜 := K) c a • x + inner (𝕜 := K) c b • y = 0 := by
    let L := TensorProduct.lift ((LinearMap.lsmul K V).comp (profile K c))
    have h := congrArg L eqn
    rw [map_add, map_zero] at h
    exact h
  have first := applyProfile a
  have second := applyProfile b
  rw [orth, zero_smul, add_zero] at first
  rw [inner_eq_zero_symm.mp orth, zero_smul, zero_add] at second
  exact ⟨(smul_eq_zero.mp first).resolve_left (inner_self_ne_zero.mpr ha),
    (smul_eq_zero.mp second).resolve_left (inner_self_ne_zero.mpr hb)⟩

theorem coincident_profiles (a : A) (x : V) (hx : x ≠ 0) :
    a ⊗ₜ[K] x + a ⊗ₜ[K] (-x) = 0 ∧ ¬ (x = 0 ∧ -x = 0) := by
  rw [← TensorProduct.tmul_add, add_neg_cancel, TensorProduct.tmul_zero]
  exact ⟨rfl, fun h => hx h.1⟩
end Profiles

#print axioms projector_rigid
#print axioms gap_forces_parallel
#print axioms deficit
#print axioms common_pair
#print axioms independent_partner
#print axioms hidden_balance
#print axioms fixed_beta_bound
#print axioms scaling
#print axioms no_mixing
#print axioms separate_terms
#print axioms orthogonal_profiles
#print axioms coincident_profiles

end HiddenHolonomy
