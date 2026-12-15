import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Calculus.Deriv.Pow

namespace WardHeat

/- Common factor 1/(16 π²) omitted. s is mass squared and l is the
squared spatial separation. Positive t is the time displacement. -/
open Real

noncomputable def heat (s l v t : ℝ) := exp (-s*v-(l-t^2)/(4*v))/v^2
noncomputable def rate (s l v t : ℝ) := t*exp (-s*v-(l-t^2)/(4*v))/(2*v^3)

theorem heat_derivative (s l v t : ℝ) (hv : 0 < v) :
    HasDerivAt (heat s l v) (rate s l v t) t := by
  have a := (((((hasDerivAt_id' t).pow 2).const_sub l).div_const (4*v)).const_sub (-s*v)).exp
  convert a.div_const (v^2) using 1
  · unfold rate
    field_simp
    ring

theorem rate_positive (s l v t : ℝ) (ht : 0 < t) (hv : 0 < v) :
    0 < rate s l v t :=
  div_pos (mul_pos ht (exp_pos _)) (mul_pos (by norm_num) (pow_pos hv 3))

theorem exponent_floor (s S R v u : ℝ) (hs : s ≤ S) (hS : 0 ≤ S)
    (hR : 0 ≤ R) (hu : u ≤ R) (hv : 1 ≤ v) (hv' : v ≤ 2) :
    -2*S-R/4 ≤ -s*v-u/(4*v) := by
  have h1 := mul_le_mul hs hv' (by linarith : 0 ≤ v) hS
  have h2 : u/(4*v) ≤ R/4 := by
    rw [div_le_iff₀ (show 0 < 4*v by linarith)]
    nlinarith [mul_le_mul_of_nonneg_left hv hR]
  linarith

theorem rate_floor (s S R l v t d : ℝ) (hs : s ≤ S) (hS : 0 ≤ S)
    (hR : 0 ≤ R) (hu : l-t^2 ≤ R) (hv : 1 ≤ v) (hv' : v ≤ 2)
    (hd : 0 < d) (ht : d ≤ t) :
    d * exp (-2*S-R/4) / 16 ≤ rate s l v t := by
  have he := exp_le_exp.mpr (exponent_floor s S R v (l-t^2) hs hS hR hu hv hv')
  have hnum := mul_le_mul ht he (exp_pos _).le (le_trans hd.le ht)
  have hv0 : 0 < v := by linarith
  have hv3 : v^3 ≤ (2:ℝ)^3 := pow_le_pow_left₀ hv0.le hv' 3
  unfold rate
  exact div_le_div₀ (mul_nonneg (le_trans hd.le ht) (exp_pos _).le) hnum
    (mul_pos (by norm_num) (pow_pos hv0 3)) (by linarith : 2*v^3 ≤ 16)

theorem normalized_floor (r b w c : ℝ) (hw : 0 < w) (hw' : w ≤ b)
    (hc : 0 < c) (hr : c ≤ r) : c / b ≤ r / w :=
  div_le_div₀ (le_trans hc.le hr) hr hw hw'

theorem attenuation (d R S : ℝ) (hd : 0 < d) :
    0 < d * exp (-2*S-R/4) / 16 :=
  div_pos (mul_pos hd (exp_pos _)) (by norm_num)

#print axioms heat_derivative
#print axioms rate_positive
#print axioms exponent_floor
#print axioms rate_floor
#print axioms normalized_floor
#print axioms attenuation
end WardHeat
