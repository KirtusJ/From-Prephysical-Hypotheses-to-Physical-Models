import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace SpectralEdge

/- The scale lies between positive bounds. A band ending below L r²/R²
   at scale r can contribute at s only when s/L ≤ (r/R)^2. -/
theorem width {t u : ℝ} (hu : 0 ≤ u) (hu' : u ≤ 1)
    (h : t ≤ u^2) : 1-u ≤ 1-t := by
  nlinarith

theorem bandEnd {b M t : ℝ} (hb : 0 < b) (h : 2*b ≤ t^2) :
    (b*M)^2/t^2 ≤ b*M^2/2 := by
  have hp : 0 < t^2 := by linarith
  apply (div_le_iff₀ hp).mpr
  linarith [mul_le_mul_of_nonneg_left h (mul_nonneg hb.le (sq_nonneg M))]

theorem outer {s L R : ℝ} (hs : 0 ≤ s) (hl : s < L) (hR : L ≤ R) :
    R/(R-s) ≤ L/(L-s) := by
  have h1 := sub_pos.mpr hl
  have h2 := sub_pos.mpr (hl.trans_le hR)
  rw [div_le_div_iff₀ h2 h1]
  linarith [mul_le_mul_of_nonneg_right hR hs]

theorem strip {s L R d C : ℝ} (hs : 0 ≤ s) (hl : s < L) (hR : L ≤ R)
    (hd : 0 ≤ d) (h : d ≤ C*(1-s/L)) : R/(R-s)*d ≤ C := by
  have p := sub_pos.mpr hl
  have hp := hs.trans_lt hl
  apply le_trans (mul_le_mul_of_nonneg_right (outer hs hl hR) hd)
  apply le_trans (mul_le_mul_of_nonneg_left h (div_pos hp p).le)
  exact le_of_eq (by field_simp; ring)

/- The total spectral weight of one transform. The variable b is 1+a. -/
theorem mass {B b M : ℝ} (hb : 0 < b) :
    2*B*(b*M)^2*(1/(2*b)-1/6) = B*M^2*b*(1-b/3) := by
  field_simp
  ring

theorem bound {B b M : ℝ} (hb : 0 < b) (hm : b ≤ 2) (hp : 0 < B) (hM : 0 < M) :
    0 < B*M^2*b*(1-b/3) ∧ B*M^2*b*(1-b/3) ≤ B*M^2*b := by
  have h : 0 < B*M^2*b := mul_pos (mul_pos hp (sq_pos_of_pos hM)) hb
  exact ⟨mul_pos h (by linarith), mul_le_of_le_one_right h.le (by linarith)⟩

/- For a point mass m at s, S/(1-a z S) has a pole above the
   original support whenever a,m,s > 0 and a m < 1. -/
theorem extraPole {a m s : ℝ} (ha : 0 < a) (hm : 0 < m)
    (hs : 0 < s) (hb : a*m < 1) :
    s < s/(1-a*m) ∧ 1-a*(-s/(1-a*m))*(m/(-s/(1-a*m)+s)) = 0 := by
  have h := sub_pos.mpr hb
  constructor
  · rw [lt_div_iff₀ h]
    linarith [mul_pos hs (mul_pos ha hm)]
  · have hz : -s/(1-a*m)+s ≠ 0 := by
      rw [div_add' _ _ _ h.ne']
      exact div_ne_zero (by linarith [mul_pos hs (mul_pos ha hm)]) h.ne'
    rw [← mul_div_assoc, sub_eq_zero, eq_div_iff hz]
    field_simp
    ring

#print axioms width
#print axioms bandEnd
#print axioms outer
#print axioms strip
#print axioms mass
#print axioms bound
#print axioms extraPole
end SpectralEdge
