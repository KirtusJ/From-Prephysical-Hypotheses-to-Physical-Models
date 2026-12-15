import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Positivity

namespace CylRange

/- Capped expectation scaling. The analytic tail lemma enters as a
   hypothesis on the least tangent norm for each cap. -/
open Real Filter Topology

theorem contour (x : ℝ) :
    -(x*(1/4)) + x*(1/4)^2 + (x/2)*(1/4) = -(x/16) := by ring

theorem jet (u v t s : ℝ) (p : u*t+v=0) (q : u*s+v=0)
    (ht : t<s) : u=0 ∧ v=0 := by
  have e : u*(s-t)=0 := by rw [mul_sub]; linarith
  have hu := (mul_eq_zero.mp e).resolve_right (sub_pos.mpr ht).ne'
  rw [hu,zero_mul,zero_add] at p
  exact ⟨hu,p⟩

theorem energy (d x f b p : ℝ) (hd : 0<d) (hx : 0<x) (hp : 0<p)
    (error : d*p ≤ b+f) (fine : 2*b ≤ d*p) :
    x*(d*p/2)^2 ≤ x*f^2 := by
  apply mul_le_mul_of_nonneg_left _ hx.le
  exact pow_le_pow_left₀ (by positivity) (by linarith) 2

theorem logarithm (d x p m : ℝ) (hd : 0<d) (hx : 0<x) (hp : 0<p)
    (h : x*(d*p/2)^2 ≤ m) :
    log x+2*log d+2*log p-2*log 2 ≤ log m := by
  have r := log_le_log (by positivity) h
  rw [log_mul hx.ne' (by positivity), log_pow, log_div (by positivity) (by norm_num),
    log_mul hd.ne' hp.ne'] at r
  norm_num at r
  linarith

theorem scale (x a b p : ℝ) (hx : 0<x) (ha : 0<a)
    (h : x*(a*p/2)^2 ≤ b) (hp : 0<p) (R : ℝ) (hr : 0<R) :
    (log x+2*log a)/R+2*(log p-log 2)/R ≤ log b/R := by
  rw [← add_div]
  apply div_le_div_of_nonneg_right _ hr.le
  linarith [logarithm a x p b ha hx hp h]

theorem squeeze (x lower upper : ℕ → ℝ) (r : ℝ)
    (lo : Tendsto lower atTop (𝓝 0)) (hi : Tendsto upper atTop (𝓝 0))
    (h : ∀ᶠ i in atTop, r+lower i ≤ x i ∧ x i ≤ r+upper i) :
    Tendsto x atTop (𝓝 r) := by
  have a : Tendsto (fun n => r+lower n) atTop (𝓝 r) := by simpa using lo.const_add r
  have b : Tendsto (fun n => r+upper n) atTop (𝓝 r) := by simpa using hi.const_add r
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le' a b
    (h.mono fun i u => u.1) (h.mono fun i u => u.2)

#print axioms contour
#print axioms jet
#print axioms energy
#print axioms logarithm
#print axioms scale
#print axioms squeeze
end CylRange
