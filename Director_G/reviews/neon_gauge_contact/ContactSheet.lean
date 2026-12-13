import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ContactSheet

/-- At K=0, a=cos(χ/2), h=sin(χ/2), s=sin θ, and d is the positive
    normalization of 1-s*exp(iχ/2). The product is sin Ω * sin(χ-Ω)
    on the lower candidate branch. Strict positivity selects the gap pole. -/
theorem negative_branch (s a h d : ℝ) (hs : 0 < s) (hh : 0 < h)
    (hd : 0 < d) (hsa : 0 < 1 - s*a) :
    0 < (-2*s*h*(1-s*a)/d) * (2*h*(a-s)/d) ↔ a < s := by
  have htwo : (0 : ℝ) < 2 := by linarith
  have hf : 0 < (2*s*h*(1-s*a)/d)*(2*h/d) :=
    mul_pos (div_pos (mul_pos (mul_pos (mul_pos htwo hs) hh) hsa) hd)
      (div_pos (mul_pos htwo hh) hd)
  have heq : (-2*s*h*(1-s*a)/d) * (2*h*(a-s)/d) =
      ((2*s*h*(1-s*a)/d)*(2*h/d))*(s-a) := by ring
  rw [heq, mul_pos_iff_of_pos_left hf, sub_pos]

/-- With p=+iκ on the positive-energy sheet the printed phase's
    numerator is Eu-κ and its denominator Eu+κ. -/
theorem upper_point (E u κ : ℝ) (hk : 0 < κ) (hp : E*u = κ) :
    E*u-κ = 0 ∧ 0 < E*u+κ := by
  constructor <;> linarith

end ContactSheet
