import GramCongruence
import Mathlib.Analysis.Analytic.Uniqueness
import Mathlib.Tactic.Linarith

/- Analytic continuation for a squared Gram measurement known only
in a neighborhood of the diagonal. Coordinates can be periodic lifts. -/
namespace AnalyticGram
open Filter Topology Set
open scoped RealInnerProductSpace

variable {X E : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]

noncomputable def kernel (p : X → E) (z : X × X) : ℝ := ⟪p z.1,p z.2⟫

omit [NormedSpace ℝ X] in
theorem signs {f g : X → ℝ} {x : X}
    (hf : ContinuousAt f x) (hg : ContinuousAt g x)
    (pos : 0 < f x) (nn : 0 ≤ g x)
    (near : ∀ᶠ y in 𝓝 x, (f y)^2 = (g y)^2) : f =ᶠ[𝓝 x] g := by
  have hpos : 0 < g x := by
    have e := near.self_of_nhds
    nlinarith
  filter_upwards [near,hf.eventually (lt_mem_nhds pos),
    hg.eventually (lt_mem_nhds hpos)] with y he h1 h2
  change 0 < f y at h1
  change 0 < g y at h2
  nlinarith

theorem global [FiniteDimensional ℝ E] (p q : X → E) (U : Set X)
    (conn : IsPreconnected U)
    (hp : AnalyticOnNhd ℝ (kernel p) (U ×ˢ U))
    (hq : AnalyticOnNhd ℝ (kernel q) (U ×ˢ U))
    (data : ∀ x ∈ U, ∀ᶠ z in 𝓝 (x,x), (kernel p z)^2 = (kernel q z)^2) :
    ∃ O : E ≃ₗᵢ[ℝ] E, ∀ x ∈ U, O (p x) = q x := by
  by_cases h : ∃ x ∈ U, p x ≠ 0
  · obtain ⟨x,hx,hp0⟩ := h
    have hmem : (x,x) ∈ U ×ˢ U := ⟨hx,hx⟩
    have hpos : 0 < kernel p (x,x) := real_inner_self_pos.mpr hp0
    have nn : 0 ≤ kernel q (x,x) := real_inner_self_nonneg
    have hh := hp.eqOn_of_preconnected_of_eventuallyEq hq (conn.prod conn) hmem
      (signs (hp _ hmem).continuousAt (hq _ hmem).continuousAt hpos nn (data x hx))
    obtain ⟨O,he⟩ := GramCongruence.common (fun x : U => p x) (fun x : U => q x)
      (fun x y => hh (show (x.val,y.val) ∈ U ×ˢ U from ⟨x.property,y.property⟩))
    exact ⟨O,fun t ht => he ⟨t,ht⟩⟩
  · push_neg at h
    refine ⟨LinearIsometryEquiv.refl ℝ E,fun x hx => ?_⟩
    have hh := (data x hx).self_of_nhds
    simp [kernel,h x hx] at hh
    have hz : ⟪q x,q x⟫ = 0 := by nlinarith
    have hqz : q x = 0 := inner_self_eq_zero.mp hz
    simp [h x hx,hqz]

#print axioms signs
#print axioms global
end AnalyticGram
