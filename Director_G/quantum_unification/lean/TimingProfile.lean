import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace TimingProfile

/- The piecewise slope, average height and bandwidth estimates use
q as the fraction of offsets retained at all times. -/
theorem rate (D q a E m p : ℝ) (hD : 0 ≤ D) (hq : 0 < q)
    (hm : q ≤ m) (h₁ : m ≤ 1) (hE : 0 ≤ E) (he : E ≤ 3*a)
    (h : p*m = D+E) : D ≤ p ∧ p ≤ (D+3*a)/q := by
  have hp : 0 ≤ p := nonneg_of_mul_nonneg_left (by linarith : 0 ≤ p*m)
    (lt_of_lt_of_le hq hm)
  constructor
  · linarith only [h,hE,mul_le_mul_of_nonneg_left h₁ hp]
  · rw [le_div_iff₀ hq]
    linarith only [h,he,mul_le_mul_of_nonneg_left hm hp]

theorem cumulative (q x y V : ℝ) (hq : 0 < q) (h₁ : q ≤ 1)
    (hV : 0 < V) (hx : x < y) (hy : y ≤ V) :
    x-(1-q)*x^2/(2*V) < y-(1-q)*y^2/(2*V) := by
  have h : 0 < 2*V-(1-q)*(y+x) := by
    linarith only [mul_pos hq hV, mul_le_mul_of_nonneg_left
      (show y+x ≤ 2*V by linarith) (sub_nonneg.mpr h₁)]
  have h₂ := mul_pos (sub_pos.mpr hx) h
  field_simp
  rw [div_lt_div_iff_of_pos_right (show 0 < 2*V by linarith)]
  linarith only [h₂]

theorem endpoint (q V : ℝ) (hV : 0 < V) :
    V-(1-q)*V^2/(2*V) = (1+q)*V/2 := by field_simp; ring

theorem height (q D L M A B h V : ℝ) (hq : 0 < q)
    (h₁ : h = D*(L-M)+A) (h₂ : (1+q)*V/2 = D*M+B) :
    h+V = D*L + D*(1-q)/(1+q)*M+A+2*B/(1+q) := by
  have hv : 0 < 1+q := by linarith
  rw [h₁]
  field_simp
  linarith only [h₂]

theorem averaged (q h V R : ℝ) :
    (1-q)*(h+V/2-R)+q*(h+V) = h+(1+q)*V/2-(1-q)*R := by ring

theorem slope_gain (q D M : ℝ) (hD : 0 < D) (hd : D < q)
    (hq : q < 1) (hM : 0 < M) :
    D*(1-q)/(1+q)*M < M := by
  have e : D*(1-q) < 1+q := by nlinarith
  exact mul_lt_of_lt_one_left hM ((div_lt_one (by linarith)).mpr e)

theorem margin (m p D E w r : ℝ) (hm : 0 ≤ m) (hu : m ≤ 1)
    (hE : 0 ≤ E) (hr : p*m = D+E) (ha : p-E/8 ≤ w) (hb : m*w-E/4 ≤ r) :
    D+E/2 ≤ r := by
  linarith only [hE,hr,hb,mul_le_mul_of_nonneg_left ha hm,
    mul_le_mul_of_nonneg_right hu hE]

#print axioms rate
#print axioms cumulative
#print axioms endpoint
#print axioms height
#print axioms averaged
#print axioms slope_gain
#print axioms margin
end TimingProfile
