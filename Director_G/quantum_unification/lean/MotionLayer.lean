import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic

namespace MotionLayer

/- Any entire connected high-energy transition has length of order ε
   under an integrated pressure estimate and L E ≤ K ε. -/
open MeasureTheory Set

theorem energy {E L k e t : ℝ} (hL : 0 < L) (hE : e ≤ E)
    (he : 0 < e) (h : L * E ≤ k * t) : e^2 ≤ k*t*(E/L) := by
  rw [← mul_div_assoc]
  apply (le_div_iff₀ hL).mpr
  have h1 := mul_le_mul_of_nonneg_right h (he.le.trans hE)
  have h2 := mul_le_mul_of_nonneg_left (show e^2 ≤ E^2 by nlinarith) hL.le
  nlinarith

theorem duration (E L : ℝ → ℝ) {a b k e t C : ℝ} (hab : a ≤ b)
    (hk : 0 < k) (ht : 0 < t) (he : 0 < e)
    (localBound : ∀ x ∈ Icc a b, 0 < L x ∧ e ≤ E x ∧ L x * E x ≤ k*t)
    (integrable : IntervalIntegrable (fun x => E x / L x) volume a b)
    (bound : (∫ x in a..b, E x / L x) ≤ C) :
    (b-a)*e^2 ≤ k*t*C := by
  have v : (∫ _ in a..b, e^2) ≤ (∫ x in a..b, k*t*(E x/L x)) := by
    apply intervalIntegral.integral_mono_on hab intervalIntegrable_const
      (integrable.const_mul _)
    intro x hx
    obtain ⟨h1,h2,h3⟩ := localBound x hx
    exact energy h1 h2 he h3
  rw [intervalIntegral.integral_const, smul_eq_mul, intervalIntegral.integral_const_mul] at v
  exact v.trans (mul_le_mul_of_nonneg_left bound (mul_pos hk ht).le)

#print axioms energy
#print axioms duration
end MotionLayer
