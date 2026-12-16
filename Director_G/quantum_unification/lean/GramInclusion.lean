import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace GramInclusion

/- Inertia after longitudinal elimination and a sufficient quantitative
   neighborhood. u is |v||w|, v is the norm of the longitudinal amplitude.
   No assertion about the sign of a term with unknown mixed coefficients. -/
theorem schur (a b c x y : ℝ) :
    a*(a*x^2-2*b*x*y+c*y^2)=(a*x-b*y)^2+(a*c-b^2)*y^2 := by ring

theorem positive_quadratic (a b c x y : ℝ)
    (ha : 0<a) (hd : b^2<a*c) (h : x ≠ 0 ∨ y ≠ 0) :
    0 < a*x^2-2*b*x*y+c*y^2 := by
  by_cases h0 : y=0
  · have hx : x ≠ 0 := h.resolve_right (not_ne_iff.mpr h0)
    subst y
    simpa using mul_pos ha (sq_pos_of_ne_zero hx)
  apply pos_of_mul_pos_right _ ha.le
  rw [schur]
  exact add_pos_of_nonneg_of_pos (sq_nonneg _)
    (mul_pos (sub_pos.mpr hd) (sq_pos_of_ne_zero h0))

theorem estimate (k l R u v T L : ℝ)
    (hl : 0 ≤ l) (hT : 2*u^2 ≤ T^2)
    (hTL : T*L ≤ 4*R*u*v) :
    4*l*u^2-2*(k+8*l*R)*u*v+(1-4*l*R^2)*v^2 ≤
    v^2-2*k*u*v+2*l*(T^2-2*T*L)-4*l*R^2*v^2 := by
  nlinarith [mul_le_mul_of_nonneg_left hT hl, mul_le_mul_of_nonneg_left hTL hl]

theorem neighborhood (k K l R u v : ℝ) (hl : 0<l)
    (h : (k*K+8*l*R)^2 < 4*l*(1-4*l*R^2)) (hp : u ≠ 0 ∨ v ≠ 0) :
    0 < 4*l*u^2-2*(k*K+8*l*R)*u*v+(1-4*l*R^2)*v^2 :=
  positive_quadratic _ _ _ _ _ (by positivity) h hp

theorem explicit_radius (K a : ℝ) (hk : 3*K^2=4) (hK : 0≤K)
    (ha : 0≤a) (hr : a ≤ 1/16) :
    (K+8*a)^2 < 4*(1-4*a^2) ∧ 2*K*a+24*a^2 < 1 := by
  have k : K < 7/6 := by nlinarith
  have ka : K*a ≤ (7/6)*(1/16) := mul_le_mul k.le hr ha (by norm_num)
  have a2 : a^2 ≤ (1/16:ℝ)^2 := by nlinarith
  constructor <;> nlinarith

theorem shifted_root (A B C r : ℝ) (ha : 0<A) (hc : 0≤C)
    (hr : 1<r) (h : 0≤A+B-C) : 0<r^2*A+r*B-C := by
  have hp : 0 < r-1 := by linarith
  have hp' : 0 < r := by linarith
  nlinarith [mul_nonneg hp'.le h, mul_pos (mul_pos hp' hp) ha, mul_nonneg hp.le hc]

#print axioms schur
#print axioms positive_quadratic
#print axioms estimate
#print axioms neighborhood
#print axioms explicit_radius
#print axioms shifted_root
end GramInclusion
