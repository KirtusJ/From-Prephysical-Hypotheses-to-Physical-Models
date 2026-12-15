import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Positivity

namespace RadChord

open MeasureTheory intervalIntegral
noncomputable section

/- The constants A and Z include the two numerical multipliers, so the
cosmological parameter in this normalization is -5 Z / 2. -/
def ratio (u D A Z x : ℝ) := u+D*x-A/x^3-Z*x^5
def line (a b x U W : ℝ) := ((b-x)*U+(x-a)*W)/(b-a)
def invErr (a b x : ℝ) :=
  (a^2*b^2 + a*b*(a+b)*x + (a^2+a*b+b^2)*x^2)/(a^3*b^3*x^3)
def powErr (a b x : ℝ) :=
  (a+b)*(a^2+b^2) + x*(a^2+a*b+b^2) + x^2*(a+b) + x^3

theorem inverse {a b x : ℝ} (ha : 0 < a) (hab : a < b) (hx : 0 < x) :
    line a b x (1/a^3) (1/b^3) - 1/x^3 = (x-a)*(b-x)*invErr a b x := by
  have hb := ha.trans hab
  have hp := sub_pos.mpr hab
  unfold line invErr
  field_simp
  ring

theorem power {a b : ℝ} (hab : a < b) (x : ℝ) :
    line a b x (a^5) (b^5) - x^5 = (x-a)*(b-x)*powErr a b x := by
  have hp := sub_pos.mpr hab
  unfold line powErr
  field_simp
  ring

theorem point {a b A Z : ℝ} (ha : 0 < a) (hab : a < b)
    (hA : 0 ≤ A) (hZ : 0 ≤ Z) (u D x : ℝ) (hx : x ∈ Set.Icc a b) :
    line a b x (ratio u D A Z a) (ratio u D A Z b) ≤ ratio u D A Z x := by
  have hb := ha.trans hab
  have hxp := ha.trans_le hx.1
  have hp := sub_pos.mpr hab
  have hba := sub_nonneg.mpr hx.1
  have hbx := sub_nonneg.mpr hx.2
  have ei : 0 ≤ invErr a b x := by unfold invErr; positivity
  have ep : 0 ≤ powErr a b x := by unfold powErr; positivity
  apply sub_nonneg.mp
  have dec : ratio u D A Z x - line a b x (ratio u D A Z a) (ratio u D A Z b) =
      A*(line a b x (1/a^3) (1/b^3)-1/x^3) + Z*(line a b x (a^5) (b^5)-x^5) := by
    unfold line ratio
    field_simp
    ring
  rw [dec, inverse ha hab hxp, power hab]
  exact add_nonneg (mul_nonneg hA (mul_nonneg (mul_nonneg hba hbx) ei))
    (mul_nonneg hZ (mul_nonneg (mul_nonneg hba hbx) ep))

theorem quad (C m a b : ℝ) :
    (∫ t in a..b, t * (C+m*t)) =
      (b-a)*(a*(C+m*a)+b*(C+m*b))/2 - m*(b-a)^3/6 := by
  have hg (x : ℝ) : HasDerivAt (fun t => C/2*t^2+m/3*t^3) (x*(C+m*x)) x := by
    convert ((((hasDerivAt_id' x).pow 2).const_mul (C/2)).add
      (((hasDerivAt_id' x).pow 3).const_mul (m/3))) using 1
    push_cast
    ring
  have hc : Continuous (fun t : ℝ => t*(C+m*t)) := by fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun x _ => hg x) (hc.intervalIntegrable a b)]
  ring

theorem chord {a b A Z : ℝ} (ha : 0 < a) (hab : a < b)
    (hA : 0 ≤ A) (hZ : 0 ≤ Z) (u D : ℝ)
    (hf : IntervalIntegrable (fun t => t*ratio u D A Z t) volume a b) :
    (b-a)*(a*ratio u D A Z a+b*ratio u D A Z b)/2 -
    (∫ t in a..b, t*ratio u D A Z t) ≤
      (ratio u D A Z b-ratio u D A Z a)/(b-a)*(b-a)^3/6 := by
  let U := ratio u D A Z a
  let W := ratio u D A Z b
  let C := (b*U-a*W)/(b-a)
  let m := (W-U)/(b-a)
  have hp := sub_pos.mpr hab
  have hint : Continuous (fun t : ℝ => t*(C+m*t)) := by fun_prop
  have he (x : ℝ) : C + m*x = line a b x U W := by
    unfold C m line
    field_simp
    ring
  have hout := intervalIntegral.integral_mono_on hab.le (hint.intervalIntegrable a b) hf
    (fun x hx => mul_le_mul_of_nonneg_left ((he x).le.trans (point ha hab hA hZ u D x hx))
      (ha.trans_le hx.1).le)
  have h1 : C+m*a = U := by unfold C m; field_simp; ring
  have h2 : C+m*b = W := by unfold C m; field_simp; ring
  rw [quad, h1, h2] at hout
  change (b-a)*(a*U+b*W)/2 - _ ≤ m*(b-a)^3/6
  linarith

theorem slope {s T : ℝ} (ht : 0 < T) (hs : T/2 < s) (Y h : ℝ) :
    ((Y+T*h)/(s+T/2)-(Y-T*h)/(s-T/2))/T = (2*s*h-Y)/(s^2-T^2/4) := by
  have hr := sub_pos.mpr hs
  have hl : 0 < s+T/2 := by linarith
  rw [show s^2-T^2/4=(s+T/2)*(s-T/2) by ring]
  apply (div_eq_iff ht.ne').mpr
  rw [div_sub_div _ _ hl.ne' hr.ne', div_mul_eq_mul_div]
  congr 1
  ring

end

#print axioms inverse
#print axioms power
#print axioms point
#print axioms quad
#print axioms chord
#print axioms slope
end RadChord
