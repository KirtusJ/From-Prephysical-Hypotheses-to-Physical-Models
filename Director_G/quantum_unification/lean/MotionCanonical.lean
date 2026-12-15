import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Sqrt

namespace MotionCanonical

/- Relativistic jump algebra using positive lightlike coordinates and the
   two scalar responses of the reduced Hamiltonian. -/
theorem split {A B z q : ℝ} (h : A^2+B^2-2*A*B*z=q^2) :
    (A*z-B)^2=q^2+A^2*(z^2-1) := by nlinarith

theorem branch {A B z q : ℝ} (h : A^2+B^2-2*A*B*z=q^2)
    (hz : 1 ≤ z) (hb : 0 < B) (hp : B < A) :
    B=A*z-Real.sqrt (q^2+A^2*(z^2-1)) := by
  rw [← split h, Real.sqrt_sq (show 0 ≤ A*z-B by nlinarith)]
  ring

theorem product {A B z q : ℝ} (h : A^2+B^2-2*A*B*z=q^2) :
    B*(2*A*z-B)=(A-q)*(A+q) := by nlinarith

theorem outer {c X k W U : ℝ} (hx : X ≠ 0) (h : X=c*k) :
    X/W*(U/k) = c*U/W := by
  rw [h] at hx ⊢
  have hk : k ≠ 0 := right_ne_zero_of_mul hx
  rw [div_mul_div_comm, mul_right_comm, mul_div_mul_right _ _ hk]

theorem rate {B U W d b : ℝ} (hb : B ≠ 0)
    (hc : b ≠ 0) :
    -b*((d*W/(B*U))*(-B/b))=d*W/U := by
  by_cases hu : U = 0
  · simp [hu]
  field_simp
  ring

theorem cancellation (v u s f g p q : ℝ) :
    (v*(s*f-p)+p*v)+(u*(g-q)+q*u)-(v*s*f+u*g)=0 := by ring

#print axioms split
#print axioms branch
#print axioms product
#print axioms outer
#print axioms rate
#print axioms cancellation
end MotionCanonical
