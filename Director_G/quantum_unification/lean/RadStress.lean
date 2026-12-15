import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace RadStress

/- s is conformal time. Write B = 3c²/κ and L = Λ c⁴/κ.
A is the coefficient of the anomaly per field. The quantities called
density and pressure below include the factor a⁴. -/

noncomputable def density (E f fp A s : ℝ) :=
  E - fp/(2*s) + f/(2*s^2) + A/s^4

noncomputable def pressure (E S f fp A s : ℝ) :=
  (E+S)/3 - fp/(2*s) + f/(2*s^2) + 5*A/(3*s^4)

theorem components (v x z f A s : ℝ) :
    density ((v+x)/2) f (2*z) A s =
    ((v - 2*z/s + f/s^2) + x)/2 + A/s^4 := by
  unfold density
  by_cases h : s = 0
  · simp [h]
  field_simp
  ring

theorem constantShift (E f fp A s r : ℝ) (hs : 0 < s) :
    density (E+r/2) (f+r*s^2) (fp+2*r*s) A s =
    density E f fp A s := by
  unfold density
  field_simp
  ring

theorem crossCoefficient (b : ℝ)
    (cancel : (1:ℝ)/2 - b * 2 + 1/2 = 0) : b = 1/2 := by linarith

theorem traceVacuum (u v : ℝ) (cons : -8*u + 3*(u+v)=0) :
    -u + 3*v = 4*u := by linarith

theorem vacuumSign (u v A : ℝ) (cons : -8*u + 3*(u+v)=0)
    (trace : -u + 3*v = 4*A) : u = A ∧ v = 5*A/3 := by
  constructor <;> linarith

theorem vacuumCurvature (y : ℝ) :
    24*y^4 - (9*y^4+3*y^4) = 12*y^4 := by ring

theorem shape {E B A s f fp z : ℝ} (hs : 0 < s)
    (goal : density E f fp A s = B - z*s^4) :
    fp / 2 = f/(2*s) + s*(E-B) + A/s^3 + z*s^5 := by
  unfold density at goal
  rw [show B = E - fp/(2*s) + f/(2*s^2) + A/s^4 + z*s^4 by linarith]
  field_simp
  ring

theorem solution (E B A s z u : ℝ) (hs : 0 < s) :
    density E (u*s + 2*(E-B)*s^2 - 2*A/(3*s^2) + 2*z*s^6/5)
      (u + 4*(E-B)*s + 4*A/(3*s^3) + 12*z*s^5/5) A s = B - z*s^4 := by
  unfold density
  field_simp
  ring

theorem balance {E B A s f fp z : ℝ} (hs : 0 < s)
    (goal : density E f fp A s = B - z*s^4) :
    pressure E (2*(E-B) + 6*z*s^4 - 2*A/s^4) f fp A s =
      B/3 + z*s^4 := by
  unfold density at goal
  unfold pressure
  rw [show B = E - fp/(2*s) + f/(2*s^2) + A/s^4 + z*s^4 by linarith]
  field_simp
  ring

theorem twoJets (A s z : ℝ) (hs : 0 < s) :
    s * (-360*z*s^2 - 120*A/s^6) - 3 * (-120*z*s^3 + 24*A/s^5) =
    -192*A/s^5 := by
  field_simp
  ring

theorem obstruction {A s z : ℝ} (h : 0 < A) (hs : 0 < s)
    (j3 : -120*z*s^3 + 24*A/s^5 = 0)
    (j4 : -360*z*s^2 - 120*A/s^6 = 0) : False := by
  have hh := twoJets A s z hs
  rw [j3, j4] at hh
  have neg := div_neg_of_neg_of_pos (show -192*A < 0 by linarith) (pow_pos hs 5)
  linarith

#print axioms components
#print axioms constantShift
#print axioms crossCoefficient
#print axioms traceVacuum
#print axioms vacuumSign
#print axioms vacuumCurvature
#print axioms shape
#print axioms solution
#print axioms balance
#print axioms twoJets
#print axioms obstruction
end RadStress
