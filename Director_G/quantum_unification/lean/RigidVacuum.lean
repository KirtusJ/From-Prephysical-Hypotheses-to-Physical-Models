import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace RigidVacuum

/- Rank invariants, the tree Hessian and the holomorphic constraint.
   m = m_X, n = m_S. The first argument only needs commutativity. -/
theorem mass_identity {K : Type} [CommRing K] (P D F L M Y Kp μ : K)
    (hF : F=P-Kp) (hM : 2*M=μ+2*L*D) (hY : Y=12*L*P) :
    12*Kp*M-D*Y+12*L*D*F=6*μ*Kp := by
  rw [hF, hY]
  linear_combination 6*Kp*hM

theorem no_flat_point {K : Type} [Field K] [CharZero K] (P D F L M Y Kp μ : K)
    (hF : F=P-Kp) (hM : 2*M=μ+2*L*D) (hY : Y=12*L*P)
    (hk : Kp ≠ 0) (hu : μ ≠ 0) :
    ¬ (F=0 ∧ M=0 ∧ Y=0) := by
  rintro ⟨h, j, a⟩
  have e := mass_identity P D F L M Y Kp μ hF hM hY
  rw [h, j, a] at e
  have f : 6*μ*Kp = 0 := by rw [← e]; ring
  exact mul_ne_zero (mul_ne_zero (by norm_num) hu) hk f

theorem rank_trace (r t d a : ℝ) (ht : t=r*a) (ha : 11*a=11*d+t) :
    (11-r)*a=11*d := by linarith

theorem constant_rank (r s U V m c : ℝ)
    (hr : 2*(11-r)*U=11*r*m*c^2) (hs : 2*(11-s)*V=11*s*m*c^2) :
    2*(11-r)*(11-s)*(U-V)=121*(r-s)*m*c^2 := by
  linear_combination (11-s)*hr - (11-r)*hs

theorem one_constant (r s U V m c a : ℝ) (hm : 0<m) (hc : 0<c)
    (hr : 2*(11-r)*U=11*r*m*c^2) (hs : 2*(11-s)*V=11*s*m*c^2)
    (hur : U+a=0) (hvs : V+a=0) (hlt : s<r) : False := by
  have f := constant_rank r s U V m c hr hs
  rw [show U-V=0 by linarith, mul_zero] at f
  have k : 0<121*(r-s)*m*c^2 := by have k := sub_pos.mpr hlt; positivity
  exact (ne_of_gt k) f.symm

theorem tracefree (r c u : ℝ) (h : (11-r)*u=r*c) :
    r*(-c)+(11-r)*u=0 := by linarith

theorem ten_block (m n y v x : ℝ) (h : 2*y^2*v^2=11*m*n) :
    (11*m-x)*(n-x)-2*y^2*v^2=x*(x-(11*m+n)) := by
  linear_combination -h

theorem signed_pair (n k x : ℝ) (h : x^2-n*x-k^2=0) :
    (2*x-n)^2=n^2+4*k^2 := by linear_combination 4*h

#print axioms mass_identity
#print axioms no_flat_point
#print axioms rank_trace
#print axioms constant_rank
#print axioms one_constant
#print axioms tracefree
#print axioms ten_block
#print axioms signed_pair
end RigidVacuum
