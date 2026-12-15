import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue

namespace PhaseBessel

/- Sign and uniqueness of a stationary point for the limiting squared
ratio. The modified Bessel equation is an analytic input. -/
open Real Set

theorem transform (x u v w : ℝ) (hx : 0 < x)
    (ode : x*w+v-x*u = 0) :
    w + 2*(1/(2*x)-1)*v +
      ((1/(2*x)-1)^2-1/(2*x^2))*u +
      2*(v+(1/(2*x)-1)*u) + u/(4*x^2) = 0 := by
  have hn := ne_of_gt hx
  calc
    _ = (x*w+v-x*u)/x := by field_simp; ring
    _ = 0 := by rw [ode, zero_div]

variable (h v w : ℝ → ℝ)

theorem weighted_derivative (x : ℝ) (hv : HasDerivAt v (w x) x) :
    HasDerivAt (fun t => exp (2*t) * v t)
      (exp (2*x)*(w x + 2*v x)) x := by
  convert (((hasDerivAt_id' x).const_mul 2).exp.mul hv) using 1
  ring

theorem weighted_anti (hp : ∀ x, 0 < x → 0 < h x)
    (hv : ∀ x, 0 < x → HasDerivAt v (w x) x)
    (ode : ∀ x, 0 < x → w x+2*v x+h x/(4*x^2)=0) :
    StrictAntiOn (fun x => exp (2*x)*v x) (Ioi (0:ℝ)) := by
  apply strictAntiOn_of_deriv_neg (convex_Ioi _)
  · intro x hx
    exact (weighted_derivative v w x (hv x hx)).continuousAt.continuousWithinAt
  intro x hx
  have hx' : 0 < x := interior_subset hx
  rw [(weighted_derivative v w x (hv x hx')).deriv]
  have hc : 0 < h x / (4*x^2) :=
    div_pos (hp x hx') (mul_pos (by norm_num) (sq_pos_of_pos hx'))
  exact mul_neg_of_pos_of_neg (exp_pos _) (by linarith [ode x hx'])

theorem one_stationary (hp : ∀ x, 0 < x → 0 < h x)
    (hv : ∀ x, 0 < x → HasDerivAt v (w x) x)
    (ode : ∀ x, 0 < x → w x+2*v x+h x/(4*x^2)=0)
    (a b : ℝ) (ha : 0 < a) (hb : 0 < b) (za : v a = 0) (zb : v b = 0) :
    a = b := by
  apply (weighted_anti h v w hp hv ode).injOn ha hb
  simp [za,zb]

theorem log_sign (x u v : ℝ) (hx : 0 < x) (hu : 0 < u) :
    0 < 1/(2*x) - 1 + v/u ↔ 0 < (1-2*x)*u+2*x*v := by
  rw [← mul_pos_iff_of_pos_left (show 0 < 2*x*u by
      exact mul_pos (mul_pos (by norm_num) hx) hu)]
  have id : 2*x*u*(1/(2*x)-1+v/u) = (1-2*x)*u+2*x*v := by
    field_simp
    ring
  rw [id]

#print axioms transform
#print axioms weighted_derivative
#print axioms weighted_anti
#print axioms one_stationary
#print axioms log_sign
end PhaseBessel
