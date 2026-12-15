import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

namespace DriveInterval

/- Width constraints, the symmetric two-level optimization and
the majority construction in the band experiment. -/
open Real

theorem width (k d w : ℝ) :
    k*(d/2+w) ≤ π-k*d/2 ↔ k*w ≤ π-k*d := by
  constructor <;> intro h <;> linarith

theorem lobe (a b k j g : ℝ) (ha : 0<a) (hb : a≤b)
    (hj : 0≤j) (lo : g≤k*a-j*π) (hi : g≤(j+1)*π-k*b) :
    g ≤ π*a/(a+b) := by
  apply (le_div_iff₀ (by linarith : 0<a+b)).mpr
  have u := mul_le_mul_of_nonneg_right lo (ha.le.trans hb)
  have v := mul_le_mul_of_nonneg_right hi ha.le
  have e := mul_nonneg (mul_nonneg hj pi_pos.le) (sub_nonneg.mpr hb)
  linarith only [u,v,e]

theorem pair (q a : ℝ) (h : 0≤a) :
    4*q*(1-q)*a ≤ a := by
  linarith only [mul_nonneg (sq_nonneg (2*q-1)) h]

theorem vote (d : ℝ) :
    let p := (1+d)/2
    2*(p^3+3*p^2*(1-p))-1=(3*d-d^3)/2 := by
  dsimp
  ring

theorem better (d : ℝ) (h : 0<d) (hd : d<1) : d < (3*d-d^3)/2 := by
  have hp := mul_pos (mul_pos h (sub_pos.mpr hd)) (by linarith : 0<1+d)
  linarith only [hp]

theorem vote_mono (u v : ℝ) (h : 0≤u) (hu : u≤v) (hv : v≤1) :
    (3*u-u^3)/2 ≤ (3*v-v^3)/2 := by
  have t : 0≤3-(v^2+v*u+u^2) := by
    have h₁ := mul_le_mul hv hv (h.trans hu) zero_le_one
    have h₂ := mul_le_mul hv (hu.trans hv) h zero_le_one
    have h₃ := mul_le_mul (hu.trans hv) (hu.trans hv) h zero_le_one
    linarith only [h₁,h₂,h₃]
  linarith only [mul_nonneg (sub_nonneg.mpr hu) t]

theorem phase_cost (q d t j : ℝ) (h : 0<t)
    (h₁ : j*π ≤ q*t) (h₂ : q ≤ 1-d) :
    d ≤ 1-j*π/t := by
  have a := (div_le_iff₀ h).mpr h₁
  linarith

theorem exponential (m : ℕ) :
    ((2:ℝ)^m)^2*((1/8)^m) = (1/2:ℝ)^m := by
  rw [← pow_mul,Nat.mul_comm, pow_mul,← mul_pow]
  norm_num

#print axioms width
#print axioms lobe
#print axioms pair
#print axioms vote
#print axioms better
#print axioms vote_mono
#print axioms phase_cost
#print axioms exponential
end DriveInterval
