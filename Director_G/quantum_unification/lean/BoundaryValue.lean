import Mathlib.MeasureTheory.Integral.DominatedConvergence
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Components of the weighted boundary calculation.
   The analytic factorization, support, and Poisson formula are
   inputs. This file treats the quadratic and real integral steps. -/
namespace BoundaryValue
open MeasureTheory Filter Topology

theorem collapse (w : ℝ) (b : ℂ) (hm : w*‖b‖^2 = 1) :
    ‖b-1‖^2 + (w-1)*‖b‖^2 = 2*(1-b.re) := by
  rw [Complex.sq_norm] at hm
  rw [Complex.sq_norm,Complex.normSq_sub,Complex.sq_norm]
  simp only [Complex.normSq_one,map_one,mul_one]
  linarith

theorem variation (x y d : ℂ) (w : ℝ) :
    ‖x+d‖^2 + (w-1)*‖y+d‖^2 -
    (‖x‖^2 + (w-1)*‖y‖^2) =
    2*((x * (starRingEnd ℂ) d).re + (w-1)*(y * (starRingEnd ℂ) d).re)
       + w*‖d‖^2 := by
  simp only [Complex.sq_norm,Complex.normSq_add]
  ring

variable (μ : Measure ℝ) (f : ℝ → ℝ)
theorem boundary_limit
    (hm : Measurable f) (ha : ∀ᵐ x ∂μ, x ≠ -1)
    (hint : Integrable (fun x => f x / (x+1)^2) μ) :
    Tendsto (fun y : ℝ => ∫ x, f x / ((x+1)^2+y^2) ∂μ)
      (𝓝 0) (𝓝 (∫ x, f x/(x+1)^2 ∂μ)) := by
  refine tendsto_integral_filter_of_dominated_convergence
    (fun x => ‖f x/(x+1)^2‖) ?_ ?_ hint.norm ?_
  · exact Eventually.of_forall fun y =>
      (hm.div ((measurable_id.add_const (1:ℝ)).pow_const 2 |>.add_const (y^2))).aestronglyMeasurable
  · refine Eventually.of_forall fun y => ?_
    filter_upwards [ha] with x hx
    have hp : 0 < (x+1)^2 := sq_pos_of_ne_zero (by intro h; apply hx; linarith)
    simp only [Real.norm_eq_abs,abs_div,abs_of_pos hp,
       abs_of_pos (add_pos_of_pos_of_nonneg hp (sq_nonneg y))]
    exact div_le_div_of_nonneg_left (abs_nonneg _) hp (le_add_of_nonneg_right (sq_nonneg y))
  · filter_upwards [ha] with x hx
    have hp : 0 < (x+1)^2 := sq_pos_of_ne_zero (by intro h; apply hx; linarith)
    have hlim : Tendsto (fun y : ℝ => (x+1)^2+y^2) (𝓝 0) (𝓝 ((x+1)^2)) := by
      simpa using ((tendsto_const_nhds (x:=(x+1)^2)).add
        ((tendsto_id (x:=𝓝 (0:ℝ))).pow 2))
    exact tendsto_const_nhds.div hlim hp.ne'

#print axioms collapse
#print axioms variation
#print axioms boundary_limit
end BoundaryValue
