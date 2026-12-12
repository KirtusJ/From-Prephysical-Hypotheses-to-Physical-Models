import Mathlib

/-!
Finite real two-port optimization behind manuscript Proposition 6.
The normalization is m1 = [[1,r],[r,1]], with 0 ≤ r ≤ 1 and ω_min = 1.
Feasibility is stated as positivity of both quadratic forms, not assumed
as the claimed objective bound. The spectral/operator normalization and
the perturbative identity relating D to response are separate obligations.
-/

namespace StaticResponse.TwoPort

noncomputable section

def quadratic (x y z u v : ℝ) : ℝ := x * u ^ 2 + 2 * z * u * v + y * v ^ 2

def PSD2 (x y z : ℝ) : Prop := ∀ u v : ℝ, 0 ≤ quadratic x y z u v

def feasible (r x y z : ℝ) : Prop :=
  PSD2 x y z ∧ PSD2 (1 - x) (1 - y) (r - z)

def objective (r x y z : ℝ) : ℝ := 4 * (x + y + 4 * r * z)

def sharpBound (r : ℝ) : ℝ :=
  if r ≤ 1 / 2 then 8 * (1 + 2 * r ^ 2) else 4 * (1 + 3 * r + 2 * r ^ 2)

def csBound (r : ℝ) : ℝ := 8 * (1 + 2 * r)

def reduction (r : ℝ) : ℝ := (csBound r - sharpBound r) / csBound r

theorem psd_symmetric {a b : ℝ} (hp : 0 ≤ a + b) (hm : 0 ≤ a - b) :
    PSD2 a a b := by
  intro u v
  have h₁ := mul_nonneg hp (sq_nonneg (u + v))
  have h₂ := mul_nonneg hm (sq_nonneg (u - v))
  dsimp [quadratic]
  nlinarith

theorem feasible_rayleigh_bounds {r x y z : ℝ} (h : feasible r x y z) :
    0 ≤ x + y + 2 * z ∧ x + y + 2 * z ≤ 2 * (1 + r) ∧
    0 ≤ x + y - 2 * z ∧ x + y - 2 * z ≤ 2 * (1 - r) := by
  obtain ⟨hN, hD⟩ := h
  have h₁ := hN 1 1
  have h₂ := hN 1 (-1)
  have h₃ := hD 1 1
  have h₄ := hD 1 (-1)
  norm_num [quadratic] at h₁ h₂ h₃ h₄
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem sharp_upper_bound {r x y z : ℝ} (hr : 0 ≤ r)
    (h : feasible r x y z) : objective r x y z ≤ sharpBound r := by
  obtain ⟨hp0, hp1, hm0, hm1⟩ := feasible_rayleigh_bounds h
  have hc : 0 ≤ 1 + 2 * r := by linarith
  have hp := mul_le_mul_of_nonneg_left hp1 hc
  by_cases hhalf : r ≤ 1 / 2
  · have hc₂ : 0 ≤ 1 - 2 * r := by linarith
    have hm := mul_le_mul_of_nonneg_left hm1 hc₂
    simp only [sharpBound, if_pos hhalf, objective]
    nlinarith
  · have hc₂ : 0 ≤ 2 * r - 1 := by linarith
    have hm := mul_nonneg hc₂ hm0
    simp only [sharpBound, if_neg hhalf, objective]
    nlinarith

theorem sharp_bound_closed_form {r : ℝ} (_h0 : 0 ≤ r) (h1 : r ≤ 1) :
    sharpBound r = 4 * (1 + 2 * r ^ 2 + 3 * r + max 0 (1 + 2 * r ^ 2 - 3 * r)) := by
  by_cases hh : r ≤ 1 / 2
  · have hp := mul_nonneg (show 0 ≤ 1 - r by linarith) (show 0 ≤ 1 - 2 * r by linarith)
    have hm : 0 ≤ 1 + 2 * r ^ 2 - 3 * r := by nlinarith
    rw [sharpBound, if_pos hh, max_eq_right hm]
    ring
  · have hp := mul_nonneg (show 0 ≤ 1 - r by linarith) (show 0 ≤ 2 * r - 1 by linarith)
    have hm : 1 + 2 * r ^ 2 - 3 * r ≤ 0 := by nlinarith
    rw [sharpBound, if_neg hh, max_eq_left hm]
    ring

