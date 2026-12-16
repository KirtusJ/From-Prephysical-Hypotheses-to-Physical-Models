import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.Calculus.Deriv.MeanValue

namespace FoldDetector

open Filter Topology

/- Estimates on the characteristic triangle. The free velocity pulse gives
   1/2 at the observation event. The inputs are nonnegative norm bounds. -/
theorem pulse_positive (w d k v : ℝ) (hw : 0 ≤ w) (hk : k ≤ 1/3)
    (ht : w ≤ 1/2+d) (hdf : d ≤ k*w) (hv : 1/2-v ≤ d) :
    1/4 ≤ v := by
  nlinarith [mul_le_mul_of_nonneg_right hk hw]

theorem equal_density (l r : ℝ) (hd : l*r=0) :
    (l+r)^2 = (l-r)^2 := by nlinarith

theorem gram (a b c : ℝ) :
    ((a+c)^2 - (a^2+2*b^2+c^2))/2 = a*c-b^2 := by ring

theorem pulse_cross (k l r : ℝ) (hk : k ≠ 0) (hl : l ≠ 0) (hr : r ≠ 0) :
    k*(l+r)^2 ≠ k*(l-r)^2 := by
  intro he
  have h : 4*k*l*r = 0 := by linarith
  exact (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) hk) hl) hr) h

/- Given the two normalized limits, arbitrary terms of higher order
   preserve the distinction on a whole sufficiently small interval. -/
theorem separation (k l r : ℝ) (f g : ℝ → ℝ)
    (hk : k ≠ 0) (hl : l ≠ 0) (hr : r ≠ 0)
    (hf : Tendsto (fun t => f t/t^2) (𝓝[>] (0:ℝ)) (𝓝 (k*(l+r)^2)))
    (hg : Tendsto (fun t => g t/t^2) (𝓝[>] (0:ℝ)) (𝓝 (k*(l-r)^2))) :
    ∀ᶠ t in 𝓝[>] (0:ℝ), f t ≠ g t := by
  have h : k*(l+r)^2-k*(l-r)^2 ≠ 0 := sub_ne_zero.mpr (pulse_cross k l r hk hl hr)
  filter_upwards [(hf.sub hg).eventually (isOpen_ne_fun continuous_id continuous_const |>.mem_nhds h)] with t ht
  intro he
  apply ht
  change f t/t^2-g t/t^2 = 0
  rw [he, sub_self]

#print axioms pulse_positive
#print axioms equal_density
#print axioms gram
#print axioms pulse_cross
#print axioms separation
end FoldDetector
