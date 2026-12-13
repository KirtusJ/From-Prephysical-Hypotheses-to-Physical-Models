import Mathlib

namespace ReportCost
open Finset

theorem support (v d a : ℝ) (unit : v^2+d^2=1) :
    v+a*d ≤ Real.sqrt (1+a^2) := by
  apply Real.le_sqrt_of_sq_le
  nlinarith only [sq_nonneg (a*v-d), unit, congrArg (fun z : ℝ => a^2*z) unit]

theorem interpolate (l h s : ℝ) (gap : s ≤ l ∧ l ≤ h ∨ h ≤ s ∧ l ≤ h) :
    (l+h)*s ≤ s^2+l*h := by
  rcases gap with g|g
  · nlinarith only [mul_nonneg (sub_nonneg.mpr g.1)
      (sub_nonneg.mpr (g.1.trans g.2))]
  · nlinarith only [mul_nonneg (sub_nonneg.mpr g.1)
      (sub_nonneg.mpr (g.2.trans g.1))]

theorem dualPoint (l h s v d x a : ℝ) (unit : v^2+d^2=1)
    (root : s = Real.sqrt (1+(a*x)^2))
    (gap : s ≤ l ∧ l ≤ h ∨ h ≤ s ∧ l ≤ h) (pos : 0 ≤ l+h) :
    (l+h)*(v+a*x*d) ≤ 1+a^2*x^2+l*h := by
  have bound := support v d (a*x) unit
  rw [← root] at bound
  have sq : s^2 = 1+a^2*x^2 := by
    rw [root, Real.sq_sqrt (by positivity), mul_pow]
  exact (mul_le_mul_of_nonneg_left bound pos).trans
    (by rw [← sq]; exact interpolate l h s gap)

theorem pairSecond (n h : ℝ) :
    n+n*(n-1)*h^2 - (n*h)^2 = n*(1-h^2) := by ring

theorem twoShells (x y f g : ℝ)
    (unit : f+g=1) (step : y=x+2) :
    f*x^2+g*y^2-(f*x+g*y)^2 ≤ 1 := by
  rw [show g = 1-f by linarith, step]
  nlinarith only [sq_nonneg (2*f-1)]

theorem chain (a b x y c v : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hx : x ≤ v) (hy : y ≤ v) (hc : a+b ≤ c) (hv : 0 ≤ v) :
    a*x + b*y ≤ c*v := by
  calc
    _ ≤ a*v+b*v := add_le_add (mul_le_mul_of_nonneg_left hx ha)
      (mul_le_mul_of_nonneg_left hy hb)
    _ ≤ _ := by rw [← add_mul]; exact mul_le_mul_of_nonneg_right hc hv

#print axioms support
#print axioms interpolate
#print axioms dualPoint
#print axioms pairSecond
#print axioms twoShells
#print axioms chain
end ReportCost
