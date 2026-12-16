import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace StressSpin

/- Independent normalization, spin and rank checks.
The angular moments have been integrated explicitly in the text. -/

theorem stress_trace (a b c d U V : ℝ) :
    U*V/4+3*U*V/4-U*V+a^2+b^2+c^2+d^2-2*(a*b-c*d) =
    (b-a)^2+(c+d)^2 := by ring

theorem crossed (p q : ℝ) :
    ((1+p)^2/4)^2 - ((1+q)^2/4)^2 =
      (p-q)*(p+q+2)*((1+p)^2+(1+q)^2)/16 := by ring

theorem moment : ((2 + 6*(2/3) + 2/5)/16 : ℝ) = 2/5 := by norm_num

theorem same (l s : ℝ) : (4*l*s^2*2/32)/2 = l*s^2/8 := by ring

theorem opposite (l s n : ℝ) :
    2*l*s^2*(1+n)*(2/5)/32 = (n+1)*l*s^2/40 := by ring

theorem crossover (v n : ℝ) (hv : 0<v) :
    v/8 < (n+1)*v/40 ↔ 4 < n := by
  constructor
  · intro h
    by_contra! hn
    nlinarith [mul_le_mul_of_nonneg_right hn hv.le]
  · intro hn
    nlinarith [mul_pos (sub_pos.mpr hn) hv]

theorem perturbative (k l p x : ℝ) (hx : 0<x)
    (hp : 0<p) (h : k^2 < 3*l) (hu : 6*l*x/(40*p) ≤ 1/2) :
    k^2*x < 10*p := by
  rw [div_le_iff₀ (show 0<40*p by positivity)] at hu
  nlinarith [mul_lt_mul_of_pos_right h hx]

theorem polarization (a b c : ℝ) (ha : a = 0) (hb : b = 0)
    (hc : a+2*c+b=0) : c=0 := by linarith

theorem spin_one_residue (k A m E W K d : ℝ)
    (hs : 2*E = W+d) (hd : d*W=m) :
    -k^2*E^2*W^2/48-A*K^2*d^2/96 =
    -k^2*W^4/192 - k^2*m*(2*W^2+m)/192 - A*K^2*d^2/96 := by
  have h : E*W=(W^2+m)/2 := by nlinarith [congrArg (fun x : ℝ => x*W) hs]
  linear_combination -k^2*(E*W+(W^2+m)/2)/48*h

theorem contact_subtract (a c f h b d : ℝ) (hf : f≠0) (hh : h≠0) :
    (a*f+b)/f-(a*h+d)/h+c = b/f-d/h+c := by
  field_simp
  ring

#print axioms stress_trace
#print axioms crossed
#print axioms moment
#print axioms same
#print axioms opposite
#print axioms crossover
#print axioms perturbative
#print axioms polarization
#print axioms spin_one_residue
#print axioms contact_subtract
end StressSpin
