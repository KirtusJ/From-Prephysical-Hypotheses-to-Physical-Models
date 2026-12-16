import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace LinkRunning

/- Projection of the two running quartics, bounds independent of their ratio. -/
noncomputable def D (x y : ℝ) := 188*x^2/3+47*y^2
noncomputable def G (x y : ℝ) := 15*x^2/4+27*y^2/8
noncomputable def L (x y : ℝ) := 60*x+54*y

theorem projection (x y u v : ℝ) :
    944*u^2+352*u*v+24*v^2-L x y*u+3/8*(x^2+4*x*y+y^2)
    +(96*u*v+200*v^2-L x y*v+3/8*(9*x^2-4*x*y+8*y^2)) =
    224*(u+v)^2+720*u^2-L x y*(u+v)+G x y := by
  unfold G L
  ring

theorem D_margin (x y : ℝ) :
    D x y-188/7*(x+y)^2=47/21*(4*x-3*y)^2 := by unfold D; ring

theorem G_margin (x y : ℝ) :
    G x y-135/76*(x+y)^2=3/152*(10*x-9*y)^2 := by unfold G; ring

theorem bound (x y : ℝ) (hx : 0≤x) (hy : 0≤y) :
    -(34*(x+y)^2) ≤ L x y*(x+y)-D x y ∧
    L x y*(x+y)-D x y ≤ 34*(x+y)^2 := by
  have t := mul_nonneg hx hy
  have eu := D_margin x y
  unfold L D
  unfold D at eu
  constructor
  · nlinarith [sq_nonneg x,sq_nonneg y]
  · nlinarith [sq_nonneg (4*x-3*y),sq_nonneg (x+y)]

theorem completion (a u z : ℝ) :
    224*a^2+720*u^2-34*z*a+135/76*z^2 =
    24*a^2+720*u^2+z^2/4+200*(a-17*z/200)^2+309*z^2/3800 := by ring

theorem rate (z a u b : ℝ) (h : 224*a^2+720*u^2-34*z*a+135/76*z^2≤b) :
    24*a^2+720*u^2+z^2/4 ≤ b := by
  rw [completion] at h
  nlinarith [sq_nonneg (a-17*z/200),sq_nonneg z]

theorem angle (z a r d : ℝ) (hz : 0<z) (h : a=z*r)
    (hd : 24*a^2+z^2/4 ≤ z*d) :
    z*(1+96*r^2) ≤ 4*d := by
  apply le_of_mul_le_mul_left _ hz
  rw [h] at hd
  nlinarith

theorem uniform (z a : ℝ) :
    60*z*a ≤ 112*a^2+9*z^2 := by nlinarith [sq_nonneg (10*a-3*z),sq_nonneg a]

theorem small_remainder (z w u h : ℝ)
    (hp : 0≤h) (hh : h≤z+w+2*u) : h^2 ≤ 3*(z^2+w^2+4*u^2) := by
  nlinarith [mul_self_le_mul_self hp hh,
    sq_nonneg (z-w),sq_nonneg (w-2*u),sq_nonneg (z-2*u)]

#print axioms projection
#print axioms D_margin
#print axioms G_margin
#print axioms bound
#print axioms completion
#print axioms rate
#print axioms angle
#print axioms uniform
#print axioms small_remainder
end LinkRunning
