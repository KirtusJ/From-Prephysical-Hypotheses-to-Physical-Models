import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace RadPositive

/- Positivity at and away from zero momentum.
q is P minus the massless reference 1/(2k). -/
theorem det (F D H k : ℝ) (hk : 0 < k) :
    F*(k^2*F+D)-H^2 =
      (k*(F+D/(2*k^2)))^2 - D^2/(4*k^2) - H^2 := by
  field_simp
  ring

theorem excess (F D H k q : ℝ) (hk : 0 < k)
    (hq : q=F+D/(2*k^2)-1/(2*k)) :
    F*(k^2*F+D)-H^2-1/4 =
      k*(q-(D^2/(4*k^3)+H^2/k)) + k^2*q^2 := by
  rw [hq]
  field_simp
  ring

theorem high {F D H k q : ℝ} (hk : 0 < k)
    (hq : q=F+D/(2*k^2)-1/(2*k))
    (maj : D^2/(4*k^3)+H^2/k ≤ q) :
    0 < F ∧ 0 < k^2*F+D ∧ 1/4 ≤ F*(k^2*F+D)-H^2 := by
  have din : 1/4 ≤ F*(k^2*F+D)-H^2 := by
    rw [← sub_nonneg, excess F D H k q hk hq]
    exact add_nonneg (mul_nonneg hk.le (sub_nonneg.mpr maj))
      (mul_nonneg (sq_nonneg _) (sq_nonneg _))
  have hq0 : 0 ≤ q := le_trans (by positivity) maj
  have hm : 0 < F*(k^2*F+D) := by nlinarith [sq_nonneg H]
  rcases (mul_pos_iff.mp hm) with h|h
  · exact ⟨h.1,h.2,din⟩
  · have hp : 0 < F+D/(2*k^2) := by
      linarith [show 0 < 1/(2*k) by positivity]
    have ht : 0 < (F+D/(2*k^2))*(2*k^2) := mul_pos hp (by positivity)
    rw [add_mul,div_mul_cancel₀ _ (by positivity)] at ht
    linarith [mul_neg_of_pos_of_neg (pow_pos hk 2) h.1,h.2]

theorem low {F D H k : ℝ} (hF : 0 < F) (hd : 1/4+H^2 ≤ F*D) :
    0 < k^2*F+D ∧ 1/4 ≤ F*(k^2*F+D)-H^2 := by
  have pp : 0 < F*D := by linarith [sq_nonneg H]
  have pos := pos_of_mul_pos_right pp hF.le
  constructor
  · exact add_pos_of_nonneg_of_pos (mul_nonneg (sq_nonneg k) hF.le) pos
  · linarith [mul_nonneg (sq_nonneg k) (sq_nonneg F)]

theorem mixedPrice {v : ℝ} (hv : 0 < v) (s t : ℝ) :
    (s+t)^2 ≤ (1+v)*s^2+(1+1/v)*t^2 := by
  rw [← sub_nonneg, show (1+v)*s^2+(1+1/v)*t^2-(s+t)^2=(v*s-t)^2/v by
    field_simp; ring]
  exact div_nonneg (sq_nonneg _) hv.le

theorem cancellation (k U B D M H P : ℝ) (hk : 0 < k) :
    let F := U+B-(D-M*H)/(2*k^2)+P
    ((k^2*F+D)+k^2*F-k)/2=k^2*(U+B+P)+M*H/2-k/2 := by
  dsimp
  field_simp
  ring

theorem tune {z s f A b d : ℝ} (hs : 0 < s)
    (h : b=f/(2*s)+s*d+A/s^3+z*s) :
    d = -z+b/s-f/(2*s^2)-A/s^4 := by
  rw [h]
  field_simp
  ring

theorem core (d z : ℝ) (hd : -3*z/2 ≤ d) :
    3*z ≤ 2*d+6*z := by linarith

#print axioms det
#print axioms excess
#print axioms high
#print axioms low
#print axioms mixedPrice
#print axioms cancellation
#print axioms tune
#print axioms core
end RadPositive
