import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Data.Real.Pi.Bounds
import Mathlib.MeasureTheory.Integral.Bochner.Basic

namespace FluxSpeed

/- The tangent construction and probability-law upper bound. Energy positivity
is an input here. There is no assumption about microscopic spectral form. -/
open Real Set MeasureTheory

noncomputable def g (x : ℝ) := 2*(1-cos x)
noncomputable def b (a : ℝ) := g a - 2*a*sin a
noncomputable def D (a x : ℝ) := b a + 2*sin a*x - g x

theorem g_deriv (x : ℝ) : HasDerivAt g (2*sin x) x := by
  unfold g
  convert ((hasDerivAt_cos x).const_sub 1).const_mul 2 using 1
  ring

theorem b_deriv (x : ℝ) : HasDerivAt b (-(2*x*cos x)) x := by
  unfold b
  convert (g_deriv x).sub (((hasDerivAt_id' x).const_mul 2).mul (hasDerivAt_sin x)) using 1
  ring

theorem rise : StrictMonoOn b (Icc (π/2) π) := by
  apply strictMonoOn_of_deriv_pos (convex_Icc _ _)
  · exact fun x _ => (b_deriv x).continuousAt.continuousWithinAt
  intro x hx
  rw [interior_Icc] at hx
  rw [(b_deriv x).deriv]
  have hp := pi_pos
  have hc := cos_neg_of_pi_div_two_lt_of_lt hx.1 (by linarith [hx.2])
  exact neg_pos.mpr (mul_neg_of_pos_of_neg (by linarith [hx.1]) hc)

theorem tangent_exists : ∃! t : ℝ, t ∈ Icc (π/2) π ∧ b t = 0 := by
  have hc : ContinuousOn b (Icc (π/2) π) :=
    fun x _ => (b_deriv x).continuousAt.continuousWithinAt
  have ilo : b (π/2) < 0 := by
    unfold b g
    rw [cos_pi_div_two, sin_pi_div_two]
    linarith [pi_gt_three]
  have ihi : 0 < b π := by
    simp [b,g]
  obtain ⟨x,hx,h0⟩ := intermediate_value_Icc (by linarith [pi_pos] : π/2 ≤ π)
    hc (show (0:ℝ) ∈ Icc (b (π/2)) (b π) from ⟨ilo.le,ihi.le⟩)
  refine ⟨x, ⟨hx,h0⟩, ?_⟩
  intro y hy
  exact rise.injOn hy.1 hx (hy.2.trans h0.symm)

theorem excess_deriv (a x : ℝ) : HasDerivAt (D a) (2*sin a-2*sin x) x := by
  unfold D
  convert (((hasDerivAt_id' x).const_mul (2*sin a)).const_add (b a)).sub (g_deriv x) using 1
  ring

theorem reflect_sin {x y : ℝ} (h : π/2 ≤ x) (hxy : x ≤ y) (hy : y ≤ π) :
    sin y ≤ sin x := by
  rw [← sin_pi_sub x, ← sin_pi_sub y]
  exact sin_le_sin_of_le_of_le_pi_div_two (by linarith [pi_pos])
    (by linarith) (by linarith)

theorem support (a x : ℝ) (ha : a ∈ Icc (π/2) π) (hb : 0 ≤ b a)
    (hx : 0 ≤ x) : g x ≤ b a + 2*sin a*x := by
  have hp := pi_pos
  have alo := ha.1
  have ahi := ha.2
  have sub : π-a ≤ π/2 := by linarith
  have apos : 0 ≤ a := by linarith
  have hc : Continuous (D a) := continuous_iff_continuousAt.mpr
    fun y => (excess_deriv a y).continuousAt
  have hd : Differentiable ℝ (D a) := fun y => (excess_deriv a y).differentiableAt
  have da : D a a = 0 := by unfold D b; ring
  apply sub_nonneg.mp
  change 0 ≤ D a x
  by_cases h1 : x ≤ π-a
  · have h : MonotoneOn (D a) (Icc 0 (π-a)) := by
      apply monotoneOn_of_deriv_nonneg (convex_Icc _ _) hc.continuousOn hd.differentiableOn
      intro y hy
      have hy' : y ∈ Icc 0 (π-a) := interior_subset hy
      have hs := sin_le_sin_of_le_of_le_pi_div_two
        (by linarith [hy'.1] : -(π/2) ≤ y) sub hy'.2
      rw [sin_pi_sub] at hs
      rw [(excess_deriv a y).deriv]
      linarith
    have h0 : 0 ≤ D a 0 := by simpa [D,g] using hb
    exact h0.trans (h ⟨le_rfl, hx.trans h1⟩ ⟨hx,h1⟩ hx)
  by_cases h2 : x ≤ a
  · have h : AntitoneOn (D a) (Icc (π-a) a) := by
      apply antitoneOn_of_deriv_nonpos (convex_Icc _ _) hc.continuousOn hd.differentiableOn
      intro y hy
      have hy' : y ∈ Icc (π-a) a := interior_subset hy
      rw [(excess_deriv a y).deriv]
      by_cases h3 : y ≤ π/2
      · have hs := sin_le_sin_of_le_of_le_pi_div_two
          (by linarith : -(π/2) ≤ π-a) h3 hy'.1
        rw [sin_pi_sub] at hs
        linarith
      · linarith [reflect_sin (le_of_not_ge h3) hy'.2 ahi]
    exact da ▸ h ⟨le_of_not_ge h1,h2⟩ ⟨by linarith,le_rfl⟩ h2
  have h : MonotoneOn (D a) (Icc a π) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc _ _) hc.continuousOn hd.differentiableOn
    intro y hy
    have hy' : y ∈ Icc a π := interior_subset hy
    rw [(excess_deriv a y).deriv]
    linarith [reflect_sin alo hy'.1 hy'.2]
  by_cases h3 : x ≤ π
  · exact da ▸ h ⟨le_rfl,ahi⟩ ⟨le_of_not_ge h2,h3⟩ (le_of_not_ge h2)
  have hh : 0 ≤ D a π := da ▸ h ⟨le_rfl,ahi⟩ ⟨ahi,le_rfl⟩ ahi
  have hs := mul_nonneg (sin_nonneg_of_nonneg_of_le_pi apos ahi)
    (sub_nonneg.mpr (le_of_not_ge h3))
  unfold D g at hh ⊢
  rw [cos_pi] at hh
  linarith [neg_one_le_cos x]

theorem expected (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (X : ℝ → ℝ) (hX : Integrable X μ) (hn : ∀ x, 0 ≤ X x)
    (a r : ℝ) (ha : a ∈ Icc (π/2) π) (hb : 0 ≤ b a)
    (hr : (∫ x, X x ∂μ) ≤ r) :
    (∫ x, g (X x) ∂μ) ≤ b a + 2*sin a*r := by
  have hg : Integrable (fun x => g (X x)) μ := by
    have hc : Continuous g := continuous_iff_continuousAt.mpr fun y => (g_deriv y).continuousAt
    refine (integrable_const (μ := μ) (4:ℝ)).mono'
      (hc.comp_aestronglyMeasurable hX.aestronglyMeasurable) ?_
    apply Filter.Eventually.of_forall
    intro x
    rw [Real.norm_eq_abs,abs_le]
    unfold g
    constructor <;> linarith [neg_one_le_cos (X x), cos_le_one (X x)]
  have hy : Integrable (fun x => b a + 2 * sin a * X x) μ :=
    (integrable_const (b a)).add (hX.const_mul (2*sin a))
  have hi := integral_mono hg hy (fun x => support a (X x) ha hb (hn x))
  rw [integral_add (integrable_const _) (hX.const_mul _),integral_const,
    integral_const_mul] at hi
  have hs := sin_nonneg_of_nonneg_of_le_pi (by linarith [ha.1,pi_pos]) ha.2
  simp [Measure.real] at hi
  exact hi.trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left hr (show 0 ≤ 2*sin a by linarith)))

#print axioms g_deriv
#print axioms b_deriv
#print axioms rise
#print axioms tangent_exists
#print axioms excess_deriv
#print axioms reflect_sin
#print axioms support
#print axioms expected
end FluxSpeed
