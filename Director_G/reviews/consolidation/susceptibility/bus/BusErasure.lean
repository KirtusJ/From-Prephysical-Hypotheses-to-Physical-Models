import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
namespace BusErasure

-- Four sectors: vacuum, single survivor, double on one side, double split.
-- Scores below use all trials; visibility c=1 corresponds to stable common phase.
noncomputable def score (η c : ℝ) :=
  (1-η)^2*2 + 2*η*(1-η)*0 + η^2/2*2 + η^2/2*(Real.sqrt 2*(1+c))
theorem sector_normalization (η : ℝ) :
    (1-η)^2 + 2*η*(1-η) + η^2/2 + η^2/2 = 1 := by ring
theorem margin (η : ℝ) : score η 1-2=η*((3+Real.sqrt 2)*η-4) := by
  unfold score; ring
theorem sharp (η : ℝ) (h : 0≤η) : 2 < score η 1 ↔ 4/(3+Real.sqrt 2)<η := by
  have hp : 0 < 3 + Real.sqrt 2 := by positivity
  have k := margin η
  constructor
  · intro hv
    have pos : 0<η*((3+Real.sqrt 2)*η-4) := by linarith
    have factors := (mul_pos_iff.mp pos).resolve_right (fun hc => (not_lt.mpr h) hc.1)
    apply (div_lt_iff₀ hp).mpr
    linarith [factors.2]
  · intro hv
    have hη := lt_trans (div_pos (by norm_num : (0:ℝ)<4) hp) hv
    have ht := (div_lt_iff₀ hp).mp hv
    have hf : 0 < (3+Real.sqrt 2)*η-4 := by linarith
    linarith [mul_pos hη hf]
theorem critical_numeric : (906:ℝ)/1000 < 4/(3+Real.sqrt 2) ∧
    4/(3+Real.sqrt 2) < (907:ℝ)/1000 := by
  have hp : 0 < 3 + Real.sqrt 2 := by positivity
  have hs := Real.sq_sqrt (by norm_num : (0:ℝ)≤2)
  constructor
  · apply (lt_div_iff₀ hp).mpr
    nlinarith [Real.sqrt_nonneg 2]
  · apply (div_lt_iff₀ hp).mpr
    nlinarith [Real.sqrt_nonneg 2]
#print axioms sharp
end BusErasure
