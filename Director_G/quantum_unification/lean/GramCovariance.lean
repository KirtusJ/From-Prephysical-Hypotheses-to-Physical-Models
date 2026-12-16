import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace GramCovariance

/- A larger explicit weak ball for the ordered quartic. With lambda =
kappa^2 use a=kappa*R (observer size), b=kappa²*invariant Gram norm. -/
theorem radius_tenth (K a : ℝ) (hk : 3*K^2=4) (hK : 0≤K)
    (ha : 0≤a) (hr : a ≤ 1/10) :
    (K+8*a)^2 < 4*(1-4*a^2) ∧ 2*K*a+24*a^2 < 1 := by
  have k : K < 29/25 := by nlinarith
  have ka : K*a ≤ (29/25)*(1/10) := mul_le_mul k.le hr ha (by norm_num)
  have a2 : a^2 ≤ (1/10:ℝ)^2 := by nlinarith
  constructor <;> nlinarith

theorem nuclear (a b c : ℝ) :
    (a+b+c)^2 ≤ 3*(a^2+b^2+c^2) := by
  nlinarith [sq_nonneg (a-b),sq_nonneg (b-c),sq_nonneg (c-a)]

theorem enough_margin (a b c k : ℝ) (ha : 0≤a) (hb : 0≤b) (hc : 0≤c)
    (hn : k^4*(a^2+b^2+c^2) ≤ (1/400:ℝ)^2) :
    k^2*(a+b+c) < 1/100 := by
  have h := mul_le_mul_of_nonneg_left (nuclear a b c) (show 0≤k^4 by positivity)
  have hsq : (k^2*(a+b+c))^2 ≤ 3*(1/400:ℝ)^2 := by nlinarith
  have hp : 0 ≤ k^2*(a+b+c) := by positivity
  nlinarith

theorem magnetic_sign (l : ℝ) (x : ℝ) (hx : 1/12<l*x^2)
    (hp : l*x^2<1/4) :
    (1-12*l*x^2)/(1-4*l*x^2) < 0 := by
  apply div_neg_of_neg_of_pos <;> linarith

theorem magnetic_endpoint (l b : ℝ) (h : 12*l*b^2=1) :
    1-4*l*b^2=2/3 ∧ b^2/2-l*b^4=5*b^2/12 := by
  constructor
  · linarith
  · nlinarith [congrArg (fun a : ℝ => a*b^2) h]

#print axioms radius_tenth
#print axioms nuclear
#print axioms enough_margin
#print axioms magnetic_sign
#print axioms magnetic_endpoint
end GramCovariance