theorem optimizer_exists {r : ℝ} (h0 : 0 ≤ r) (h1 : r ≤ 1) :
    ∃ x y z : ℝ, feasible r x y z ∧ objective r x y z = sharpBound r := by
  by_cases hh : r ≤ 1 / 2
  · refine ⟨1, 1, r, ?_, ?_⟩
    · constructor
      · apply psd_symmetric <;> linarith
      · intro u v
        norm_num [quadratic]
    · simp only [objective, sharpBound, if_pos hh]
      ring
  · refine ⟨(1 + r) / 2, (1 + r) / 2, (1 + r) / 2, ?_, ?_⟩
    · constructor
      · apply psd_symmetric <;> linarith
      · apply psd_symmetric <;> linarith
    · simp only [objective, sharpBound, if_neg hh]
      ring

theorem strict_improvement {r : ℝ} (h0 : 0 < r) (h1 : r < 1) :
    sharpBound r < csBound r := by
  by_cases hh : r ≤ 1 / 2
  · have hp := mul_pos h0 (show 0 < 1 - r by linarith)
    simp only [sharpBound, if_pos hh, csBound]
    nlinarith
  · have hp := mul_pos (show 0 < 1 - r by linarith) (show 0 < 1 + 2 * r by linarith)
    simp only [sharpBound, if_neg hh, csBound]
    nlinarith

theorem strict_improvement_iff {r : ℝ} (h0 : 0 ≤ r) (h1 : r ≤ 1) :
    sharpBound r < csBound r ↔ 0 < r ∧ r < 1 := by
  constructor
  · intro h
    constructor
    · by_contra hn
      have hr : r = 0 := le_antisymm (le_of_not_gt hn) h0
      subst r
      norm_num [sharpBound, csBound] at h
    · by_contra hn
      have hr : r = 1 := le_antisymm h1 (le_of_not_gt hn)
      subst r
      norm_num [sharpBound, csBound] at h
  · rintro ⟨hp, hq⟩
    exact strict_improvement hp hq

theorem endpoints : sharpBound 0 = csBound 0 ∧ sharpBound 1 = csBound 1 := by
  norm_num [sharpBound, csBound]

theorem half_correlation : sharpBound (1 / 2) = 12 ∧ csBound (1 / 2) = 16 := by
  norm_num [sharpBound, csBound]

theorem cs_positive {r : ℝ} (h : 0 ≤ r) : 0 < csBound r := by
  dsimp [csBound]
  linarith

theorem sqrt_factor_lower_bound {r : ℝ} (_h0 : 0 ≤ r) :
    (Real.sqrt 3 - 1) * csBound r ≤ sharpBound r := by
  have hs0 : 0 ≤ Real.sqrt 3 := Real.sqrt_nonneg 3
  have hs2 : (Real.sqrt 3) ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  by_cases hh : r ≤ 1 / 2
  · have hsq := sq_nonneg (2 * r + 1 - Real.sqrt 3)
    simp only [sharpBound, if_pos hh, csBound]
    nlinarith
  · have hs : Real.sqrt 3 < 7 / 4 := by nlinarith
    have hp : 0 ≤ 1 + 2 * r := by linarith
    have hq : 0 ≤ 3 + r - 2 * Real.sqrt 3 := by linarith
    have hm := mul_nonneg hp hq
    simp only [sharpBound, if_neg hh, csBound]
    nlinarith

theorem reduction_le_exact_max {r : ℝ} (h0 : 0 ≤ r) :
    reduction r ≤ 2 - Real.sqrt 3 := by
  have hc := cs_positive h0
  apply (div_le_iff₀ hc).2
  have hs := sqrt_factor_lower_bound h0
  nlinarith

def optimalCorrelation : ℝ := (Real.sqrt 3 - 1) / 2

theorem optimal_correlation_range : 0 < optimalCorrelation ∧ optimalCorrelation < 1 / 2 := by
  have hs0 := Real.sqrt_nonneg (3 : ℝ)
  have hs2 : (Real.sqrt 3) ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  dsimp [optimalCorrelation]
  constructor <;> nlinarith

theorem exact_maximum_attained : reduction optimalCorrelation = 2 - Real.sqrt 3 := by
  obtain ⟨h0, hh⟩ := optimal_correlation_range
  have hc : csBound optimalCorrelation ≠ 0 := ne_of_gt (cs_positive (le_of_lt h0))
  apply (div_eq_iff hc).2
  have hs2 : (Real.sqrt 3) ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  rw [sharpBound, if_pos (le_of_lt hh)]
  dsimp [csBound, optimalCorrelation]
  nlinarith

theorem exact_maximum_decimal_enclosure :
    (2679 : ℝ) / 10000 < 2 - Real.sqrt 3 ∧ 2 - Real.sqrt 3 < 268 / 1000 := by
  have hs0 := Real.sqrt_nonneg (3 : ℝ)
  have hs2 : (Real.sqrt 3) ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  constructor <;> nlinarith

