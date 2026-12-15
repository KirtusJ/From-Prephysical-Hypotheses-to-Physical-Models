import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace RadDual

/- Tangency certificates for the limiting variational problem.
P = π, z = x²V, t = qz/y and C = C(t). U is normalized to U(0) = a. -/
noncomputable def action (P y z a J W : ℝ) :=
  y*J+(1/(4*a)+z*W)^2/(2*P^2)

theorem tangent (r q P : ℝ) (hp : 0 < P) :
    r^2/(2*P^2) - (q*r-P^2*q^2/2) = (r-P^2*q)^2/(2*P^2) := by
  field_simp
  ring

theorem scale (a v y C : ℝ) (ha : 0 < a) :
    y*C*a + (4*y*C*v^2)/(4*a) - 2*y*C*v = y*C*(a-v)^2/a := by
  field_simp
  ring

theorem gap {P y z q C v t a J W : ℝ} (hp : 0 < P) (ha : 0 < a)
    (dual : y*t=q*z) (scaleEq : q=4*y*C*v^2) :
    action P y z a J W - (2*y*C*v-P^2*q^2/2) =
      y*(J+t*W-C*a)+ y*C*(a-v)^2/a +
      ((1/(4*a)+z*W)-P^2*q)^2/(2*P^2) := by
  unfold action
  rw [← tangent _ _ _ hp, ← scale _ _ _ _ ha, ← scaleEq]
  rw [show q/(4*a)=q*(1/(4*a)) by ring]
  linarith [congrArg (fun x : ℝ => x*W) dual]

theorem minimum {P y z q C v t a J W : ℝ} (hp : 0 < P) (ha : 0 < a)
    (hy : 0 ≤ y) (hc : 0 ≤ C) (dual : y*t=q*z) (scaleEq : q=4*y*C*v^2)
    (quad : C*a ≤ J+t*W) :
    2*y*C*v-P^2*q^2/2 ≤ action P y z a J W := by
  apply sub_nonneg.mp
  rw [gap hp ha dual scaleEq]
  exact add_nonneg (add_nonneg (mul_nonneg hy (sub_nonneg.mpr quad))
    (div_nonneg (mul_nonneg (mul_nonneg hy hc) (sq_nonneg _)) ha.le))
    (div_nonneg (sq_nonneg _) (mul_nonneg (by norm_num) (sq_nonneg _)))

theorem equal {P y z q C v t J W : ℝ} (hp : 0 < P) (hv : 0 < v)
    (dual : y*t=q*z) (scaleEq : q=4*y*C*v^2)
    (weighted : J+t*W=C*v) (root : 1/(4*v)+z*W=P^2*q) :
    action P y z v J W = 2*y*C*v-P^2*q^2/2 := by
  apply sub_eq_zero.mp
  rw [gap hp hv dual scaleEq, root, weighted]
  ring

theorem lowEndpoint {a V W : ℝ} (ha : 0 < a) (hw : a ≤ V*W) :
    1 ≤ 1/(4*a)+V*W := by
  have h : 1-a ≤ 1/(4*a) := by
    rw [le_div_iff₀ (show 0 < 4*a by linarith)]
    nlinarith [sq_nonneg (2*a-1)]
  linarith

theorem lowerZero {a V W P J : ℝ} (ha : 0 < a) (hw : a ≤ V*W) :
    1/(2*P^2) ≤ action P 0 V a J W := by
  unfold action
  rw [zero_mul, zero_add]
  apply div_le_div_of_nonneg_right _ (mul_nonneg (by norm_num) (sq_nonneg _))
  nlinarith [lowEndpoint ha hw]

theorem sharpZero {V W P J : ℝ} (hw : V*W=1/2) :
    action P 0 V (1/2) J W = 1/(2*P^2) := by
  unfold action
  rw [hw]
  norm_num

#print axioms tangent
#print axioms scale
#print axioms gap
#print axioms minimum
#print axioms equal
#print axioms lowEndpoint
#print axioms lowerZero
#print axioms sharpZero
end RadDual
