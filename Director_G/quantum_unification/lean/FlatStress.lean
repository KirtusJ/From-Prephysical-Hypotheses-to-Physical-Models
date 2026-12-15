import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace FlatStress

/- V, X and M are the subtracted velocity, gradient and mass squares.
The parameter m in the spectral identities is the squared mass. -/
noncomputable def density (v x m : ℝ) := (v+x+m)/2

noncomputable def pressure (v x m : ℝ) := (3*v-x-3*m)/6

theorem null (v x m : ℝ) :
    3*(density v x m + pressure v x m) = 3*v+x := by
  unfold density pressure
  ring

theorem trace (v x m : ℝ) :
    3*(density v x m + pressure v x m) - 4*density v x m = v-x-2*m := by
  unfold density pressure
  ring

theorem vacuum_shift (v x m a : ℝ) :
    density v x m + a + (pressure v x m - a) = v+x/3 := by
  unfold density pressure
  ring

theorem flat_sign {p e κ Λ : ℝ} (pos : 0 < κ) (hp : 0 < e)
    (cov : -Λ = κ * e) (space : Λ = κ * p) :
    p = -e ∧ Λ < 0 := by
  constructor
  · apply mul_left_cancel₀ pos.ne'
    linarith
  · linarith [mul_pos pos hp]

theorem mode {w m e d c : ℝ} (hw : w ≠ 0) :
    3*(e+d*c/2) + (w-m)*(e-d*c/2)/w =
      (4-m/w)*e + (1+m/(2*w))*d*c := by
  field_simp
  ring

theorem stationary {w m e : ℝ} (hw : 0 < w) (hm : 0 ≤ m) (h : m ≤ w) (he : 0 ≤ e) :
    3*e ≤ (4-m/w)*e ∧ (4-m/w)*e ≤ 4*e := by
  have a := div_nonneg hm hw.le
  have b := (div_le_one hw).mpr h
  constructor
  · exact mul_le_mul_of_nonneg_right (by linarith) he
  · exact mul_le_mul_of_nonneg_right (by linarith) he

theorem escaped {v x m E : ℝ} (hm : m = 0) (hv : v = x)
    (energy : density v x m = E) :
    3*(density v x m + pressure v x m) = 4*E := by
  linarith [trace v x m]

theorem endpoint {c j e f : ℝ} (p : 0 < e) (h : 3*e ≤ j)
    (loss : 0 ≤ f) (bal : j+c+4*f = 0) :
    c < 0 ∧ 3*e ≤ -c := by constructor <;> linarith

theorem time_scale {T E A B : ℝ} (et : 0 ≤ E)
    (bound : 2*(E+A) ≤ B) (a : 0 ≤ A) (bb : B^2 ≤ E*(E+T)) :
    3*E ≤ T ∨ E = 0 := by
  by_cases h : E = 0
  · exact Or.inr h
  · left
    have pos : 0 < E := lt_of_le_of_ne et (Ne.symm h)
    apply le_of_mul_le_mul_left _ pos
    nlinarith [show 2*E ≤ B by linarith]

#print axioms null
#print axioms trace
#print axioms vacuum_shift
#print axioms flat_sign
#print axioms mode
#print axioms stationary
#print axioms escaped
#print axioms endpoint
#print axioms time_scale
end FlatStress
