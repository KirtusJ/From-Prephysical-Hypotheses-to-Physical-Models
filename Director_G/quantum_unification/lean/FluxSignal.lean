import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

namespace FluxSignal

/- The chord norm and the scaling of a local quadratic phase. -/
open Real
theorem chord {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]
    (U A : V →ₗ[ℂ] V) (v : V) (hu : ∀ x, ‖U x‖ = ‖x‖)
    (ha : ∀ x, ‖A x‖ = ‖x‖) (hv : ‖v‖ = 1) :
    ‖U (A v) - A (U v)‖^2 =
       2*(1 - RCLike.re (inner (𝕜 := ℂ) (U (A v)) (A (U v)))) := by
  rw [norm_sub_sq (𝕜 := ℂ),hu,ha,ha,hu,hv]
  ring

theorem odd_modes (p q : ℝ) (n : ℕ) :
    (q/p)^(2*n)=(q^2/p^2)^n := by
  rw [pow_mul,div_pow]

theorem shear_norm (c x y : ℝ) (hr : x^2+y^2 ≤ 1) :
    1 ≤ 1+4*c^2*(1-(x^2-y^2)) := by
  have h : 0 ≤ 1-(x^2-y^2) := by nlinarith [sq_nonneg y]
  linarith [mul_nonneg (sq_nonneg c) h]

theorem energy_budget (N e c : ℝ) (c2 : c^2=1/(4*N*e)) (hn : 0<N) (he : 0<e) :
    4*N*c^2*e=1 := by
  rw [c2]
  field_simp

theorem packet_ratio (x : ℝ) :
    sin x ^ 2 / x = (2*(1-cos (2*x))/(2*x))/2 := by
  rw [cos_two_mul']
  by_cases h : x=0
  · simp [h]
  field_simp
  rw [show cos x ^ 2 = 1 - sin x ^ 2 by linarith [sin_sq_add_cos_sq x]]
  ring

theorem leading (t : ℝ) :
    (1-cos (2*t))/t = 2*(1-cos (2*t))/(2*t) := by ring

theorem choose_cost (q a e d : ℝ) (hq : 0 ≤ q) (ha : 0 ≤ a)
    (hd1 : d ≤ 1) (hb : q*a ≤ e) (x : ℝ)
    (ex : x ≤ a+a*d) :
    q*(1-d)*x ≤ e := by
  have h1 := mul_le_mul_of_nonneg_left ex (mul_nonneg hq (sub_nonneg.mpr hd1))
  have h2 := mul_nonneg (mul_nonneg hq ha) (sq_nonneg d)
  linarith only [h1,h2,hb]

#print axioms chord
#print axioms odd_modes
#print axioms shear_norm
#print axioms energy_budget
#print axioms packet_ratio
#print axioms leading
#print axioms choose_cost
end FluxSignal
