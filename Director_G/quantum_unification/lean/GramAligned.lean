import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace GramAligned

/- Exact two-branch obstruction on an aligned null background.
   z is the squared profile value. C is kappa squared. -/
def spectator (b d C z : ℝ) := (4*(b+d)-C)*z
def active (b d z : ℝ) := 8*(b+d)*z

theorem split (b d C z : ℝ) :
    active b d z-2*spectator b d C z=2*C*z := by
  unfold active spectator
  ring

theorem deviation (b d C z : ℝ) :
    2*C*z/3 ≤ max |spectator b d C z| |active b d z| := by
  have ha := le_trans (le_abs_self (active b d z))
      (le_max_right |spectator b d C z| _)
  have hs := le_trans (neg_le_abs (spectator b d C z))
      (le_max_left _ |active b d z|)
  linarith [split b d C z]

theorem balanced (C z : ℝ) (hc : 0 ≤ C) (hz : 0 ≤ z) :
    max |spectator (C/12) 0 C z| |active (C/12) 0 z|=2*C*z/3 := by
  have a : spectator (C/12) 0 C z = -(2*C*z/3) := by unfold spectator; ring
  have b : active (C/12) 0 z = 2*C*z/3 := by unfold active; ring
  have hp : 0 ≤ 2*C*z/3 := by positivity
  rw [a,b,abs_neg,abs_of_nonneg hp,max_self]

theorem slower (b d C z : ℝ) (h : 0 ≤ spectator b d C z) :
    2*C*z ≤ active b d z := by linarith [split b d C z]

theorem equality_forbidden (b d C z : ℝ) (hC : 0<C) (hz : 0<z)
    (hA : spectator b d C z=0) (hE : active b d z=0) : False := by
  linarith [split b d C z,mul_pos hC hz]

theorem longitudinal (x k w : ℝ) :
    x^2+2*k*w*x=(x+k*w)^2-k^2*w^2 := by ring

theorem cone_speed (s : ℝ) (h : -2<s) :
    (1-s/2)/(1+s/2) ≤ 1 ↔ 0 ≤ s := by
  rw [div_le_iff₀ (show 0<1+s/2 by linarith)]
  constructor <;> intro t <;> linarith

#print axioms split
#print axioms deviation
#print axioms balanced
#print axioms slower
#print axioms equality_forbidden
#print axioms longitudinal
#print axioms cone_speed
end GramAligned
