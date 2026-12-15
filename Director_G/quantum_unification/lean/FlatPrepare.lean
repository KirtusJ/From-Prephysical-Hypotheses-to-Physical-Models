import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace FlatPrepare

/- Normalization: r is the positive mode frequency, w = r^2.
Write P=F+D/(2w). Then G=wP+D/2, e=wP-r/2. -/

theorem det_identity {r : ℝ} (p d : ℝ) (hr : 0 < r) :
    (p - d/(2*r^2))*(r^2*p+d/2) = (r*p)^2 - d^2/(4*r^2) := by
  field_simp
  ring

theorem sufficient {r p d : ℝ} (hr : 0 < r)
    (bound : 1/(2*r)+d^2/(4*r^3) ≤ p) :
    0 < p - d/(2*r^2) ∧
      1/4 + d^4/(16*r^4) ≤ (p - d/(2*r^2))*(r^2*p+d/2) := by
  let a := 1/(2*r)+d^2/(4*r^3)
  have ha : 0 < a := by unfold a; positivity
  constructor
  · have h : a - d/(2*r^2) = ((d-r)^2+r^2)/(4*r^3) := by
      unfold a
      field_simp
      ring
    have hh : 0 < ((d-r)^2+r^2)/(4*r^3) := by positivity
    change a ≤ p at bound
    rw [← h] at hh
    exact lt_of_lt_of_le hh (sub_le_sub bound le_rfl)
  · rw [det_identity _ _ hr]
    have b : 1/4 + d^4/(16*r^4) = (r*a)^2-d^2/(4*r^2) := by
      unfold a
      field_simp
      ring
    rw [b]
    exact sub_le_sub (pow_le_pow_left₀ (mul_pos hr ha).le
      (mul_le_mul_of_nonneg_left bound hr.le) 2) le_rfl

theorem low {w d a f : ℝ} (hw : 0 ≤ w) (hd : 0 < a)
    (da : a ≤ d) (hf : 1/(4*a) ≤ f) :
    0 < f ∧ 1/4 ≤ f*(w*f+d) := by
  have fp := lt_of_lt_of_le (by positivity : (0:ℝ) < 1/(4*a)) hf
  have h := (div_le_iff₀ (by positivity : (0:ℝ) < 4*a)).mp hf
  refine ⟨fp, ?_⟩
  linarith [mul_le_mul_of_nonneg_left da fp.le, mul_nonneg hw (sq_nonneg f)]

theorem added_cost {w c f a u d q : ℝ} (flow : d = w*c) :
    w*(f-c/2+d^2*q/4+a*u)+d/2 = w*f+w*d^2*q/4+a*(w*u) := by
  subst d
  ring

theorem annulus {w c d h a u b q : ℝ} (hw : 0 < w) :
    w*(a*u+b-d*(1-h)/(2*w)-c/2+(d+w*c)^2*q/4)+(d+w*c)/2 =
       w*(a*u+b)+d*h/2+w*(d+w*c)^2*q/4 := by
  field_simp
  ring

theorem adjustment {E e u : ℝ} (h : e ≤ E) (p : 0 < u) :
    0 ≤ (E-e)/u ∧ e+((E-e)/u)*u = E := by
  refine ⟨div_nonneg (by linarith) p.le, ?_⟩
  rw [div_mul_cancel₀ _ p.ne']
  ring

theorem reserve {a j T q E : ℝ} (ha : 0 ≤ a) (e : 0 ≤ E) (hj : 0 ≤ j)
    (hj' : j ≤ 4*E) (cap : a*E*T^4 ≤ 1/32) (cost : q ≤ a*j^2*T^4) :
    q ≤ E/2 := by
  have w : j^2 ≤ 16*E^2 := by nlinarith
  have v := mul_le_mul_of_nonneg_left w (show 0 ≤ a*T^4 by positivity)
  linarith [mul_le_mul_of_nonneg_left cap e]

#print axioms det_identity
#print axioms sufficient
#print axioms low
#print axioms added_cost
#print axioms annulus
#print axioms adjustment
#print axioms reserve
end FlatPrepare
