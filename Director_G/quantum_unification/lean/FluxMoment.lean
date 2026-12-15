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
import Mathlib.Tactic.Positivity

namespace FluxMoment

/- Pass from finite Carathéodory–Fejér first-coefficient bounds to
the lower bound on the second moment. The sampled bound is an input. -/
open Real Set Filter Topology MeasureTheory
noncomputable def angle (n : ℕ) := (π/2) / ((n:ℝ)+2)

theorem angle_pos (n : ℕ) : 0 < angle n := by
  unfold angle
  exact div_pos (by linarith [pi_pos]) (by linarith [Nat.cast_nonneg (α := ℝ) n])

theorem tends : Tendsto angle atTop (𝓝 0) := by
  have ha : Tendsto (fun n : ℕ => (n:ℝ)+2) atTop atTop :=
    tendsto_atTop_mono (fun n => le_add_of_nonneg_right (by norm_num : (0:ℝ) ≤ 2))
      tendsto_natCast_atTop_atTop
  exact ha.const_div_atTop _

theorem quotient : Tendsto (fun n => sin (angle n) / angle n) atTop (𝓝 1) := by
  have hz : Tendsto angle atTop (𝓝[≠] 0) :=
    tendsto_inf.mpr ⟨tends,tendsto_principal.mpr
      (Eventually.of_forall (fun n => (angle_pos n).ne'))⟩
  have h := ((hasDerivAt_sin 0).tendsto_slope_zero.comp hz)
  simpa only [Function.comp_def, zero_add, sin_zero, sub_zero, cos_zero, smul_eq_mul,
    div_eq_mul_inv, mul_comm] using h

theorem limit_value :
    Tendsto (fun n : ℕ => ((n:ℝ)*sin (angle n))^2) atTop (𝓝 (π^2/4)) := by
  have h := ((tendsto_const_nhds (x := π/2)).sub (tends.const_mul 2)).mul quotient
  have a : (fun n : ℕ => (n:ℝ)*sin (angle n)) =
      (fun n : ℕ => (π/2-2*angle n) * (sin (angle n)/angle n)) := by
    funext n
    have he : ((n:ℝ)+2)*angle n=π/2 := by
      unfold angle
      field_simp
      ring
    rw [← he, ← sub_mul]
    have hp := (angle_pos n).ne'
    field_simp
    ring
  have ht : Tendsto (fun n : ℕ => (n:ℝ)*sin (angle n)) atTop (𝓝 (π/2)) := by
    rw [a]
    simpa using h
  convert ht.pow 2 using 2
  ring

theorem finite_test (n : ℕ) (hn : 0 < n) (a v : ℝ)
    (fejer : a ≤ cos (π/((n:ℝ)+2)))
    (moment : 2*(1-a) ≤ (2/(n:ℝ))^2*v) :
    ((n:ℝ)*sin (angle n))^2 ≤ v := by
  have hc : cos (π/((n:ℝ)+2))=1-2*sin (angle n)^2 := by
    have he : π/((n:ℝ)+2)=2*angle n := by unfold angle; ring
    rw [he,cos_two_mul']
    linarith [sin_sq_add_cos_sq (angle n)]
  have h : 4*sin (angle n)^2 ≤ (2/(n:ℝ))^2*v := by linarith
  have hn' : (0:ℝ)<n := by exact_mod_cast hn
  rw [div_pow, div_mul_eq_mul_div] at h
  have hk := (le_div_iff₀ (pow_pos hn' 2)).mp h
  nlinarith only [hk]

theorem moment_bound (v : ℝ) (a : ℕ → ℝ)
    (fejer : ∀ n : ℕ, 0 < n → a n ≤ cos (π/((n:ℝ)+2)))
    (moment : ∀ n : ℕ, 0 < n → 2*(1-a n) ≤ (2/(n:ℝ))^2*v) :
    π^2/4 ≤ v := by
  apply le_of_tendsto limit_value
  filter_upwards [eventually_ge_atTop 1] with n hn
  exact finite_test n hn (a n) v (fejer n hn) (moment n hn)

theorem law (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (hv : Integrable (fun y : ℝ => y^2) μ)
    (hf : ∀ n : ℕ, 0 < n →
      (∫ y, cos (2/(n:ℝ)*y) ∂μ) ≤ cos (π/((n:ℝ)+2))) :
    π^2/4 ≤ ∫ y : ℝ, y^2 ∂μ := by
  apply moment_bound _ (fun n => ∫ y, cos (2/(n:ℝ)*y) ∂μ) hf
  intro n _
  let a := 2/(n:ℝ)
  have hcos : Integrable (fun y => cos (a*y)) μ := by
    apply (integrable_const (μ := μ) (1:ℝ)).mono'
    · exact (continuous_cos.comp (continuous_const.mul continuous_id')).aestronglyMeasurable
    · exact Eventually.of_forall fun y => by
        rw [Real.norm_eq_abs]
        exact abs_cos_le_one _
  have h := integral_mono ((integrable_const (μ:=μ) (1:ℝ)).sub
      (hv.const_mul (a^2/2))) hcos (by
        intro y
        change 1 - a^2/2*y^2 ≤ cos (a*y)
        linarith only [one_sub_sq_div_two_le_cos (x:=a*y)])
  change (∫ y, 1 - a^2/2*y^2 ∂μ) ≤ _ at h
  rw [integral_sub (integrable_const _) (hv.const_mul _), integral_const_mul,
      integral_const] at h
  simp [Measure.real] at h
  change 2*(1-(∫ y, cos (a*y) ∂μ)) ≤ a^2*_
  linarith only [h]

#print axioms angle_pos
#print axioms tends
#print axioms quotient
#print axioms limit_value
#print axioms finite_test
#print axioms moment_bound
#print axioms law
end FluxMoment
