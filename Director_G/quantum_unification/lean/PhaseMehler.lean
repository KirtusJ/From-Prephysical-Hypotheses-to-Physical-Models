import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace PhaseMehler

/- Gaussian exponents and the constants in the two limits.
No numerical quadrature enters these equalities. -/

theorem square_column (s x y : ℝ) (hs : 0 ≤ s) (h : s < 1) :
    -x^2/2 + (2*s*x*y - s^2*(x^2+y^2))/(1-s^2) =
    -((1+s^2)*x-2*s*y)^2/(2*(1-s^2)*(1+s^2)) +
        s^2*y^2/(1+s^2) := by
  have hp : 0 < 1-s^2 := by nlinarith
  have hq : 0 < 1+s^2 := by nlinarith
  field_simp
  ring

theorem root_column (s y : ℝ) :
    -y^2/2 + s^2*y^2/(2*(1+s^2)) = -y^2/(2*(1+s^2)) := by
  have hq : 0 < 1+s^2 := by nlinarith
  field_simp
  ring

theorem fourth_power (s v : ℝ) (hs : 0 ≤ s) (h : s < 1)
    (hv : (1-s^4)*v^4=(1+s^2)^2) :
    v^4=(1+s^2)/(1-s^2) := by
  have hp : 0 < 1-s^2 := by nlinarith
  have hq : 0 < 1+s^2 := by nlinarith
  rw [eq_div_iff hp.ne']
  apply mul_right_cancel₀ hq.ne'
  calc
    _ = (1-s^4)*v^4 := by ring
    _ = _ := hv.trans (by ring)

theorem odd_harmonics (x y : ℝ) (e : y=x/2^5) :
    (3/4)*(x-y)=(93/128)*x := by rw [e]; ring

theorem alternating_harmonics (x y : ℝ) (e : y=x/2^5) :
    (3/4)*(x-2*y)=(90/128)*x := by rw [e]; ring

theorem coefficient (π T r v c : ℝ) (hp : π ≠ 0)
    (hv : v=4*π/3*(2*T*r^3+3*π/2*r^2*T^2+4*r*T^3+3*π/8*T^4))
    (hc : c=v*(π^2/2)/(2*(2*π)^4)) :
    c=T^4/128 + r*T^3/(12*π) + r^2*T^2/32 + r^3*T/(24*π) := by
  rw [hc,hv]
  field_simp
  ring

theorem intermediate (s p : ℝ) (h : p=(1-s^2)/2) :
    (1+s^2)/(1-s^2) = (1-p)/p := by
  rw [h]
  rw [show 1-(1-s^2)/2=(1+s^2)/2 by ring]
  by_cases z : 1-s^2 = 0
  · simp [z]
  field_simp

#print axioms square_column
#print axioms root_column
#print axioms fourth_power
#print axioms odd_harmonics
#print axioms alternating_harmonics
#print axioms coefficient
#print axioms intermediate
end PhaseMehler
