import Mathlib

/- Half-transmission parity and sign. The physical reduction to the
   scalar wavefunction f is given separately in HalfLoss.md. -/
namespace HalfLoss
open MeasureTheory Set

def weight (t L u : ℝ) := L - t*u

theorem weight_pos {t L u : ℝ} (ht : 0 < t) (hL : t < L) (hu : u ∈ Icc (-1:ℝ) 1) :
    0 < weight t L u := by
  unfold weight
  nlinarith [hu.2]

theorem reciprocal {t L : ℝ} (ht : 0 < t) (hL : t < L)
    (h : (L+t)/(L-t) ≤ Real.exp (2*t)) :
    IntervalIntegrable (fun u => 1 / weight t L u) volume (-1) 1 ∧
    (∫ u in (-1:ℝ)..1, 1 / weight t L u) ≤ 2 := by
  have hi : IntervalIntegrable (fun u => 1 / weight t L u) volume (-1) 1 := by
    apply ContinuousOn.intervalIntegrable
    rw [uIcc_of_le (by norm_num : (-1:ℝ) ≤ 1)]
    exact continuousOn_const.div (by unfold weight; fun_prop)
      (fun u hu => (weight_pos ht hL hu).ne')
  refine ⟨hi, ?_⟩
  have der : ∀ u ∈ uIcc (-1:ℝ) 1,
      HasDerivAt (fun x => Real.log (weight t L x) / (-t)) (1 / weight t L u) u := by
    intro u hu
    rw [uIcc_of_le (by norm_num : (-1:ℝ) ≤ 1)] at hu
    have hw := weight_pos ht hL hu
    have d : HasDerivAt (weight t L) (-t) u := by
      simpa [weight] using ((hasDerivAt_id' u).const_mul t).const_sub L
    have e := (d.log hw.ne').div_const (-t)
    convert e using 1
    field_simp
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt der hi]
  have hm : 0 < L-t := by linarith
  have hp : 0 < L+t := by linarith
  have he := (Real.log_le_iff_le_exp (div_pos hp hm)).mpr h
  rw [Real.log_div hp.ne' hm.ne'] at he
  simp only [weight, mul_one, mul_neg, sub_neg_eq_add]
  rw [← sub_div, div_le_iff_of_neg (by linarith : -t < 0)]
  linarith

/-- Integrated square completion for the vacuum component. -/
theorem envelope {t L : ℝ} (ht : 0 < t) (hL : t < L)
    (h : (L+t)/(L-t) ≤ Real.exp (2*t)) (f : ℝ → ℝ)
    (hf : IntervalIntegrable f volume (-1) 1)
    (hf2 : IntervalIntegrable (fun u => f u ^ 2) volume (-1) 1)
    (hu2 : IntervalIntegrable (fun u => u * f u ^ 2) volume (-1) 1)
    (hn : (∫ u in (-1:ℝ)..1, f u ^ 2) = 2) :
    t * ((∫ u in (-1:ℝ)..1, u * f u ^ 2) / 2) +
      ((∫ u in (-1:ℝ)..1, f u) / 2)^2 ≤ L := by
  obtain ⟨hi,hi2⟩ := reciprocal ht hL h
  set m := (∫ u in (-1:ℝ)..1, f u) / 2 with mh
  have hpt : ∀ u ∈ Icc (-1:ℝ) 1, (2*m) * f u ≤
      L * f u ^ 2 - t * (u * f u ^ 2) + m^2 * (1 / weight t L u) := by
    intro u hu
    have hw := weight_pos ht hL hu
    rw [← mul_div_assoc (m^2) 1 (weight t L u), ← sub_le_iff_le_add', le_div_iff₀ hw]
    unfold weight
    nlinarith only [sq_nonneg ((L - t * u)*f u - m)]
  have hsum := intervalIntegral.integral_mono_on (by norm_num : (-1:ℝ) ≤ 1)
    (hf.const_mul (2*m)) (((hf2.const_mul L).sub (hu2.const_mul t)).add (hi.const_mul (m^2))) hpt
  rw [intervalIntegral.integral_add ((hf2.const_mul L).sub (hu2.const_mul t)) (hi.const_mul (m^2)),
      intervalIntegral.integral_sub (hf2.const_mul L) (hu2.const_mul t)] at hsum
  simp only [intervalIntegral.integral_const_mul, hn] at hsum
  have he : (∫ u in (-1:ℝ)..1, f u) = 2*m := by linarith
  rw [he] at hsum
  linarith [mul_le_mul_of_nonneg_left hi2 (sq_nonneg m)]

theorem exp_bound (k : ℕ) : (2.718:ℝ)^k ≤ Real.exp (k:ℝ) := by
  simpa only [mul_one, Real.exp_nat_mul] using
    (show (2.718:ℝ)^k ≤ Real.exp (↑k * 1) by
      rw [Real.exp_nat_mul]
      exact pow_le_pow_left₀ (by norm_num) (by linarith [Real.exp_one_gt_d9]) _)

theorem ceiling (a b z : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hz : 0.0822 ≤ z) (hz' : z ≤ 0.085)
    (hspin : a^2 + z^2 ≤ 1) (hv : b ≤ (1+z)/2)
    (h1 : a+b ≤ 1.314) (h4 : 4*a+b ≤ 4.003) :
    2 * Real.sqrt (a^2+b^2) < 1.99352 := by
  have htop : a ≤ 0.99662 := by nlinarith
  have goal : a^2+b^2 < 0.99676^2 := by
    by_cases h : a ≤ 0.771
    · nlinarith
    by_cases h' : a ≤ 0.896
    · nlinarith only [h, h', htop, mul_nonneg (sub_nonneg.mpr (le_of_not_ge h)) (sub_nonneg.mpr h'),
        pow_le_pow_left₀ hb (show b ≤ 1.314-a by linarith) 2]
    · nlinarith only [h, h', htop, mul_nonneg (sub_nonneg.mpr (le_of_not_ge h')) (sub_nonneg.mpr htop),
        pow_le_pow_left₀ hb (show b ≤ 4.003-4*a by linarith) 2]
  have hs := (Real.sqrt_lt (by positivity : 0 ≤ a^2+b^2)
    (by norm_num : (0:ℝ) ≤ 0.99676)).mpr goal
  linarith

theorem uniform (f : ℝ → ℝ) (b z : ℝ)
    (hf : IntervalIntegrable f volume (-1) 1)
    (hf2 : IntervalIntegrable (fun u => f u ^ 2) volume (-1) 1)
    (hu2 : IntervalIntegrable (fun u => u * f u ^ 2) volume (-1) 1)
    (hn : (∫ u in (-1:ℝ)..1, f u ^ 2) = 2)
    (hb : 0 ≤ b) (hv : b ≤ (1+z)/2) (hz : 0.0822 ≤ z) (hz' : z ≤ 0.085)
    (hp : b ≤ ((∫ u in (-1:ℝ)..1, f u) / 2)^2)
    (ha : 0 ≤ (∫ u in (-1:ℝ)..1, u * f u ^ 2) / 2)
    (hspin : ((∫ u in (-1:ℝ)..1, u * f u ^ 2) / 2)^2 + z^2 ≤ 1) :
    2 * Real.sqrt (((∫ u in (-1:ℝ)..1, u * f u ^ 2) / 2)^2+b^2) < 1.99352 := by
  apply ceiling _ _ z ha hb hz hz' hspin hv
  · have h := envelope (t:=1) (L:=1.314) (by norm_num) (by norm_num)
      (by have he := exp_bound 2; norm_num at he ⊢; linarith) f hf hf2 hu2 hn
    linarith
  · have h := envelope (t:=4) (L:=4.003) (by norm_num) (by norm_num)
      (by have he := exp_bound 8; norm_num at he ⊢; linarith) f hf hf2 hu2 hn
    linarith

/-- Coordinate-wise clipping keeps every stencil index on its own scanline.
    The available span also rules out a zero divisor. -/
theorem stencil (x y : ℕ) (hx : x < 512) (hy : y < 512) :
    let lo := x - 2
    let hi := min (x+2) 511
    2 ≤ hi-lo ∧ hi-lo ≤ 4 ∧
    y*512 ≤ y*512+lo ∧ y*512+hi < (y+1)*512 ∧
    hi*512+y < 512*512 := by
  dsimp
  omega

/-- A scalar check of the mirror split for complex amplitudes
    (r,i) and (s,j) in the real-coordinate oscillator display. -/
theorem spin_cells (r i s j : ℝ) :
    let w := r*r + i*i + s*s + j*j
    let z := 2*(r*s+i*j)
    w+z = (r+s)^2 + (i+j)^2 ∧ w-z = (r-s)^2 + (i-j)^2 ∧ |z| ≤ w := by
  dsimp
  refine ⟨by ring, by ring, ?_⟩
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (r+s),sq_nonneg (i+j),sq_nonneg (r-s),sq_nonneg (i-j)]

#print axioms stencil
#print axioms spin_cells
#print axioms reciprocal
#print axioms envelope
#print axioms ceiling
#print axioms uniform
end HalfLoss
