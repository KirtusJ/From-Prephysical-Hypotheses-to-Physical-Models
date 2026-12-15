import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace RingsVirial

/- Local identities for v = sqrt(r) times the scalar.
t = v_eta, x = v_r, u = v_rr, d = v_eta,r, P = potential. -/

theorem current (x t u d v P D : ℝ) :
    (u + P*v)*x + t*d =
    (2*x*u+2*t*d + D*v^2 + 2*P*v*x)/2 - D*v^2/2 := by
  ring

theorem weighted (s x t u d v P D : ℝ) :
    s*((u+P*v)*x+t*d) =
    (x^2+t^2+P*v^2)/2 + s*(2*x*u+2*t*d + D*v^2 + 2*P*v*x)/2 -
    (x^2+t^2-P*v^2)/2 - (2*P + s*D)*v^2/2 := by
  ring

theorem potential (r a : ℝ) (hr : 0 < r) :
    2*(1/(4*r^2))+(r-a)*(-1/(2*r^3)) = a/(2*r^3) := by
  field_simp
  ring

theorem gradient (r a y p : ℝ) (hr : 0 < r) :
    (r-a)^2 * (r*p^2+y*p+y^2/(4*r)) =
    (r-a)^2*r*p^2+((r-a)*y^2+(r-a)^2*y*p)+
      ((r-a)^2/(4*r)-(r-a))*y^2 := by
  field_simp
  ring

theorem correction {a r : ℝ} (ha : 0 < a) (hr : a ≤ r) :
    (r-a)^2/(4*r) - (r-a) ≤ 0 := by
  rw [sub_nonpos, div_le_iff₀ (by linarith : 0 < 4*r)]
  nlinarith [mul_nonneg (show 0 ≤ r-a by linarith) (show 0 ≤ 3*r+a by linarith)]

theorem window {t L e h v f g : ℝ} (hv : 0 ≤ v)
    (hF : g-f = L*h - t*e - v)
    (hi : f ≤ L*e) (hf : -L*e ≤ g) :
    (t-2*L)*e ≤ L*h := by linarith

theorem bound {t L e h p : ℝ} (hL : 0 < L) (ht : 2*L < t)
    (hF : (t-2*L)*e ≤ L*h) (hp : h ≤ t*p) :
    e ≤ L*t*p/(t-2*L) := by
  rw [le_div_iff₀ (by linarith : 0 < t-2*L)]
  linarith [mul_le_mul_of_nonneg_left hp hL.le]

#print axioms current
#print axioms weighted
#print axioms potential
#print axioms gradient
#print axioms correction
#print axioms window
#print axioms bound
end RingsVirial
