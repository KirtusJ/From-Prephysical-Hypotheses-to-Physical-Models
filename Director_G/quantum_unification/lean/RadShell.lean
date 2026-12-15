import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace RadShell

/- Algebra for the interior core, boundary layer and infrared constraint.
The positive number K is the volume factor in p ≤ M + K*Δ. -/

theorem origin {F p H : ℝ} (hF : 0 < F)
    (det : 1/4 ≤ F*p-H^2) : 0 < p := by
  by_contra! hp
  nlinarith [mul_nonpos_of_nonneg_of_nonpos hF.le hp, sq_nonneg H]

theorem inner {D V A : ℝ} (v : 0 < V) (a : 0 ≤ A)
    (pos : 0 < V*D-A) : 0 < D := by
  by_contra! non
  linarith [mul_nonpos_of_nonneg_of_nonpos v.le non]

theorem radial {T s : ℝ} (ht : 0 < T) (hs : T/2 < s) :
    0 < s-T^2/(4*s) ∧ s-T^2/(4*s) ≤ s := by
  have h : 0 < 4*s := by linarith
  constructor
  · apply sub_pos.mpr
    apply (div_lt_iff₀ h).mpr
    nlinarith [mul_pos (show 0 < 2*s-T by linarith) (show 0 < 2*s+T by linarith)]
  · exact sub_le_self s (div_nonneg (sq_nonneg T) h.le)

theorem quarter {T s : ℝ} (ht : 0 < T) (hs : T ≤ s) :
    3*s/4 ≤ s-T^2/(4*s) := by
  have h : 0 < 4*s := by linarith
  suffices T^2/(4*s) ≤ s/4 by linarith
  apply (div_le_iff₀ h).mpr
  nlinarith

theorem mismatch {w d b s A c : ℝ} (ha : 0 < A) (hs : 0 < s)
    (hw : 0 ≤ w) (hd : 0 < d) (hc : 0 < c)
    (edge : w/(2*s)+d*c+A/s^3 ≤ b) : 0 < b := by
  have g := div_nonneg hw (mul_pos (by norm_num : (0:ℝ)<2) hs).le
  linarith [mul_pos hd hc, div_pos ha (pow_pos hs 3)]

theorem defect {p M D K e : ℝ} (p0 : 0 < p) (k : 0 < K)
    (mass : p ≤ M+K*D) (edge : M ≤ e) : -e/K < D := by
  apply (div_lt_iff₀ k).mpr
  linarith

theorem epoch {D c b e K s A : ℝ} (k : 0 < K) (hs : 0 < s)
    (he : 0 ≤ e) (hD : -e/K < D) (hc : 0 < c) (cs : c ≤ s)
    (edge : D*c+A/s^3 ≤ b) : A < (b+e*s/K)*s^3 := by
  apply (div_lt_iff₀ (pow_pos hs 3)).mp
  have aux : -e*s/K ≤ -e/K*c := by
    rw [div_mul_eq_mul_div]
    exact div_le_div_of_nonneg_right (mul_le_mul_of_nonpos_left cs (neg_nonpos.mpr he)) k.le
  rw [neg_mul,neg_div] at aux
  linarith [mul_lt_mul_of_pos_right hD hc]

theorem comparison {p M D K c b s : ℝ} (k : 0 < K) (hs : 0 < s)
    (hc : 3*s/4 ≤ c) (hb : 0 ≤ b)
    (mass : p ≤ M+K*D) (edge : D*c ≤ b) :
    p ≤ M + K*(4*b/(3*s)) := by
  apply le_trans mass
  apply add_le_add_left
  apply mul_le_mul_of_nonneg_left _ k.le
  apply (le_div_iff₀ (show 0 < 3*s by linarith)).mpr
  rcases le_total D 0 with h | h
  · nlinarith [mul_nonpos_of_nonpos_of_nonneg h hs.le]
  · nlinarith [mul_le_mul_of_nonneg_left hc h]

#print axioms origin
#print axioms inner
#print axioms radial
#print axioms quarter
#print axioms mismatch
#print axioms defect
#print axioms epoch
#print axioms comparison
end RadShell
