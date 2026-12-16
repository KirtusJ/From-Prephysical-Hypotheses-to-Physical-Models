import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace DeformKernel

/- Mixed two-column presentation and a sharp finite-complex control.
   P,Q are the two powers and F,G the shear coefficients. -/
theorem minor (P Q F : ℝ) :
    P*(F^2*P+Q) - (F*P)^2=P*Q := by ring

theorem radical (P Q F G : ℝ) :
    (-G)*(F*P)+F*G*P=0 ∧
    (-G)*(F^2*P+Q)+F^2*G*P+Q*G=0 ∧
    (-G)*(F^2*G*P+Q*G)+(F*G)^2*P+G^2*Q=0 := by
  refine ⟨?_,?_,?_⟩ <;> ring

theorem primitive (P Q F G u v : ℝ) :
    P*(u-F*v)+F*P*v=P*u ∧
    F*P*(u-F*v)+(F^2*P+Q)*v=F*P*u+Q*v ∧
    F*G*P*(u-F*v)+(F^2*G*P+G*Q)*v=F*G*P*u+G*Q*v := by
  refine ⟨?_,?_,?_⟩ <;> ring

theorem pole (p q a b n : ℕ) :
    max (p-a) (q-b) ≤ n ↔ p≤n+a ∧ q≤n+b := by omega

theorem rank_sum (r s R S : ℕ) (hr : r≤R) (hs : s≤S)
    (he : R+S=r+s) : R=r ∧ S=s := by omega

theorem special (t y : ℝ) (h : t*y=0) (hy : y≠0) : t=0 :=
  (mul_eq_zero.mp h).resolve_right hy

#print axioms minor
#print axioms radical
#print axioms primitive
#print axioms pole
#print axioms rank_sum
#print axioms special
end DeformKernel
