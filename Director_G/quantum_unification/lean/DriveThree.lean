import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.Calculus.Deriv.Slope
import Mathlib.Tactic.Positivity

namespace DriveThree

/- Trigonometric derivative in the strict midpoint proof,
balancing the endpoint slopes, and converting a strict increase
of a differentiable bias into a finite improvement. -/
open Real Filter Topology

noncomputable def numerator (x : ℝ) := x*(1+cos x^2)-2*sin x*cos x

theorem derivative (x : ℝ) :
    HasDerivAt numerator (3*sin x^2-2*x*sin x*cos x) x := by
  unfold numerator
  have h := ((hasDerivAt_id' x).mul
    ((hasDerivAt_const x (1:ℝ)).add ((hasDerivAt_cos x).pow 2))).sub
    (((hasDerivAt_sin x).const_mul 2).mul (hasDerivAt_cos x))
  convert h using 1
  norm_num
  nlinarith [sin_sq_add_cos_sq x]

theorem deriv_pos (x : ℝ) (h : 0<sin x) (hx : x*cos x < sin x) :
    0<3*sin x^2-2*x*sin x*cos x := by
  nlinarith only [mul_lt_mul_of_pos_left hx h,sq_pos_of_pos h]

theorem convex_gap (u a c : ℝ) (ha : 0<a) (hc : 0<c)
    (h : √2 < u/a+(1-u)/c) :
    0 < -2*(2*a*c)+2*√2*((1-u)*a+u*c) := by
  have hs := Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num)
  have t : √2*(a*c) < u*c+(1-u)*a := by
    field_simp at h
    exact (lt_div_iff₀ (mul_pos ha hc)).mp h
  have g := mul_lt_mul_of_pos_left t (Real.sqrt_pos.mpr (show (0:ℝ)<2 by norm_num))
  nlinarith only [g,congrArg (fun z => z*(a*c)) hs]

theorem balance (x a c g p d : ℝ)
    (h : g*p*c=2*√2*(d-a)) :
    -2*(2*a*d)+g*x*c+2*√2*a =
    -2*(2*a*d)-g*(p-x)*c+2*√2*d := by
  linarith only [h]

theorem average (x a c g p d : ℝ) (hp : p≠0) :
    (1-x/p)*(-2*(2*a*d)+g*x*c+2*√2*a)+
    (x/p)*(-2*(2*a*d)-g*(p-x)*c+2*√2*d) =
    -2*(2*a*d)+2*√2*((1-x/p)*a+(x/p)*d) := by
  field_simp
  ring

theorem strict_improvement {f : ℝ → ℝ} {d : ℝ} (h : HasDerivAt f d 0)
    (hd : 0<d) : ∀ᶠ t in 𝓝[>] (0:ℝ), f 0 < f t := by
  have l := (hasDerivAt_iff_tendsto_slope.mp h).mono_left
    (nhdsGT_le_nhdsNE (a:=(0:ℝ)))
  filter_upwards [l.eventually (lt_mem_nhds hd), self_mem_nhdsWithin]
    with t ht hpos
  have ht' : 0<slope f 0 t := ht
  have hpos' : 0<t := hpos
  rw [slope_def_field, sub_zero] at ht'
  simpa [hpos'.ne'] using (mul_pos ht' hpos')

#print axioms derivative
#print axioms deriv_pos
#print axioms convex_gap
#print axioms balance
#print axioms average
#print axioms strict_improvement
end DriveThree
