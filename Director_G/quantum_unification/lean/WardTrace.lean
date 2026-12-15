import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace WardTrace

/- Lower bounds after the locality reduction. M is the mass scale.
A is the sum of the cutoff overlaps; V denotes a variance. -/

theorem gram_bound (a b c d x y : ℝ)
    (hx : x^2 ≤ a*b) (hy : y^2 ≤ c*d) (hbd : b = d)
    (hb : 0 ≤ b) (h : a+c ≤ 2) : (x+y)^2 ≤ 4*b := by
  subst d
  nlinarith [mul_le_mul_of_nonneg_right h hb, sq_nonneg (x-y)]

theorem weighted_rows (M B A N V W : ℝ) (hM : 0 < M)
    (hA : 0 < A)
    (hl : M^3*N*A ≤ W) (hn : 0 < N) (hu : W^2 ≤ 8*B^2*M^4*A*V) :
    A ≤ 8*B^2*V/(N^2*M^2) := by
  have hp : 0 < M^3*N*A := mul_pos (mul_pos (pow_pos hM 3) hn) hA
  have hm : (M^3*N*A)^2 ≤ W^2 := by nlinarith
  rw [le_div_iff₀ (mul_pos (pow_pos hn 2) (pow_pos hM 2))]
  apply le_of_mul_le_mul_right _ (mul_pos (pow_pos hM 4) hA)
  linarith

theorem cutoff_contract (t b : ℝ) (hl : 0 ≤ t) (hu : t ≤ 1) :
    (t*b)^2 ≤ t*b^2 := by
  have h : t^2 ≤ t := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg b)]

theorem collective (n c e δ var : ℝ) (he : 0 ≤ n*c-e)
    (x y : ℝ)
    (hx : x^2 ≤ δ*var) (hy : y^2 ≤ δ*var) (h : n*c-e ≤ x+y) :
    (n*c-e)^2 ≤ 4*δ*var := by
  have hs : (n*c-e)^2 ≤ (x+y)^2 := by nlinarith
  nlinarith [sq_nonneg (x-y)]

theorem weight_independent (w n d : ℝ) (hw : 0 < w) (hn : 0 < n) :
    (w*d)/(w*n) = d/n := by field_simp; ring

theorem finite_duration (t T r M : ℝ) (hm : 0 < M) (h : r < (T-t)*M) :
    t + r/M < T := by
  rw [← lt_sub_iff_add_lt', div_lt_iff₀ hm]
  exact h

#print axioms gram_bound
#print axioms weighted_rows
#print axioms cutoff_contract
#print axioms collective
#print axioms weight_independent
#print axioms finite_duration
end WardTrace
