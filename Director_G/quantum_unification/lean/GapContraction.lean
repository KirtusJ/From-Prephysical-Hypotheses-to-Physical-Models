import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GapContraction

/- Frequency squared w, excess e. The contracted pair is admissible
for a shifted mass squared w+d, then corrected at the true mass. -/
noncomputable def excess (w a F D : ℝ) := w*F + D/2 - a/2

theorem compress (w a r F D : ℝ) (hr : r ≠ 0) :
    excess w a (r*F) (D/r) =
      excess (r^2*w) (r*a) F D/r := by
  unfold excess
  field_simp
  ring

theorem shifted (w d a b F D g : ℝ) (ha : a^2=w) (hb : b^2=w+d)
    (h : a+b≠0) :
    excess w a (F+d*g) D =
       excess (w+d) b F D + d*((-F)+1/(2*(a+b))+w*g) := by
  unfold excess
  field_simp
  nlinarith

theorem cancellation (a : ℝ) (ha : a≠0) :
    -1/(2*a)+1/(2*(a+a))+a^2*(1/(4*a^3))=0 := by
  have c : a^2*(1/(4*a^3))=1/(4*a) := by field_simp; ring
  rw [c]
  ring

theorem costRange (w d a b F D g u v : ℝ) (hw : 0≤w) (hd : 0≤d)
    (ha : a^2=w) (hb : b^2=w+d) (h : a+b≠0)
    (hf : 1/(2*a)-u ≤ F) (ht : 1/(2*(a+b)) ≤ 1/(4*a))
    (hg : g ≤ 1/(4*a^3)+v) (ha0 : a≠0) :
    excess w a (F+d*g) D ≤ excess (w+d) b F D + d*(u+w*v) := by
  rw [shifted w d a b F D g ha hb h]
  apply add_le_add le_rfl
  apply mul_le_mul_of_nonneg_left _ hd
  have i : w*(1/(4*a^3)) = 1/(4*a) := by
    rw [← ha]
    field_simp
    ring
  have j : 1/(2*a) = 1/(4*a)+1/(4*a) := by ring
  linarith [mul_le_mul_of_nonneg_left hg hw]

theorem mixDet (F G f g t : ℝ) :
    (t*F+(1-t)*f)*(t*G+(1-t)*g) =
    t^2*(F*G)+(1-t)^2*(f*g)+t*(1-t)*(F*g+f*G) := by ring

theorem geometric (F G f g : ℝ) (hF : 0≤F) (hg : 0≤g) (hf : 0≤f) (hG : 0≤G)
    (h : 1/4≤F*G) (i : 1/4≤f*g) : 1/2≤F*g+f*G := by
  have a : (1/4:ℝ)*(1/4) ≤ (F*G)*(f*g) :=
    mul_le_mul h i (by norm_num) (by linarith)
  have b : 1/4≤(F*g+f*G)^2 := by
    nlinarith only [a, sq_nonneg (F*g-f*G)]
  have c := add_nonneg (mul_nonneg hF hg) (mul_nonneg hf hG)
  nlinarith

theorem mix (F G f g t : ℝ) (ht : 0≤t) (hT : t≤1)
    (hF : 0≤F) (hg : 0≤g) (hf : 0≤f) (hG : 0≤G)
    (h : 1/4≤F*G) (i : 1/4≤f*g) :
    1/4≤(t*F+(1-t)*f)*(t*G+(1-t)*g) := by
  rw [mixDet]
  have a := geometric F G f g hF hg hf hG h i
  have b := mul_le_mul_of_nonneg_left a (mul_nonneg ht (sub_nonneg.mpr hT))
  linarith [mul_le_mul_of_nonneg_left h (sq_nonneg t),
            mul_le_mul_of_nonneg_left i (sq_nonneg (1-t))]

#print axioms compress
#print axioms shifted
#print axioms cancellation
#print axioms costRange
#print axioms mixDet
#print axioms geometric
#print axioms mix
end GapContraction
