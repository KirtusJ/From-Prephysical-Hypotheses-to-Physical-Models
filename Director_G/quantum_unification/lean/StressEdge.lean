import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace StressEdge

/- The weak dominant energy endpoint. After scaling, X^2+Y^2 < R/2,
R ≤ 1/100. Variables p,d,a,u are the exterior norm, inner modulus,
diagonal product and off-diagonal squared norm of the proof. -/

theorem gram_max (s : ℝ) : s^2/4+(2-s)*s ≤ 4/3 := by
  nlinarith [sq_nonneg (3*s-4)]

theorem cauchy_margin (x p d : ℝ) :
    2*(x-p)^2+4*d^2-4/3*(x-p+d)^2 = 2/3*(x-p-2*d)^2 := by ring

theorem small_gap (x p d R : ℝ) (hx : 0 ≤ x) (hs : x ≤ 1/10)
    (hr : R ≤ 1/100) (hg : p-d < 2*x^2) :
    4*R*x^2 ≤ 2*(x-p)^2+4*d^2 := by
  have h : 4/5*x ≤ x-p+d := by nlinarith
  have m := mul_self_le_mul_self (show 0 ≤ 4/5*x by positivity) h
  nlinarith [cauchy_margin x p d, sq_nonneg (x-p-2*d),
    mul_le_mul_of_nonneg_right hr (sq_nonneg x)]

theorem edge_absorption (x p d R a u : ℝ)
    (hx : 0 ≤ x) (hs : x ≤ 1/10) (hr : R ≤ 1/100)
    (ha : 0 ≤ a) (har : a ≤ R) (hu : 0 ≤ u)
    (hp : 2*a*(p-d) ≤ u) :
    4*x^2*a ≤ 2*(x-p)^2+4*d^2+u := by
  by_cases hg : p-d < 2*x^2
  · nlinarith [small_gap x p d R hx hs hr hg,
      mul_le_mul_of_nonneg_right har (sq_nonneg x)]
  · nlinarith [mul_le_mul_of_nonneg_left (le_of_not_gt hg) ha,
      sq_nonneg (x-p),sq_nonneg d]

theorem endpoint (x y p d R a u T : ℝ)
    (hx : 0 ≤ x) (hs : x^2+y^2 < R/2) (hr : R ≤ 1/100)
    (ha : 0 ≤ a) (har : a ≤ R) (hu : 0 ≤ u)
    (hp : 2*a*(p-d) ≤ u)
    (ht : 2*(x-p)^2+(2-10*R)*y^2+4*d^2+u+2*x^4-4*x^2*a ≤ 4*T) :
    x^4/2+19/40*y^2 ≤ T := by
  have hm : x ≤ 1/10 := by nlinarith [sq_nonneg y]
  nlinarith [edge_absorption x p d R a u hx hm hr ha har hu hp,
    mul_le_mul_of_nonneg_right hr (sq_nonneg y)]

theorem wide (R l b q : ℝ) (hl : 0 ≤ l) (hq : 0 ≤ q)
    (h : l*R ≤ 1/400) (hb : b^2 ≤ 8*l*R) :
    q/3 ≤ (1/2-2*l*R-b)*q+l*R^2 := by
  have hb' : b ≤ 3/20 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right h hq,
    mul_le_mul_of_nonneg_right hb' hq,mul_nonneg hl (sq_nonneg R)]

theorem adverse (l k t : ℝ) :
    (48*k^2*t^4)/2-48*k^2*t^4+
      l*(72*t^4+3*(48*k^2*t^4)^2) =
    (72*l-24*k^2)*t^4+6912*l*k^4*t^8 := by ring

theorem negative (l k t : ℝ) (ht : 0<t)
    (h : 288*l*k^4*t^4 < k^2-3*l) :
    (72*l-24*k^2)*t^4+6912*l*k^4*t^8 < 0 := by
  nlinarith [mul_lt_mul_of_pos_right h (show 0<t^4 by positivity)]

#print axioms gram_max
#print axioms cauchy_margin
#print axioms small_gap
#print axioms edge_absorption
#print axioms endpoint
#print axioms wide
#print axioms adverse
#print axioms negative
end StressEdge
