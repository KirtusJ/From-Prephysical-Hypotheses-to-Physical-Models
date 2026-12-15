import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace SpectralTensor

/- Angular averages are normalized by the rest frame sphere measure.
   a = tr X, b = tr Y, d = tr(XY) in that frame. -/
noncomputable def spin (a b d : ℝ) := d - a*b/3
noncomputable def tracePart (a b : ℝ) := a*b/3

theorem angular (a b d : ℝ) :
    (a*b+2*d)/15 - a*b/3 - a*b/3 + a*b =
    2/15*(spin a b d + 10*tracePart a b) := by
  unfold spin tracePart
  ring

theorem tensorDensity (a b d s : ℝ) :
    1/8*(s/4)^2*((a*b+2*d)/15 - a*b/3 - a*b/3 + a*b) =
    s^2/960*(spin a b d + 10*tracePart a b) := by
  rw [angular]; ring

theorem traceDensity (s : ℝ) :
    s^2/960*(spin 3 3 3 + 10*tracePart 3 3) = s^2/32 := by
  unfold spin tracePart; ring

theorem exchange (a b d : ℝ) :
    (spin a b d - tracePart a b/2 = d - a*b/2) ∧
    (spin a b d + 10/4*tracePart a b = d + a*b/2) := by
  unfold spin tracePart; constructor <;> ring

theorem kinetic (k z u v b t r : ℝ)
    (hk : k ≠ 0) (hz : z ≠ 0) (hu : 1-k*z*u ≠ 0) (hv : 1+5*k*z*v ≠ 0)
    (h2 : z/k*b = t+z^2*u*b) (h0 : -2*z/k*r = t+10*z^2*v*r) :
    b = (k/z + k^2*(u/(1-k*z*u)))*t ∧
    r = (-k/(2*z) + 5*k^2/2*(v/(1+5*k*z*v)))*t := by
  field_simp at h2 h0
  constructor
  · field_simp
    linarith
  · field_simp
    linarith

theorem cutTrace (k z u v a b d : ℝ) :
    (k / z)*(d-a*b/2) +
      k^2*u*spin a b d + 5*k^2/6*v*(a*b) =
    (k/z+k^2*u)*spin a b d +
      (-k/(2*z)+5*k^2/2*v)*tracePart a b := by
  unfold spin tracePart
  by_cases hz : z = 0
  · simp [hz]; ring
  · field_simp; ring

theorem mismatch (k z a x y : ℝ) (hx : 1-a*k*z*x ≠ 0) (hy : 1-a*k*z*y ≠ 0) :
    x/(1-a*k*z*x) - y/(1-a*k*z*y) =
    (x-y)/((1-a*k*z*x)*(1-a*k*z*y)) := by
  field_simp
  ring

#print axioms angular
#print axioms tensorDensity
#print axioms traceDensity
#print axioms exchange
#print axioms kinetic
#print axioms cutTrace
#print axioms mismatch
end SpectralTensor
