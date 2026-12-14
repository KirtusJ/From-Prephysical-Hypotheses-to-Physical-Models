import Mathlib.Analysis.InnerProductSpace.PiL2

/- Families may have arbitrarily many indices and need not span the
target. A matching Gram kernel still gives a single orthogonal map. -/
namespace GramCongruence
open Submodule
open scoped RealInnerProductSpace

variable {ι E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable (u v : ι → E)

noncomputable def pairs : Submodule ℝ (E × E) :=
  span ℝ (Set.range (fun i => (u i, v i)))

theorem preserve (h : ∀ i j, ⟪u i,u j⟫ = ⟪v i,v j⟫) {p q : E × E}
    (hp : p ∈ pairs u v) (hq : q ∈ pairs u v) :
    ⟪p.1,q.1⟫ = ⟪p.2,q.2⟫ := by
  refine Submodule.span_induction₂
    (p := fun a b _ _ => ⟪a.1,b.1⟫ = ⟪a.2,b.2⟫) ?_ ?_ ?_ ?_ ?_ ?_ ?_ hp hq
  · rintro _ _ ⟨i,rfl⟩ ⟨j,rfl⟩
    exact h i j
  · intros; simp
  · intros; simp
  · intro a b c _ _ _ h₁ h₂
    simp only [Prod.fst_add, Prod.snd_add, inner_add_left, h₁, h₂]
  · intro a b c _ _ _ h₁ h₂
    simp only [Prod.fst_add, Prod.snd_add, inner_add_right, h₁, h₂]
  · intro r a b _ _ h₁
    simp only [Prod.smul_fst, Prod.smul_snd, real_inner_smul_left, h₁]
  · intro r a b _ _ h₁
    simp only [Prod.smul_fst, Prod.smul_snd, real_inner_smul_right, h₁]

theorem single (h : ∀ i j, ⟪u i,u j⟫ = ⟪v i,v j⟫) {x y z : E}
    (hy : (x,y) ∈ pairs u v) (hz : (x,z) ∈ pairs u v) : y = z := by
  have ht := (pairs u v).sub_mem hy hz
  have he := preserve u v h ht ht
  have hh : ⟪y-z,y-z⟫ = 0 := by simpa using he.symm
  exact sub_eq_zero.mp (inner_self_eq_zero.mp hh)

theorem common [FiniteDimensional ℝ E]
    (h : ∀ i j, ⟪u i,u j⟫ = ⟪v i,v j⟫) :
    ∃ O : E ≃ₗᵢ[ℝ] E, ∀ i, O (u i) = v i := by
  let S := (pairs u v).map (LinearMap.fst ℝ E E)
  have hx : ∀ x : S, ∃ y, (x.val,y) ∈ pairs u v := by
    intro x
    obtain ⟨⟨a,b⟩,hp,he⟩ := mem_map.mp x.property
    change a = x.val at he
    exact ⟨b, he ▸ hp⟩
  choose f hf using hx
  let L : S →ₗ[ℝ] E := {
    toFun := f
    map_add' := fun x y => single u v h (hf (x+y)) ((pairs u v).add_mem (hf x) (hf y))
    map_smul' := fun c x => single u v h (hf (c • x)) ((pairs u v).smul_mem c (hf x)) }
  have hn : ∀ x : S, ‖L x‖ = ‖x‖ := by
    intro x
    have he := preserve u v h (hf x) (hf x)
    change ⟪x.val,x.val⟫ = ⟪L x,L x⟫ at he
    rw [real_inner_self_eq_norm_sq,real_inner_self_eq_norm_sq] at he
    exact (Real.sqrt_sq (norm_nonneg (L x))).symm.trans
      ((congrArg Real.sqrt he.symm).trans (Real.sqrt_sq (norm_nonneg x.val)))
  let T : S →ₗᵢ[ℝ] E := ⟨L,hn⟩
  have sur : Function.Surjective T.extend :=
    LinearMap.surjective_of_injective (f := T.extend.toLinearMap) T.extend.injective
  refine ⟨LinearIsometryEquiv.ofSurjective T.extend sur,fun i => ?_⟩
  have hp : (u i, v i) ∈ pairs u v := subset_span (Set.mem_range_self i)
  let a : S := ⟨u i,mem_map.mpr ⟨(u i,v i),hp,rfl⟩⟩
  change T.extend a.val = v i
  exact (T.extend_apply a).trans (single u v h (hf a) hp)

#print axioms preserve
#print axioms single
#print axioms common
end GramCongruence
