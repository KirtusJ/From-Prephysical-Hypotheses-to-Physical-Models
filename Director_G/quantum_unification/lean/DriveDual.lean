import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.MeasureTheory.Measure.Typeclasses.Probability

namespace DriveDual

/- The support-plane identities and the mean constraint in the
two-level optimization. The global pointwise inequality is an
explicit premise of the integral theorem. -/
open MeasureTheory

theorem ratio (x E p u : ℝ) (hx : 0<x) (hxE : 2*E<x) (hp : p*x=E)
    (h : (x-2*E)/(x-E)=x*u) :
    1-2*p=(1-p)*x*u := by
  have h₁ : 0<x-E := by linarith
  have d := (div_eq_iff h₁.ne').mp h
  apply mul_left_cancel₀ hx.ne'
  rw [← hp] at d
  linarith only [d]

theorem contact (p c s q x d : ℝ)
    (hc : 1-c=2*s*s)
    (hs : 1-2*p=(1-p)*x*d*q) :
    (1-2*p)*(1-c)=x*d*(1-p)*(2*s*(q*s)) := by
  rw [hc,hs]
  ring

theorem bias (p c s : ℝ) (h : c^2+s^2=1) :
    1-((1-p+p*c)^2+(p*s)^2)=2*p*(1-p)*(1-c) := by
  linarith only [congrArg (fun a => p^2*a) h]

theorem value (p g c x l E : ℝ) (eq : g=c+l*x) (hp : p*x=E) :
    (1-p)*g+p*c=g-l*E := by
  rw [eq,← hp]; ring

variable {T : Type*} [MeasurableSpace T]

theorem supporting (μ : Measure T) [IsProbabilityMeasure μ]
    (cost f : T → ℝ) (g l E : ℝ) (hl : 0<l)
    (hc : Integrable cost μ) (hf : Integrable f μ)
    (en : ∫ t, cost t ∂μ ≤ E)
    (point : ∀ t, g ≤ f t+l*cost t) :
    g-l*E ≤ ∫ t, f t ∂μ := by
  have h := integral_mono (integrable_const g : Integrable (fun _ : T => g) μ)
    (hf.add (hc.const_mul l)) (fun t => point t)
  change (∫ _ : T, g ∂μ) ≤ ∫ t, f t + l*cost t ∂μ at h
  rw [integral_add hf (hc.const_mul l), integral_const_mul, integral_const] at h
  simp [Measure.real] at h
  linarith only [h,mul_le_mul_of_nonneg_left en hl.le]

theorem budget_tight (l E e f g : ℝ) (hl : 0<l) (he : e ≤ E)
    (eq : g-l*E=f) (hs : g ≤ f+l*e) : e=E := by
  exact le_antisymm he (le_of_mul_le_mul_left (by linarith only [eq,hs] : l*E ≤ l*e) hl)

theorem lossless (p t : ℝ) (h : 4*p*(1-p)*t=1) (ht : t≤1)
    (hp : 0≤p) (hq : p≤1) : p=1/2 ∧ t=1 := by
  have h1 : 1 ≤ 4*p*(1-p) := by
    linarith only [h,mul_le_mul_of_nonneg_left ht (mul_nonneg
      (mul_nonneg (show (0:ℝ) ≤ 4 by norm_num) hp) (sub_nonneg.mpr hq))]
  have ha : (p-1/2)^2=0 := by nlinarith [sq_nonneg (p-1/2)]
  have hb := sub_eq_zero.mp (sq_eq_zero_iff.mp ha)
  rw [hb] at h
  exact ⟨hb,by linarith⟩

#print axioms ratio
#print axioms contact
#print axioms bias
#print axioms value
#print axioms supporting
#print axioms budget_tight
#print axioms lossless
end DriveDual
