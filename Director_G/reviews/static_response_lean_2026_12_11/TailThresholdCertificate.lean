import Mathlib

/-!
Exact finite arithmetic for the proposed threshold C=31.42, x=C/2=15.71.
The actual exponential expression is also bounded, using Mathlib's proved
nonnegative Taylor-sum lower bound for Real.exp. No probability distribution,
Gaussian regression, projector geometry, interval coverage, or noise model is
defined or certified by this file.
-/

open scoped BigOperators

noncomputable section

namespace StaticResponse.Threshold

def threshold : ℝ := 1571 / 50
def x : ℝ := 1571 / 100
def taylor (n : ℕ) (a : ℝ) : ℝ :=
  ∑ k ∈ Finset.range (n + 1), a ^ k / (Nat.factorial k : ℝ)
def P9 : ℝ := taylor 9 x
def E100 : ℝ := taylor 100 x

theorem half_threshold : threshold / 2 = x := by norm_num [threshold, x]

theorem x_positive : 0 < x := by norm_num [x]

theorem term_nonnegative {a : ℝ} (ha : 0 ≤ a) (k : ℕ) :
    0 ≤ a ^ k / (Nat.factorial k : ℝ) := by positivity

theorem taylor_nonnegative {a : ℝ} (ha : 0 ≤ a) (n : ℕ) : 0 ≤ taylor n a := by
  exact Finset.sum_nonneg fun k _ => term_nonnegative ha k

theorem one_le_taylor {a : ℝ} (ha : 0 ≤ a) (n : ℕ) : 1 ≤ taylor n a := by
  unfold taylor
  calc
    1 = a ^ 0 / (Nat.factorial 0 : ℝ) := by norm_num
    _ ≤ ∑ k ∈ Finset.range (n + 1), a ^ k / (Nat.factorial k : ℝ) :=
      Finset.single_le_sum (fun k _ => term_nonnegative ha k) (by simp)

theorem taylor_positive {a : ℝ} (ha : 0 ≤ a) (n : ℕ) : 0 < taylor n a := by
  exact lt_of_lt_of_le (by norm_num) (one_le_taylor ha n)

theorem taylor_monotone_degree {a : ℝ} (ha : 0 ≤ a) {m n : ℕ} (hmn : m ≤ n) :
    taylor m a ≤ taylor n a := by
  exact Finset.sum_le_sum_of_subset_of_nonneg
    (Finset.range_mono (Nat.add_le_add_right hmn 1))
    (fun k _ _ => term_nonnegative ha k)

theorem taylor_le_exp {a : ℝ} (ha : 0 ≤ a) (n : ℕ) : taylor n a ≤ Real.exp a := by
  exact Real.sum_le_exp_of_nonneg ha (n + 1)

set_option maxRecDepth 4096 in
set_option maxHeartbeats 0 in
/-- Only the terms through degree 28 are needed to certify the strict 5% bound. -/
theorem partial28_suffices : 20 * P9 < taylor 28 x := by
  norm_num [P9, taylor, x, Finset.sum_range_succ, Nat.factorial]

theorem finite_numerator_margin : 20 * P9 < E100 := by
  exact lt_of_lt_of_le partial28_suffices
    (taylor_monotone_degree x_positive.le (by norm_num : 28 ≤ 100))

theorem finite_certificate : P9 / E100 < (1 / 20 : ℝ) := by
  have hE : 0 < E100 := taylor_positive x_positive.le 100
  apply (div_lt_iff₀ hE).mpr
  linarith only [finite_numerator_margin]

theorem e100_le_exp : E100 ≤ Real.exp x := taylor_le_exp x_positive.le 100

/-- A real-exponential theorem. Its identification with a chi-square tail is external. -/
theorem exponential_tail_bound : Real.exp (-x) * P9 < (1 / 20 : ℝ) := by
  have hm : 20 * P9 < Real.exp x := lt_of_lt_of_le finite_numerator_margin e100_le_exp
  have he := Real.exp_pos x
  calc
    Real.exp (-x) * P9 = P9 / Real.exp x := by
      rw [Real.exp_neg, div_eq_mul_inv]
      ring
    _ < 1 / 20 := by
      apply (div_lt_iff₀ he).mpr
      linarith only [hm]

/-- The same finite certificate fails if C is rounded down to 31.40. -/
def roundedRatio : ℝ := taylor 9 (157 / 10) / taylor 100 (157 / 10)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem rounded_threshold_finite_above : (1 / 20 : ℝ) < roundedRatio := by
  norm_num [roundedRatio, taylor, Finset.sum_range_succ, Nat.factorial]

end StaticResponse.Threshold

#print axioms StaticResponse.Threshold.half_threshold
#print axioms StaticResponse.Threshold.x_positive
#print axioms StaticResponse.Threshold.term_nonnegative
#print axioms StaticResponse.Threshold.taylor_nonnegative
#print axioms StaticResponse.Threshold.one_le_taylor
#print axioms StaticResponse.Threshold.taylor_positive
#print axioms StaticResponse.Threshold.taylor_monotone_degree
#print axioms StaticResponse.Threshold.taylor_le_exp
#print axioms StaticResponse.Threshold.partial28_suffices
#print axioms StaticResponse.Threshold.finite_numerator_margin
#print axioms StaticResponse.Threshold.finite_certificate
#print axioms StaticResponse.Threshold.e100_le_exp
#print axioms StaticResponse.Threshold.exponential_tail_bound
#print axioms StaticResponse.Threshold.rounded_threshold_finite_above
