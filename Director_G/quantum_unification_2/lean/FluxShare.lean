import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic

namespace FluxShare

/-! Selected algebraic consequences of a split inside E8 + A1.
This file assumes the lattice embedding, classical pairing formula and
the finite matrix inequalities given in the text. -/

theorem hidden_even (a b c d s J : ℤ) (hs : a+b+c+d = 2*s)
    (hj : 2*J = 2*a+2*b+2*c+2*d+
      (2*a)*(2*b)*(2*c)+(2*a)*(2*b)*(2*d)+(2*a)*(2*c)*(2*d)+(2*b)*(2*c)*(2*d)) :
    2 ∣ J := by
  refine ⟨s+2*(a*b*c+a*b*d+a*c*d+b*c*d),?_⟩
  apply mul_left_cancel₀ (show (2:ℤ) ≠ 0 by decide)
  linear_combination hj + 2*hs

theorem saturated_turn (x y z w : ℝ) (hz : 0 < z) (hw : 0 < w)
    (h : y*z+y*w+z*w = x*z+x*w+z*w) : x=y := by
  apply mul_right_cancel₀ (show z+w ≠ 0 by linarith)
  linear_combination -h

theorem threetoone (b g : ℝ) (hb : 0 < b) (hg : 0 < g) (hg2 : g^2 = 7)
    (h : 2*b+b^2 = 3*(1+2*b)) : b = 2+g := by
  have g2 : 2 < g := by nlinarith
  have hn : b-2+g ≠ 0 := by linarith
  apply mul_right_cancel₀ hn
  linear_combination h-hg2

theorem projected_cap (m q x : ℝ) (hm : 0 < m) (hbad : m-2*q < 0)
    (h : 0 ≤ m-x*q) : x < 2 := by
  have hq : 0 < q := by linarith
  by_contra! hx
  nlinarith

theorem zero_norm (n : ℤ) (hn : 0 ≤ n) (he : 2 ∣ n) (hu : n < 2) : n = 0 := by
  omega

theorem lower_norms (p u v : ℤ) (hp : 2 ≤ p) (heu : 2 ∣ u) (hev : 2 ∣ v)
    (h1 : p ≤ 2*u) (h2 : 9*p ≤ 2*v) :
    2 ≤ u ∧ 10 ≤ v ∧ 12 ≤ u+v := by omega

theorem contraction (p u v a b c t : ℝ)
    (h1 : p = u+2*a) (h2 : 9*p = v+2*b) (hc : c = -3*p) :
    -2*(2*b+c) - 2*t*(2*a+c) = 2*v + 2*t*u + (4*t-12)*p := by
  linear_combination 2*t*h1 + 2*h2 + (-2-2*t)*hc

theorem weighted_floor (t p u v : ℝ) (ht : 3 ≤ t) (hp : 2 ≤ p)
    (hu : 2 ≤ u) (hv : 10 ≤ v) :
    12*t - 4 ≤ 2*v + 2*t*u + (4*t-12)*p := by
  nlinarith [mul_nonneg (show 0 ≤ t-3 by linarith) (sub_nonneg.mpr hp),
             mul_nonneg (show 0 ≤ t by linarith) (sub_nonneg.mpr hu)]

theorem fraction_value (g : ℝ) (hg : 0 < g) (h : g^2=7) :
    (12*(2+g)-4)/(48*(1+(2+g))) = (2*g-3)/12 := by
  apply (div_eq_div_iff (by positivity) (by norm_num)).mpr
  linear_combination -96*h

theorem pair_share (a b c d : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) (hd : 0 < d) : 4*(c+d)/(24*(a+b+c+d)) < 1/6 := by
  apply (div_lt_div_iff₀ (by positivity) (by norm_num)).mpr
  linarith

theorem share_order (g : ℝ) (hg : 0 < g) (h : g^2=7) : 1/6 < (2*g-3)/12 := by
  have g5 : (5:ℝ)/2 < g := by nlinarith
  linarith

theorem root_example (b : ℝ) :
    2*10 + 2*b*2 + (4*b-12)*2 = 12*b-4 := by ring

theorem hidden_class (a b c d : ℝ) :
    a*(-4*(b*c+b*d+c*d)-12) + b*(-4*(a*c+a*d+c*d)-12) +
    c*(-4*(a*b+a*d+b*d)-12) + d*(-4*(a*b+a*c+b*c)-12) =
    -12*(a+b+c+d+a*b*c+a*b*d+a*c*d+b*c*d) := by ring

theorem shifted_constraints (s t a b h : ℝ)
    (hs : s=t*a+b*h) (hb : b=0) : s+t*a = 0 ↔ t*a=0 := by
  rw [hb] at hs
  constructor <;> intro k <;> linarith

#print axioms hidden_even
#print axioms saturated_turn
#print axioms threetoone
#print axioms projected_cap
#print axioms zero_norm
#print axioms lower_norms
#print axioms contraction
#print axioms weighted_floor
#print axioms fraction_value
#print axioms pair_share
#print axioms share_order
#print axioms root_example
#print axioms hidden_class
#print axioms shifted_constraints

end FluxShare