/- The cone maximizer has a null direction when 1/2 < r < 1. A finite
positive-frequency moment matrix with full-rank m1 has no such null direction.
The next results expose this distinction rather than claiming exact spectral
attainment of the cone maximizer. -/

theorem strict_below_high_bound {r x y z : ℝ} (hr : 1 / 2 < r)
    (h : feasible r x y z) (hpositive : 0 < x + y - 2 * z) :
    objective r x y z < sharpBound r := by
  obtain ⟨_, hp1, _, _⟩ := feasible_rayleigh_bounds h
  have hp := mul_le_mul_of_nonneg_left hp1 (show 0 ≤ 1 + 2 * r by linarith)
  have hm := mul_pos (show 0 < 2 * r - 1 by linarith) hpositive
  simp only [objective, sharpBound, if_neg (not_le_of_gt hr)]
  nlinarith

def approxDiagonal (r t : ℝ) : ℝ := (1 + r + t * (1 - r)) / 2
def approxOffDiagonal (r t : ℝ) : ℝ := (1 + r - t * (1 - r)) / 2

theorem approximation_feasible {r t : ℝ} (h0 : 0 ≤ r) (h1 : r ≤ 1)
    (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    feasible r (approxDiagonal r t) (approxDiagonal r t) (approxOffDiagonal r t) := by
  have hp := mul_nonneg ht0 (show 0 ≤ 1 - r by linarith)
  have hq := mul_nonneg (show 0 ≤ 1 - t by linarith) (show 0 ≤ 1 - r by linarith)
  constructor <;> apply psd_symmetric <;> dsimp [approxDiagonal, approxOffDiagonal] <;> nlinarith

theorem approximation_positive_direction {r t : ℝ} (hr : r < 1) (ht : 0 < t) :
    0 < approxDiagonal r t + approxDiagonal r t - 2 * approxOffDiagonal r t := by
  have hp := mul_pos ht (show 0 < 1 - r by linarith)
  dsimp [approxDiagonal, approxOffDiagonal]
  nlinarith

theorem approximation_gap {r t : ℝ} (hr : 1 / 2 < r) :
    sharpBound r - objective r (approxDiagonal r t) (approxDiagonal r t)
      (approxOffDiagonal r t) = 4 * t * (1 - r) * (2 * r - 1) := by
  simp only [sharpBound, if_neg (not_le_of_gt hr), objective, approxDiagonal, approxOffDiagonal]
  ring

theorem approach_sharp_bound {r ε : ℝ} (hr0 : 1 / 2 < r) (hr1 : r < 1) (hε : 0 < ε) :
    ∃ t : ℝ, 0 < t ∧ t < 1 ∧
      feasible r (approxDiagonal r t) (approxDiagonal r t) (approxOffDiagonal r t) ∧
      0 < sharpBound r - objective r (approxDiagonal r t) (approxDiagonal r t)
        (approxOffDiagonal r t) ∧
      sharpBound r - objective r (approxDiagonal r t) (approxDiagonal r t)
        (approxOffDiagonal r t) < ε := by
  let C : ℝ := 4 * (1 - r) * (2 * r - 1)
  have hC : 0 < C := by
    dsimp [C]
    exact mul_pos (mul_pos (by norm_num) (by linarith)) (by linarith)
  let t := ε / (C + ε)
  have hd : 0 < C + ε := by positivity
  have ht0 : 0 < t := div_pos hε hd
  have ht1 : t < 1 := by
    dsimp [t]
    apply (div_lt_one hd).2
    linarith
  have hprod : C * t < ε := by
    dsimp [t]
    rw [← mul_div_assoc]
    apply (div_lt_iff₀ hd).2
    nlinarith [sq_pos_of_pos hε]
  refine ⟨t, ht0, ht1, approximation_feasible (by linarith) (le_of_lt hr1)
    (le_of_lt ht0) (le_of_lt ht1), ?_, ?_⟩
  · rw [approximation_gap hr0]
    have := mul_pos hC ht0
    dsimp [C] at this
    nlinarith
  · rw [approximation_gap hr0]
    dsimp [C] at hprod
    nlinarith

#print axioms sharp_upper_bound
#print axioms sharp_bound_closed_form
#print axioms optimizer_exists
#print axioms strict_improvement_iff
#print axioms exact_maximum_attained
#print axioms reduction_le_exact_max
#print axioms exact_maximum_decimal_enclosure
#print axioms strict_below_high_bound
#print axioms approximation_feasible
#print axioms approximation_gap
#print axioms approach_sharp_bound

end
end StaticResponse.TwoPort
