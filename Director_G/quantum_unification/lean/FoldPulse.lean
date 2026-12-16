import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace FoldPulse

/- The following are algebraic propagation identities at each time.
a = a_scale²/ell, b = m/a, l = 1/ell. D, r and P are as in the paper.
A dot or spatial x in the manuscript is a separate input jet here. -/
theorem derivative_r (S I K b l W X P Zx It alphaX : ℝ) :
    let Pt := -K*X
    let Kt := -b*S
    let Wt := l*P+I*X+alphaX
    let Uxt := -b*Zx+K*alphaX
    It*P+I*Pt+Kt*W+K*Wt-Uxt=(It+K*l)*P-b*(S*W-Zx) := by
  intro Pt Kt Wt Uxt
  unfold Pt Kt Wt Uxt
  ring

theorem derivative_V (S I K a l W X P r Xxx alphaX : ℝ) (metric : S*l=a*I) :
    let Wt := l*P+I*X+alphaX
    let Ux := I*P+K*W-r
    let Zxt := a*Ux+Xxx+S*alphaX
    a*K*W+S*Wt-Zxt = a*r+S*I*X-Xxx := by
  intro Wt Ux Zxt
  unfold Zxt Wt Ux
  linear_combination P*metric

theorem gauss (S K a b Z U Xx alpha : ℝ) :
    let Zt := a*U+Xx+S*alpha
    let Ut := -b*Z+K*alpha
    a*K*U+S*Ut-(-b*S)*Z-K*Zt = -K*Xx := by
  intro Zt Ut
  unfold Zt Ut
  ring

theorem second_derivative (S K I a b l W X P r V It alphaX Xxx : ℝ) :
    let Pt := -K*X
    let rt := (It+K*l)*P-b*V
    let Wt := l*P+I*X+alphaX
    let Zxt := a*(I*P+K*W-r)+Xxx+S*alphaX
    let calcV := a*K*W+S*Wt-Zxt
    a*K*I*P+S*It*P+S*I*Pt+(-b*S)*V+K*calcV-a*K*r-S*rt = -K*Xxx := by
  intro Pt rt Wt Zxt calcV
  unfold calcV Pt rt Wt Zxt
  ring

theorem reconstruct (S K I a l P r W Ux : ℝ)
    (h : I*P+K*W-Ux = r) :
    let Vt := a*r+S*I*l*r
    S*(l*P+I*l*r)+a*K*W-a*Ux - Vt = (S*l-a*I)*P := by
  intro Vt
  unfold Vt
  linear_combination a*h

theorem initial_pulse (S b l D W : ℝ) (hS : S ≠ 0)
    (hb : b ≠ 0) (hl : l ≠ 0) (hD : D ≠ 0) (hW : W ≠ 0) :
    -b*(S*W)*l/D ≠ 0 := by
  exact div_ne_zero (mul_ne_zero (mul_ne_zero (neg_ne_zero.mpr hb) (mul_ne_zero hS hW)) hl) hD

#print axioms derivative_r
#print axioms derivative_V
#print axioms gauss
#print axioms second_derivative
#print axioms reconstruct
#print axioms initial_pulse
end FoldPulse
