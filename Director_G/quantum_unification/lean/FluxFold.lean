import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

namespace FluxFold

/- Reduction of every high-energy maximum to one center at the
sampling times. No cutoff in the number of maxima. -/
open Real

theorem argument (x : ℝ) (j k : ℕ) :
    k*(x - (2*(j:ℝ)+1)*π) = (k*x - ↑(k*j)*(2*π)) - k*π := by
  rw [Nat.cast_mul]
  ring

theorem cosine (x : ℝ) (j k : ℕ) :
    cos (k*(x-(2*(j:ℝ)+1)*π)) = (-1)^k * cos (k*x) := by
  rw [argument, cos_sub_nat_mul_pi, cos_sub_nat_mul_two_pi]

theorem sine (x : ℝ) (j k : ℕ) :
    sin (k*(x-(2*(j:ℝ)+1)*π)) = (-1)^k * sin (k*x) := by
  rw [argument, sin_sub_nat_mul_pi, sin_sub_nat_mul_two_pi]

theorem folded_cost (x : ℝ) (j : ℕ) :
    4-2*(1-cos x)=2*(1-cos (x-(2*(j:ℝ)+1)*π)) := by
  have h : cos (x-(2*(j:ℝ)+1)*π) = -cos x := by
    simpa using cosine x j 1
  rw [h]
  ring

theorem fold_control (x : ℝ) (j : ℕ)
    (hx : |x-(2*(j:ℝ)+1)*π| ≤ π) :
    4/π^2*(x-(2*(j:ℝ)+1)*π)^2 ≤ 4-2*(1-cos x) := by
  rw [folded_cost x j]
  have hf := cos_le_one_sub_mul_cos_sq hx
  simp only [div_eq_mul_inv] at hf ⊢
  linarith only [hf]

theorem distance (x y : ℝ) :
    (cos x - cos y)^2 + (sin x - sin y)^2 = 2*(1-cos (x-y)) := by
  rw [cos_sub]
  linarith only [sin_sq_add_cos_sq x, sin_sq_add_cos_sq y]

theorem near_grid (s t x : ℝ) :
    (cos (s*x) - cos (t*x))^2 + (sin (s*x) - sin (t*x))^2 ≤ (s-t)^2*x^2 := by
  rw [distance, ← sub_mul, ← mul_pow]
  linarith only [one_sub_sq_div_two_le_cos (x := (s-t)*x)]

theorem relative_bound (p b a q δ : ℝ) (h : π*δ*p ≤ 8*b)
    (hb : b=q*a) (ha : a≤π) (hq : 0<q) (hδ : 0<δ) : p/q ≤ 8/δ := by
  have h1 : π*(δ*p) ≤ π*(8*q) := by
    rw [hb] at h
    nlinarith [mul_le_mul_of_nonneg_left ha hq.le]
  have h2 := le_of_mul_le_mul_left h1 pi_pos
  exact (div_le_div_iff₀ hq hδ).mpr (by linarith)

#print axioms argument
#print axioms cosine
#print axioms sine
#print axioms folded_cost
#print axioms fold_control
#print axioms distance
#print axioms near_grid
#print axioms relative_bound
end FluxFold
