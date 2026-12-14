import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.MeasureTheory.Measure.Typeclasses.Probability
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- The geometric average of the scalar efficiencies t/(t+w)
   lies below its supporting line at any positive budget b. -/
namespace EnergyTangent
open MeasureTheory Real
variable {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
  (W : Ω → ℝ) (t b : ℝ)
noncomputable def score (x : ℝ) : ℝ :=
  x * exp (-(∫ z, log (x + W z) ∂μ))

theorem slope_ratio (w : ℝ) (hw : 0 < w) (ht : 0 < t) (hb : 0 < b) :
    t*(b+w)/(b*(t+w)) ≤ 1 + (t-b)*(w/(b*(b+w))) := by
  field_simp
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  linarith [mul_nonneg (mul_nonneg hb.le hw.le) (sq_nonneg (t-b))]

theorem logs (w q : ℝ) (hw : 0 < w) (ht : 0 < t) (hb : 0 < b)
    (hq : 0 < q) :
    q * (log t - log b - log q + log (b+w) - log (t+w)) ≤
      1 + (t-b)*(w/(b*(b+w))) - q := by
  have h := log_le_sub_one_of_pos
    (show 0 < t*(b+w)/(b*(t+w))/q by positivity)
  rw [log_div (by positivity) hq.ne',log_div (by positivity) (by positivity),
    log_mul ht.ne' (by positivity),log_mul hb.ne' (by positivity)] at h
  have hh := mul_le_mul_of_nonneg_left h hq.le
  rw [mul_sub q _ 1,mul_div_cancel₀ _ hq.ne',mul_one] at hh
  linarith [slope_ratio t b w hw ht hb]

theorem tangent (hW : ∀ z, 0 < W z) (ht : 0 < t) (hb : 0 < b)
    (it : Integrable (fun z => log (t+W z)) μ)
    (ib : Integrable (fun z => log (b+W z)) μ)
    (id : Integrable (fun z => W z/(b*(b+W z))) μ) :
    score μ W t ≤ score μ W b +
      (t-b)*((∫ z, W z/(b*(b+W z)) ∂μ)*score μ W b) := by
  have sb : 0 < score μ W b := by unfold score; positivity
  have st : 0 < score μ W t := by unfold score; positivity
  let q := score μ W t / score μ W b
  have hq : 0 < q := div_pos st sb
  let k := log t - log b - log q
  have hk : k + (∫ z, log (b+W z) ∂μ) - (∫ z, log (t+W z) ∂μ) = 0 := by
    unfold k q
    rw [log_div st.ne' sb.ne']
    unfold score
    rw [log_mul ht.ne' (exp_pos _).ne',log_mul hb.ne' (exp_pos _).ne',log_exp,log_exp]
    ring
  have ik : Integrable (fun _ : Ω => k) μ := integrable_const k
  have i1 : Integrable (fun _ : Ω => (1:ℝ)) μ := integrable_const 1
  have iq : Integrable (fun _ : Ω => q) μ := integrable_const q
  have hl := integral_mono (μ:=μ)
    ((((ik.add ib).sub it)).const_mul q)
    ((i1.add (id.const_mul (t-b))).sub iq)
    (fun z => logs t b (W z) q (hW z) ht hb hq)
  have ikb : Integrable (fun z => k + log (b+W z)) μ := ik.add ib
  have iwd : Integrable (fun z => (t-b) * (W z/(b*(b+W z)))) μ :=
    id.const_mul (t-b)
  have ia : Integrable (fun z => 1+(t-b) * (W z/(b*(b+W z)))) μ := i1.add iwd
  rw [integral_const_mul] at hl
  simp only [Pi.sub_apply, Pi.add_apply] at hl
  rw [integral_sub ikb it,integral_add ik ib,integral_sub ia iq,
    integral_add i1 iwd,integral_const_mul] at hl
  simp [Measure.real, hk] at hl
  have step : q ≤ 1 + (t-b)*(∫ z, W z/(b*(b+W z)) ∂μ) := by linarith
  have last := (div_le_iff₀ sb).mp step
  linarith

#print axioms slope_ratio
#print axioms logs
#print axioms tangent
end EnergyTangent
