import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.Convex.SpecificFunctions.Basic

namespace TimingRank

/- Exact constants in the scalar determinant bound. The chord of log
on [1/2,1] replaces differentiation of the increasing tail factor. -/
open Finset Real

theorem chord {x : ℝ} (hx : 0 < x) (hu : x ≤ 1) :
    (1+x) * log (1+x) ≤ 2*x*log 2 := by
  have hd : 0 < 1+x := by linarith
  have a : 0 ≤ (1-x)/(1+x) := div_nonneg (by linarith) hd.le
  have b : 0 ≤ 2*x/(1+x) := div_nonneg (by linarith) hd.le
  have h := strictConcaveOn_log_Ioi.concaveOn.2
    (show (1:ℝ) ∈ Set.Ioi 0 from (show (0:ℝ) < 1 by norm_num))
    (show (2:ℝ)⁻¹ ∈ Set.Ioi 0 from inv_pos.mpr (by norm_num : (0:ℝ) < 2))
    a b (by field_simp; ring)
  simp only [smul_eq_mul, log_one, mul_zero, zero_add, log_inv] at h
  rw [show (1-x)/(1+x) * 1 + 2*x/(1+x) * (2:ℝ)⁻¹ = (1+x)⁻¹ by
    field_simp; ring, log_inv] at h
  have h' := mul_le_mul_of_nonneg_left h hd.le
  rw [← mul_assoc, mul_div_cancel₀ _ hd.ne'] at h'
  linarith

theorem scalar_tail {k w : ℝ} (hk : 0 < k) (hw : 0 < w) (hb : k*w ≤ 1) :
    w * ((1+k*w)/(k*w)*log (1+k*w)-log (k*w)) ≤
    (2*log 2 - log k)*w - w*log w := by
  have h := chord (mul_pos hk hw) hb
  have g : (1+k*w)/(k*w)*log (1+k*w) ≤ 2*log 2 := by
    rw [div_mul_eq_mul_div, div_le_iff₀ (mul_pos hk hw)]
    linarith
  rw [log_mul hk.ne' hw.ne']
  linarith only [mul_le_mul_of_nonneg_left g hw.le]

theorem tail {ι : Type*} [Fintype ι] (w : ι → ℝ) {k : ℝ}
    (hk : 0 < k) (hw : ∀ i, 0 < w i) (hb : ∀ i, k*w i ≤ 1)
    (h1 : ∑ i, w i = 1) :
    (∑ i, w i * ((1+k*w i)/(k*w i)*log (1+k*w i)-log (k*w i))) ≤
    2*log 2 - log k - ∑ i, w i*log (w i) := by
  have h := sum_le_sum (s:=univ) fun i _ => scalar_tail hk (hw i) (hb i)
  rwa [sum_sub_distrib, ← mul_sum, h1, mul_one] at h

theorem small_term (y t : ℝ) :
    log (1+t^2*y^2) ≤ t^2*y^2 := by
  have e := mul_nonneg (sq_nonneg t) (sq_nonneg y)
  linarith only [log_le_sub_one_of_pos (show 0 < 1+t^2*y^2 by linarith)]

theorem small_sum {ι : Type*} [Fintype ι] (y : ι → ℝ) (t k : ℝ)
    (hk : 0 < k) (ht : 0 < t) (h : ∑ i, (y i)^2 ≤ 1/k) :
    (∑ i, log (1+t^2*(y i)^2)) / (2*t^2) ≤ 1/(2*k) := by
  have a := sum_le_sum (s:=univ) fun i _ => small_term (y i) t
  rw [← mul_sum] at a
  rw [div_le_iff₀ (by positivity : 0 < 2*t^2)]
  refine le_trans (a.trans (mul_le_mul_of_nonneg_left h (sq_nonneg t))) ?_
  exact le_of_eq (by field_simp; ring)

theorem rank_estimate (H L T S c x : ℝ)
    (h₁ : T ≤ S-L+c) (h₂ : H ≤ -S) (h₃ : x ≤ H+T) :
    x ≤ c-L := by linarith

#print axioms chord
#print axioms scalar_tail
#print axioms tail
#print axioms small_term
#print axioms small_sum
#print axioms rank_estimate
end TimingRank
