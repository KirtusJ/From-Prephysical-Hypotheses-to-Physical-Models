import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace StressClock

/- Stress and arrival times for the central ray.
The sharp estimate assumes the null index inequality in integral form.
No statement of PDE existence is encoded in this file. -/

theorem clock (b d v u : ℝ) (hb : b>0) (h : v-d = v-u/(2*b)) :
    u = 2*b*d := by
  have he : u/(2*b)=d := by linarith
  have eq := (div_eq_iff (by positivity : 2*b ≠ 0)).mp he
  linarith

theorem boost (a b d : ℝ) (ha : a ≠ 0) :
    2*(a*b)*(d/a) = 2*b*d := by
  field_simp
  ring

theorem trace_index (L x y z : ℝ)
    (h1 : 0 ≤ L-x) (h2 : 0 ≤ L-y) (h3 : 2*z ≤ x+y) : z ≤ L := by
  linarith

theorem shoulder_bound (I J T L p q : ℝ)
    (h1 : J ≤ T) (h2 : I-J ≤ q^2*L) (h3 : T = p*q/2)
    (h4 : q*L=p/2) : I ≤ p*q := by
  linarith [congrArg (fun x : ℝ => q*x) h4]

theorem short_bound (I L p q : ℝ) (hq : 0<q)
    (h1 : I ≤ L*q^2) (h2 : L*q < p) : I < p*q := by
  nlinarith [mul_lt_mul_of_pos_right h2 hq]

theorem sharp_family (p q e L beta : ℝ)
    (hp : 0<p) (he : 0<e) (he' : e<1)
    (hL : q*L = (1-e)*p) (hb : beta ≤ 1+e) :
    beta*q*L ≤ (1-e^2)*p ∧ (1-e^2)*p < p := by
  have hs : 0<(1-e)*p := mul_pos (by linarith) hp
  constructor
  · rw [mul_assoc, hL]
    nlinarith [mul_le_mul_of_nonneg_right hb hs.le]
  · nlinarith [mul_pos (sq_pos_of_pos he) hp]

theorem delay_bound (A g l b p I : ℝ)
    (hg : 0<g) (hl : 0≤l) (hb : 0≤b)
    (h : g^2*I ≤ p*(g*A)) :
    g*(8*b*l*I) ≤ 8*b*l*p*A := by
  have t : g*I ≤ p*A := le_of_mul_le_mul_left (by nlinarith) hg
  nlinarith [mul_le_mul_of_nonneg_left t (show 0 ≤ 8*b*l by positivity)]

theorem resolutions (L k m w cap : ℝ)
    (hw : 0≤w) (hL : 0≤L) (hm : w≤cap)
    (h : L ≤ k*m) : w*L ≤ cap*(k*m) :=
  mul_le_mul hm h hL (hw.trans hm)

theorem spectrum : 80+2+8+1+16+1+2+10 = 120 := by norm_num

#print axioms clock
#print axioms boost
#print axioms trace_index
#print axioms shoulder_bound
#print axioms short_bound
#print axioms sharp_family
#print axioms delay_bound
#print axioms resolutions
#print axioms spectrum
end StressClock
