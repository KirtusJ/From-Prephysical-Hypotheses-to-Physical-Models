import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

namespace TimingSine

/- Consecutive sine amplitudes. Here m is the number of overlapping
positions and k is the shift. We use n=m+k in the article. -/
open Real Finset

theorem product (x y : ℝ) :
    2*sin x*sin (x+y) = cos y-cos (2*x+y) := by
  have h := cos_sub (x+y) x
  rw [add_sub_cancel_left] at h
  rw [show 2*x+y=x+y+x by ring, cos_add (x+y) x]
  linarith only [h]

theorem step_difference (x a : ℝ) :
    2*sin a*cos x = sin (x+a)-sin (x-a) := by
  rw [sin_add,sin_sub]
  ring

theorem telescope (a y : ℝ) (m : ℕ) :
    2*sin a*(∑ i ∈ range m, cos (2*((i:ℝ)+1)*a+y)) =
    sin ((2*(m:ℝ)+1)*a+y)-sin (a+y) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, mul_add, ih, step_difference, Nat.cast_succ,
       show 2*((m:ℝ)+1)*a+y+a=(2*((m:ℝ)+1)+1)*a+y by ring,
       show 2*((m:ℝ)+1)*a+y-a=(2*(m:ℝ)+1)*a+y by ring]
    ring

theorem sum_cos (a : ℝ) (m k : ℕ) (h : ((m:ℝ)+k+1)*a = π)
    (ha : sin a ≠ 0) :
    (∑ i ∈ range m, cos (2*((i:ℝ)+1)*a+k*a)) = -sin (((k:ℝ)+1)*a)/sin a := by
  have t := telescope a (k*a) m
  rw [show (2*(m:ℝ)+1)*a+k*a=2*π-((k:ℝ)+1)*a by rw [← h]; ring,
      sin_two_pi_sub, show a+k*a=((k:ℝ)+1)*a by ring] at t
  rw [eq_div_iff ha]
  linarith only [t]

theorem overlap (a : ℝ) (m k : ℕ) (h : ((m:ℝ)+k+1)*a = π)
    (ha : sin a ≠ 0) :
    (∑ i ∈ range m, 2*sin (((i:ℝ)+1)*a)*sin (((i:ℝ)+1)*a+k*a)) =
    m*cos (k*a)+sin (((k:ℝ)+1)*a)/sin a := by
  have r : (∑ i ∈ range m, 2*sin (((i:ℝ)+1)*a)*sin (((i:ℝ)+1)*a+k*a)) =
      ∑ i ∈ range m, (cos (k*a)-cos (2*((i:ℝ)+1)*a+k*a)) := by
    refine sum_congr rfl ?_
    intro i _
    rw [product, ← mul_assoc]
  rw [r,sum_sub_distrib,sum_cos a m k h ha,sum_const,card_range,nsmul_eq_mul]
  ring

theorem normalization (a : ℝ) (m : ℕ) (h : ((m:ℝ)+1)*a = π)
    (ha : sin a ≠ 0) :
    (∑ i ∈ range m, 2*sin (((i:ℝ)+1)*a)*sin (((i:ℝ)+1)*a)) = (m:ℝ)+1 := by
  simpa [div_self ha] using overlap a m 0 (by simpa using h) ha

#print axioms product
#print axioms step_difference
#print axioms telescope
#print axioms sum_cos
#print axioms overlap
#print axioms normalization
end TimingSine
