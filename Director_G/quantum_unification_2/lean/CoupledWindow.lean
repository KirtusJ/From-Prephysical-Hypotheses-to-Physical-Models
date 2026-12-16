import Mathlib.Analysis.Calculus.InverseFunctionTheorem.FDeriv
import Mathlib.Analysis.Calculus.ContDiff.FTaylorSeries
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace CoupledWindow

open Filter Topology
/- The regular divided map and its strict derivative are inputs.
   The surjectivity theorem gives small solutions on an actual rectangle,
   with arbitrary prescribed neighbourhood in the unknowns. -/
section Window
variable {P E F : Type} [NormedAddCommGroup P] [NormedSpace ℝ P]
  [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F] [NormedSpace ℝ F]

theorem ontoBlock (D : (P × E) →L[ℝ] F)
    (onto : Function.Surjective (fun x : E => D (0,x))) :
    Function.Surjective ((ContinuousLinearMap.fst ℝ P E).prod D) := by
  rintro ⟨p,z⟩
  obtain ⟨x,hx⟩ := onto (z-D (p,0))
  refine ⟨(p,x),Prod.ext rfl ?_⟩
  change D (p,x) = z
  change D (0,x) = _ at hx
  have e : (p,x) = (0,x) + (p,0) := by simp
  rw [e,map_add,hx,sub_add_cancel]

variable [CompleteSpace P] [CompleteSpace E] [CompleteSpace F]

theorem localWindow (f : P × E → F) (D : (P × E) →L[ℝ] F)
    (hd : HasStrictFDerivAt f D 0) (h : f 0 = 0)
    (onto : Function.Surjective (fun x : E => D (0,x)))
    {U : Set (P × E)} (hu : U ∈ 𝓝 0) :
    ∃ r : ℝ, 0 < r ∧ ∀ p : P, ‖p‖ < r → ∃ x : E, (p,x) ∈ U ∧ f (p,x) = 0 := by
  have ha := (hasStrictFDerivAt_fst (𝕜 := ℝ) (p := (0 : P × E))).prodMk hd
  have hm := ha.map_nhds_eq_of_surj (LinearMap.range_eq_top.mpr (ontoBlock D onto))
  have hne := Filter.image_mem_map (m := fun y : P × E => (y.1,f y)) hu
  rw [hm, h] at hne
  obtain ⟨r,hr,hs⟩ := Metric.mem_nhds_iff.mp hne
  refine ⟨r,hr,?_⟩
  intro p hp
  have hb : (p,(0:F)) ∈ Metric.ball ((0 : P × E).1,(0:F)) r := by
    simp [Metric.mem_ball, Prod.dist_eq, dist_zero_right, hp, hr]
  obtain ⟨⟨q,x⟩,hx,hy⟩ := hs hb
  change (q,f (q,x)) = (p,0) at hy
  have he : q = p := congrArg Prod.fst hy
  subst q
  exact ⟨x,hx,congrArg Prod.snd hy⟩

theorem uniformWindow (res f : (ℝ × ℝ) × E → F)
    (D : ((ℝ × ℝ) × E) →L[ℝ] F)
    (hd : HasStrictFDerivAt f D 0) (h : f 0 = 0)
    (onto : Function.Surjective (fun x : E => D (0,x)))
    (hdv : ∀ᶠ z in 𝓝 (0 : (ℝ × ℝ) × E), res z = z.1.2 ^ 2 • f z)
    {U : Set ((ℝ × ℝ) × E)} (hu : U ∈ 𝓝 0) :
    ∃ r : ℝ, 0 < r ∧ ∀ ε t : ℝ, |ε| < r → |t| < r →
      ∃ x : E, ((ε,t),x) ∈ U ∧ f ((ε,t),x) = 0 ∧ res ((ε,t),x) = 0 := by
  let A := {z : (ℝ × ℝ) × E | res z = z.1.2 ^ 2 • f z}
  have hA : A ∈ 𝓝 0 := hdv
  obtain ⟨r,hr,hw⟩ := localWindow f D hd h onto (inter_mem hu hA)
  refine ⟨r,hr,?_⟩
  intro ε t he ht
  have hb : ‖(ε,t)‖ < r := by
    rw [Prod.norm_def,max_lt_iff,Real.norm_eq_abs,Real.norm_eq_abs]
    exact ⟨he,ht⟩
  obtain ⟨x,⟨hx,hxA⟩,hfx⟩ := hw (ε,t) hb
  refine ⟨x,hx,hfx,?_⟩
  change res ((ε,t),x) = t^2 • f ((ε,t),x) at hxA
  rw [hxA,hfx,smul_zero]

end Window

/- The scalar residual t² x + ε t vanishes on t=0. Its t-linear
   coefficient must vanish on that entire axis for the division used above. -/
theorem noUniformity (r : ℝ) (hr : 0 < r) :
    ∃ ε t : ℝ, |ε| < r ∧ |t| < r ∧ t ≠ 0 ∧
      ∀ x : ℝ, |x| ≤ 1 → t^2*x + ε*t ≠ 0 := by
  refine ⟨r/2,r/4,?_,?_,by positivity,?_⟩
  · rw [abs_of_pos (by positivity : 0 < r/2)]
    linarith
  · rw [abs_of_pos (by positivity : 0 < r/4)]
    linarith
  · intro x hx
    have h1 : 0 < x+2 := by linarith [(abs_le.mp hx).1]
    have e : (r/4)^2*x + r/2*(r/4) = (r/4)^2*(x+2) := by ring
    rw [e]
    positivity

section Response

variable {E F : Type} [AddCommGroup E] [Module ℝ E]
  [AddCommGroup F] [Module ℝ F]

theorem tangentDefect (L : F →ₗ[ℝ] E) (A : E →ₗ[ℝ] E) (B : F →ₗ[ℝ] F)
    (comm : ∀ x, A (L x) = L (B x)) (Z Q : F) (h : E)
    (t : ℝ) (ht : t ≠ 0) (inv : t • h = L Z) (source : B Z = -(t • Q)) :
    A h = -L Q := by
  have step : t • A h = t • (-L Q) := by
    rw [← map_smul,inv,comm,source,map_neg,map_smul,smul_neg]
  have e := congrArg (fun v : E => t⁻¹ • v) step
  simpa only [inv_smul_smul₀ ht] using e

theorem defectNonzero (L : F →ₗ[ℝ] E) (inj : Function.Injective L)
    {Q : F} (hq : Q ≠ 0) : -L Q ≠ 0 := by
  intro he
  apply hq
  apply inj
  rw [map_zero]
  exact neg_eq_zero.mp he
end Response

#print axioms ontoBlock
#print axioms localWindow
#print axioms uniformWindow
#print axioms noUniformity
#print axioms tangentDefect
#print axioms defectNonzero

end CoupledWindow
