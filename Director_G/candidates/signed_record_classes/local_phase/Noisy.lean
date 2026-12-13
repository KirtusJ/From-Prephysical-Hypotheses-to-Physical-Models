import Mathlib

namespace NoisyStation

/-- Each pair in the interference term consists of one wrong-report
    amplitude and one correct-report amplitude. The diagonal part is at most two. -/
theorem pooled {ι : Type*} (I : Finset ι) (u v : ι → ℝ) (e C : ℝ)
    (bad : ∑ i ∈ I, u i ^ 2 ≤ 4 * e)
    (good : ∑ i ∈ I, v i ^ 2 ≤ 4 * (1 - e))
    (score : 4 * C ≤ 2 + ∑ i ∈ I, u i * v i) :
    C ≤ 1/2 + Real.sqrt (e * (1-e)) := by
  have h0 : 0 ≤ ∑ i ∈ I, u i ^ 2 := Finset.sum_nonneg fun _ _ => sq_nonneg _
  have h1 : 0 ≤ ∑ i ∈ I, v i ^ 2 := Finset.sum_nonneg fun _ _ => sq_nonneg _
  have he : 0 ≤ e := by linarith
  have hf : 0 ≤ 1 - e := by linarith
  have aux := (Finset.sum_mul_sq_le_sq_mul_sq I u v).trans
    (mul_le_mul bad good h1 (h0.trans bad))
  have sq := Real.sq_sqrt (mul_nonneg he hf)
  have pos := Real.sqrt_nonneg (e * (1 - e))
  have cross : ∑ i ∈ I, u i * v i ≤ 4 * Real.sqrt (e * (1 - e)) := by
    by_contra! h
    have strict := pow_lt_pow_left₀ h (by positivity) (by decide : 2 ≠ 0)
    nlinarith
  linarith

/-- Optimal negative interference with separate per-report budgets.
    x bounds the projected e component, b the partner f component. -/
theorem floorTerm (C x a b : ℝ) (ha : x ≤ a)
    (score : x^2 - x*b ≤ C) :
    (min a (b/2))^2 - (min a (b/2))*b ≤ C := by
  rcases le_total a (b/2) with h | h
  · rw [min_eq_left h]
    nlinarith [mul_nonneg (sub_nonneg.mpr ha) (show 0 ≤ b-a-x by linarith)]
  · rw [min_eq_right h]
    nlinarith [sq_nonneg (x-b/2)]

theorem echoBounds (C lo hi D : ℝ) (hD : 0 ≤ D) (hD' : D ≤ 1)
    (L : lo ≤ C) (U : C ≤ hi) :
    1 - 2*D*(1-D)*(1-lo) ≤ (1-D)^2 + D^2 + 2*D*(1-D)*C ∧
    (1-D)^2 + D^2 + 2*D*(1-D)*C ≤ 1 - 2*D*(1-D)*(1-hi) := by
  have p : 0 ≤ 2 * D * (1-D) := by
    have : 0 ≤ 1-D := by linarith
    positivity
  constructor
  · linarith [mul_le_mul_of_nonneg_left L p]
  · linarith [mul_le_mul_of_nonneg_left U p]

theorem exampleRates :
    let a : ℝ := 1 / Real.sqrt 50
    let b := 7*a
    let lo := ((min a (b/2))^2 - (min a (b/2))*b +
               (min b (a/2))^2 - (min b (a/2))*a)/2
    let hi := 1/2 + a*b
    (1/2 + lo/2 = 15/32) ∧ (1/2 + hi/2 = 41/50) ∧
       (2*(1/50:ℝ)*(1-1/50) = 49/1250) := by
  dsimp only
  have ha : 0 ≤ (1:ℝ) / Real.sqrt 50 := by positivity
  have hb : ((1:ℝ) / Real.sqrt 50)^2 = 1/50 := by
    rw [div_pow, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 50)]
    norm_num
  rw [min_eq_left (by linarith : 1 / Real.sqrt 50 ≤ 7*(1 / Real.sqrt 50)/2),
      min_eq_right (by linarith : 1 / Real.sqrt 50 / 2 ≤ 7*(1 / Real.sqrt 50))]
  refine ⟨?_, ?_, by norm_num⟩ <;> nlinarith

#print axioms pooled
#print axioms floorTerm
#print axioms echoBounds
#print axioms exampleRates

end NoisyStation
