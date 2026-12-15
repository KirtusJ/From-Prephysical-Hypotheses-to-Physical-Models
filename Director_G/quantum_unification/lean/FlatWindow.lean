import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.MeasureTheory.Integral.Bochner.Basic

namespace FlatWindow

open MeasureTheory

theorem mode_bound {d e k h : ℝ} (hD : d^2 ≤ 4*e*(e+k)) (hk : 0 ≤ k)
    (he : 0 ≤ e) :
    -2*(h*d) ≤ (4+h^2)*e + k*h^2 := by
  apply le_of_sq_le_sq _ (by positivity)
  have a := mul_le_mul_of_nonneg_left hD (show 0 ≤ 4*h^2 by positivity)
  linarith [sq_nonneg (4*e - h^2*(e+k))]

theorem determinant {f g e d k : ℝ}
    (E : 2*e = g+k^2*f-k) (D : d = g-k^2*f) (fg : 1/4 ≤ f*g) :
    d^2 ≤ 4*e*(e+k) := by
  have a : 4*e*(e+k) - d^2 = k^2*(4*f*g-1) := by
    rw [D, show e = (g+k^2*f-k)/2 by linarith]
    ring
  have b := mul_nonneg (sq_nonneg k) (show 0 ≤ 4*f*g-1 by linarith)
  linarith

theorem sample {α : Type*} [MeasurableSpace α] {μ : Measure α}
    {e k d h : α → ℝ} {a : ℝ}
    (energy : Integrable e μ)
    (weighted : Integrable (fun x => k x*(h x)^2) μ)
    (correlation : Integrable (fun x => h x*d x) μ)
    (gap : Integrable (fun x => (1-(h x)^2)*e x) μ)
    (modal : ∀ x, (d x)^2 ≤ 4*e x*(e x+k x))
    (kp : ∀ x, 0 ≤ k x)
    (ep : ∀ x, 0 ≤ e x)
    (balance : 4*((∫ x, e x ∂μ) + a) + (∫ x, h x*d x ∂μ) = 0) :
    3*(∫ x, e x ∂μ) + 8*a + (∫ x, (1-(h x)^2)*e x ∂μ) ≤ ∫ x, k x*(h x)^2 ∂μ := by
  have bound := integral_mono ((correlation.const_mul (-2)).add gap)
      ((energy.const_mul 5).add weighted) (fun x => by
        change -2*(h x*d x) + (1-(h x)^2)*e x ≤ 5*e x + k x*(h x)^2
        linarith [mode_bound (h := h x) (modal x) (kp x) (ep x)])
  rw [integral_add' (correlation.const_mul (-2)) gap, integral_add' (energy.const_mul 5) weighted,
    integral_const_mul, integral_const_mul] at bound
  linarith

theorem strict {s c a t : ℝ} (p : 0 ≤ a) (q : 0 < c) (h : 3*s + 8*a + c ≤ t) :
    s+a < t/3 := by linarith

#print axioms mode_bound
#print axioms determinant
#print axioms sample
#print axioms strict
end FlatWindow
