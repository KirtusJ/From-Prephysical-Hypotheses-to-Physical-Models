import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/- Algebraic endpoint checks for the one-layer detector.
   The slope estimate, displacement implementation and Wick bounds
   are inputs from the accompanying analysis. -/
namespace SmallPair

theorem occupation {δ j n : ℝ} (hj : 0 < j)
    (secant : 0.004 ≤ j*(0.052*δ)) (number : n = 1/(2*j)-δ/2) :
    n ≤ 6*δ := by
  have hh : 1/(2*j) ≤ 13*δ/2 := by
    rw [div_le_iff₀ (by positivity)]
    linarith
  linarith

theorem bounds {δ n b s c v p : ℝ} (hd : 0 < δ)
    (hn : 0 ≤ n) (hn' : n ≤ 6*δ)
    (hb : 0.49960 ≤ b) (hb' : b ≤ 0.49962)
    (hs : 0.70665 ≤ s) (hs' : s ≤ 0.70667)
    (hc : |c - s^2*(n+δ/2)| ≤ 0.0001*δ)
    (hv : |v - p - b*n| ≤ 0.0001*δ) :
    0.4955*δ ≤ 2*(c-v)+2*p ∧ 2*(c-v)+2*p ≤ 0.5*δ := by
  obtain ⟨hl,hu⟩ := abs_le.mp hc
  obtain ⟨gl,gu⟩ := abs_le.mp hv
  have l : 0.49935 ≤ s^2 := by nlinarith [sq_nonneg (s-0.70665)]
  have u : s^2 ≤ 0.49939 := by nlinarith [mul_nonneg (sub_nonneg.mpr hs') (show 0 ≤ 0.70667+s by linarith)]
  have np : 0 ≤ n+δ/2 := by linarith
  constructor
  · linarith [mul_le_mul_of_nonneg_right l np,mul_le_mul_of_nonneg_right hb' hn]
  · linarith [mul_le_mul_of_nonneg_right u np,mul_le_mul_of_nonneg_right hb hn]

theorem oriented {δ n s c e : ℝ} (hd : 0 < δ) (hs : 0.70665 ≤ s)
    (hc : |c - s^2*(n+δ/2)| ≤ 0.0001*δ)
    (he : |e| ≤ s^2*n+0.0001*δ) : |e| < c := by
  have l : 0.49935 ≤ s^2 := by nlinarith [sq_nonneg (s-0.70665)]
  linarith [(abs_le.mp hc).1,mul_le_mul_of_nonneg_right l hd.le]

theorem positive {δ p b : ℝ} (hd : 0 < δ)
    (lo : 0.4955*δ ≤ b+2*p) (low : p ≤ 0.2*δ) : 0 < b := by linarith

theorem negative {δ p b : ℝ} (hd : 0 < δ)
    (hi : b+2*p ≤ 0.5*δ) (high : δ ≤ p) : b < 0 := by linarith

def dephase (b q r x : ℝ) :=
  (1-x)^2*b - 2*x*(1-x)*(q+r-2*q*r) - 2*x^2*q*(1-q)

theorem survives {δ b q r x : ℝ} (hd : 0 < δ) (cap : δ ≤ 2/10^13)
    (lo : 0.495*δ ≤ b) (hq : 0 ≤ q) (qcap : q ≤ 0.02375)
    (hr : 0 ≤ r) (rcap : r ≤ 0.00001)
    (hx : 0 ≤ x) (small : x ≤ 10.4*δ) : 0 < dephase b q r x := by
  have xhi : x ≤ 0.00001 := by linarith
  have good : 0.9999 ≤ (1-x)^2 := by nlinarith [sq_nonneg x]
  have mix : (1-x)*(q+r-2*q*r)+x*q*(1-q) ≤ 0.02376 := by
    have a : q+r-2*q*r ≤ 0.02376 := by nlinarith
    have d : q*(1-q) ≤ 0.02376 := by nlinarith [sq_nonneg q]
    linarith [mul_le_mul_of_nonneg_left a (show 0 ≤ 1-x by linarith),
      mul_le_mul_of_nonneg_left d hx]
  unfold dephase
  linarith [mul_le_mul_of_nonneg_left mix hx,
    mul_le_mul good lo (by positivity) (sq_nonneg _)]

theorem erased {δ b q r x : ℝ} (hi : b ≤ 0.501*δ)
    (hq : 0.02374 ≤ q) (qcap : q ≤ 0.02375) (hr : 0 ≤ r)
    (hx : 0 ≤ x) (h1 : x ≤ 1) (large : 10.6*δ ≤ x) :
    dephase b q r x ≤ 0 := by
  have mix : 0.02374 ≤ q+r-2*q*r := by nlinarith
  have ce : (1-x)*b ≤ 2*x*(q+r-2*q*r) := by
    have bcap : b ≤ 0.04748*x := by linarith
    linarith [mul_le_mul_of_nonneg_left bcap (sub_nonneg.mpr h1),
      sq_nonneg x,mul_le_mul_of_nonneg_left mix hx]
  have qpos : 0 ≤ q := by linarith
  have tail : 0 ≤ 2*x^2*q*(1-q) := mul_nonneg
    (by positivity) (by linarith)
  unfold dephase
  linarith [mul_le_mul_of_nonneg_left ce (sub_nonneg.mpr h1)]

#print axioms occupation
#print axioms bounds
#print axioms oriented
#print axioms positive
#print axioms negative
#print axioms survives
#print axioms erased
end SmallPair
