import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace TimingFlow

/- Scalar identities and weighted inequalities used in the heat proof.
J is Fisher information and B is minus its derivative. No analytic
properties of the underlying density are postulated here. -/

theorem root_identity (B L M : ℝ) (hibp : M + 3*L = 0) :
    B/4 + L/4 + M/16 = B/4-M/48 := by linarith

theorem root_bound (B L M : ℝ) (hibp : M + 3*L = 0) (hM : 0 ≤ M) :
    B/4 + L/4 + M/16 ≤ B/4 := by
  rw [root_identity B L M hibp]
  linarith

theorem fourth_bound (x a : ℝ) (h₁ : -a ≤ x) (h₂ : x ≤ a) : x^4 ≤ a^2*x^2 := by
  have q : 0 ≤ (a+x)*(a-x) := mul_nonneg (by linarith) (by linarith)
  linarith only [mul_nonneg q (sq_nonneg x)]

theorem pair_lower (V Q a u J B : ℝ) (hB : 0 ≤ B)
    (hQ : Q ≤ a^2*(2*u*a^2))
    (hV : (2*u*a^2)*J/4 - Q*B/48 ≤ 2*V) :
    u*a^2*J/4 - u*a^4*B/48 ≤ V := by
  linarith only [hV, mul_le_mul_of_nonneg_right hQ hB]

theorem via_mixture (x y v J d a I : ℝ) (h : v ≤ x+y) (hv : 0 ≤ v)
    (hx : x^2 ≤ d*a^2*J/4) (hy : y^2 ≤ I) :
    v^2 ≤ d*a^2*J/2 + 2*I := by
  have e : v^2 ≤ (x+y)^2 := by
    linarith only [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ x+y+v by linarith)]
  linarith only [hx,hy,e,sq_nonneg (x-y)]

/- d is twice the residual variance divided by the coarse length squared.
We keep the actual conditional spread u before integrating. -/
theorem absorption (V a u J B d I : ℝ) (hu : 0 < u)
    (ha : 0 < a) (hJ : 0 ≤ J) (hd : d ≤ u/4)
    (hL : u*a^2*J/4-u*a^4*B/48 ≤ V) (hU : V ≤ d*a^2*J/2+2*I) :
    J/8 ≤ a^2*B/48+2*I/(u*a^2) := by
  have hp : 0 < u*a^2 := mul_pos hu (sq_pos_of_pos ha)
  have h₁ := mul_le_mul_of_nonneg_right hd
    (mul_nonneg (sq_nonneg a) hJ)
  have h₂ : J/8 - a^2*B/48 ≤ 2*I/(u*a^2) := by
    rw [le_div_iff₀ hp]
    linarith only [h₁,hL,hU]
  linarith only [h₂]

theorem time_interval (a t B : ℝ) (ha : a^2/3 ≤ t) (hB : 0 ≤ B) :
    a^2*B/48 ≤ t*B/16 := by
  linarith only [mul_le_mul_of_nonneg_right ha hB]

theorem boundary (lo hi jL jH total : ℝ)
    (hb : lo * jL ≤ 1) (hu : 0 ≤ hi * jH) :
    lo*jL-hi*jH+total ≤ 1+total := by linarith

theorem integrated (J Q G H N : ℝ) (hbound : Q ≤ 1+J)
    (hflow : J/8 ≤ Q/16+2*G)
    (hend : N-H ≤ J/2) : N-1/2 ≤ H+16*G := by
  linarith only [hbound,hflow,hend]

#print axioms root_identity
#print axioms root_bound
#print axioms fourth_bound
#print axioms pair_lower
#print axioms via_mixture
#print axioms absorption
#print axioms time_interval
#print axioms boundary
#print axioms integrated
end TimingFlow
