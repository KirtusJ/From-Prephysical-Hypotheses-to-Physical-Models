import Mathlib

/-!
Finite spectral-sum layer of the static-response audit.
`weight i` denotes a nonnegative squared ground-to-excited port amplitude;
`gap i` is a positive excitation gap. These are exact real numbers.
The connection of these finite sums to derivatives of an eigenvalue is
an analytic/operator obligation, not an assumption hidden inside this file.
-/

open scoped BigOperators

noncomputable section

namespace StaticResponse

variable {ι : Type*}

def moment (s : Finset ι) (weight gap : ι → ℝ) (k : ℕ) : ℝ :=
  ∑ i ∈ s, weight i / gap i ^ k

theorem moment_nonneg (s : Finset ι) (weight gap : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i) (k : ℕ) :
    0 ≤ moment s weight gap k := by
  exact Finset.sum_nonneg fun i hi => div_nonneg (hw i hi) (le_of_lt (pow_pos (hg i hi) k))

theorem moment_pos (s : Finset ι) (weight gap : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i)
    (ha : ∃ i ∈ s, 0 < weight i) (k : ℕ) :
    0 < moment s weight gap k := by
  apply Finset.sum_pos' (fun i hi => div_nonneg (hw i hi) (le_of_lt (pow_pos (hg i hi) k)))
  obtain ⟨i, hi, hwi⟩ := ha
  exact ⟨i, hi, div_pos hwi (pow_pos (hg i hi) k)⟩

theorem floor_term_identity (w g f : ℝ) (hg : g ≠ 0) :
    w / g - f * (w / g ^ 2) = w * (g - f) / g ^ 2 := by
  field_simp
  ring

theorem floor_term_nonneg (w g f : ℝ) (hw : 0 ≤ w) (hg : 0 < g)
    (hcert : 0 < w → f ≤ g) :
    0 ≤ w / g - f * (w / g ^ 2) := by
  rw [floor_term_identity w g f (ne_of_gt hg)]
  by_cases hz : w = 0
  · simp [hz]
  · have hp : 0 < w := lt_of_le_of_ne hw (Ne.symm hz)
    exact div_nonneg (mul_nonneg hw (sub_nonneg.mpr (hcert hp))) (sq_nonneg g)

theorem floor_defect_identity (s : Finset ι) (weight gap : ι → ℝ) (f : ℝ) :
    moment s weight gap 1 - f * moment s weight gap 2 =
      ∑ i ∈ s, (weight i / gap i - f * (weight i / gap i ^ 2)) := by
  simp only [moment, pow_one, Finset.sum_sub_distrib, Finset.mul_sum]

/-- A certified lower frequency bound applies to every positive-weight mode. -/
theorem certified_floor_moment_bound (s : Finset ι) (weight gap : ι → ℝ) (f : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i)
    (hcert : ∀ i ∈ s, 0 < weight i → f ≤ gap i) :
    f * moment s weight gap 2 ≤ moment s weight gap 1 := by
  apply sub_nonneg.mp
  rw [floor_defect_identity]
  exact Finset.sum_nonneg fun i hi =>
    floor_term_nonneg (weight i) (gap i) f (hw i hi) (hg i hi) (hcert i hi)

/-- Exact saturation of the moment floor requires every active line at that floor. -/
theorem certified_floor_equality_iff (s : Finset ι) (weight gap : ι → ℝ) (f : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i)
    (hcert : ∀ i ∈ s, 0 < weight i → f ≤ gap i) :
    f * moment s weight gap 2 = moment s weight gap 1 ↔
      ∀ i ∈ s, 0 < weight i → gap i = f := by
  have hn : ∀ i ∈ s, 0 ≤ weight i / gap i - f * (weight i / gap i ^ 2) :=
    fun i hi => floor_term_nonneg (weight i) (gap i) f (hw i hi) (hg i hi) (hcert i hi)
  constructor
  · intro h i hi hwi
    have hz : ∑ j ∈ s, (weight j / gap j - f * (weight j / gap j ^ 2)) = 0 := by
      rw [← floor_defect_identity, ← h, sub_self]
    have ht := (Finset.sum_eq_zero_iff_of_nonneg hn).mp hz i hi
    rw [floor_term_identity _ _ _ (ne_of_gt (hg i hi))] at ht
    have hp : weight i * (gap i - f) = 0 := (div_eq_zero_iff).mp ht |>.resolve_right (pow_ne_zero _ (ne_of_gt (hg i hi)))
    exact sub_eq_zero.mp ((mul_eq_zero.mp hp).resolve_left (ne_of_gt hwi))
  · intro h
    symm
    apply sub_eq_zero.mp
    rw [floor_defect_identity]
    apply Finset.sum_eq_zero
    intro i hi
    by_cases hz : weight i = 0
    · simp [hz]
    · have hp : 0 < weight i := lt_of_le_of_ne (hw i hi) (Ne.symm hz)
      rw [floor_term_identity _ _ _ (ne_of_gt (hg i hi)), h i hi hp]
      simp

/-- Finite moment log-convexity is proved from the actual spectral sums. -/
theorem moment_log_convex (s : Finset ι) (weight gap : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i) :
    (moment s weight gap 2) ^ 2 ≤
      moment s weight gap 1 * moment s weight gap 3 := by
  apply Finset.sum_sq_le_sum_mul_sum_of_sq_eq_mul s
    (fun i hi => div_nonneg (hw i hi) (le_of_lt (pow_pos (hg i hi) 1)))
    (fun i hi => div_nonneg (hw i hi) (le_of_lt (pow_pos (hg i hi) 3)))
  intro i hi
  field_simp
  ring

def resolventWeight (s : Finset ι) (gap : ι → ℝ) (amplitude : ι → ℂ) : ℝ :=
  ∑ i ∈ s, Complex.normSq (amplitude i) / gap i

theorem resolventWeight_nonneg (s : Finset ι) (gap : ι → ℝ) (amplitude : ι → ℂ)
    (hg : ∀ i ∈ s, 0 < gap i) :
    0 ≤ resolventWeight s gap amplitude := by
  exact Finset.sum_nonneg fun i hi =>
    div_nonneg (Complex.normSq_nonneg _) (hg i hi).le

/-- A positive resolvent norm vanishes precisely when all net amplitudes vanish. -/
theorem resolventWeight_eq_zero_iff (s : Finset ι) (gap : ι → ℝ) (amplitude : ι → ℂ)
    (hg : ∀ i ∈ s, 0 < gap i) :
    resolventWeight s gap amplitude = 0 ↔ ∀ i ∈ s, amplitude i = 0 := by
  unfold resolventWeight
  rw [Finset.sum_eq_zero_iff_of_nonneg (fun i hi =>
    div_nonneg (Complex.normSq_nonneg _) (hg i hi).le)]
  constructor
  · intro h i hi
    have hn : Complex.normSq (amplitude i) = 0 :=
      (div_eq_zero_iff.mp (h i hi)).resolve_right (ne_of_gt (hg i hi))
    exact Complex.normSq_eq_zero.mp hn
  · intro h i hi
    simp [h i hi]

def netTwoStep (s : Finset ι) (gap : ι → ℝ)
    (port : ι → ℂ) (excited : ι → ι → ℂ) (i : ι) : ℂ :=
  ∑ j ∈ s, excited i j * port j / (gap j : ℂ)

/-- This is a cancellation criterion for sums, not a zero-entry criterion. -/
theorem twoStepWeight_eq_zero_iff (s : Finset ι) (gap : ι → ℝ)
    (port : ι → ℂ) (excited : ι → ι → ℂ)
    (hg : ∀ i ∈ s, 0 < gap i) :
    resolventWeight s gap (netTwoStep s gap port excited) = 0 ↔
      ∀ i ∈ s, (∑ j ∈ s, excited i j * port j / (gap j : ℂ)) = 0 := by
  exact resolventWeight_eq_zero_iff s gap (netTwoStep s gap port excited) hg

def curvatureRatio (s : Finset ι) (weight gap : ι → ℝ) (W : ℝ) : ℝ :=
  -1 + W / (moment s weight gap 1 * moment s weight gap 2)

def floorRatio (s : Finset ι) (weight gap : ι → ℝ) (f W : ℝ) : ℝ :=
  (f * moment s weight gap 2 / moment s weight gap 1) * curvatureRatio s weight gap W

theorem curvatureRatio_lower_bound (s : Finset ι) (weight gap : ι → ℝ) (W : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i)
    (ha : ∃ i ∈ s, 0 < weight i) (hW : 0 ≤ W) :
    -1 ≤ curvatureRatio s weight gap W := by
  have hp := mul_pos (moment_pos s weight gap hw hg ha 1)
    (moment_pos s weight gap hw hg ha 2)
  exact le_add_of_nonneg_right (div_nonneg hW hp.le)

theorem curvatureRatio_eq_neg_one_iff (s : Finset ι) (weight gap : ι → ℝ) (W : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i)
    (ha : ∃ i ∈ s, 0 < weight i) :
    curvatureRatio s weight gap W = -1 ↔ W = 0 := by
  have hp := mul_pos (moment_pos s weight gap hw hg ha 1)
    (moment_pos s weight gap hw hg ha 2)
  unfold curvatureRatio
  constructor
  · intro h
    have hz : W / (moment s weight gap 1 * moment s weight gap 2) = 0 := by linarith
    exact (div_eq_zero_iff.mp hz).resolve_right (ne_of_gt hp)
  · intro h
    simp [h]

theorem floorRatio_defect (s : Finset ι) (weight gap : ι → ℝ) (f W : ℝ)
    (h1 : moment s weight gap 1 ≠ 0) (h2 : moment s weight gap 2 ≠ 0) :
    floorRatio s weight gap f W + 1 =
      (moment s weight gap 1 - f * moment s weight gap 2) / moment s weight gap 1 +
      f * W / (moment s weight gap 1) ^ 2 := by
  unfold floorRatio curvatureRatio
  field_simp
  ring

theorem floorRatio_lower_bound (s : Finset ι) (weight gap : ι → ℝ) (f W : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i)
    (ha : ∃ i ∈ s, 0 < weight i) (hf : 0 < f) (hW : 0 ≤ W)
    (hcert : ∀ i ∈ s, 0 < weight i → f ≤ gap i) :
    -1 ≤ floorRatio s weight gap f W := by
  have h1 := moment_pos s weight gap hw hg ha 1
  have h2 := moment_pos s weight gap hw hg ha 2
  have hd := certified_floor_moment_bound s weight gap f hw hg hcert
  have hid := floorRatio_defect s weight gap f W (ne_of_gt h1) (ne_of_gt h2)
  have hn1 := div_nonneg (sub_nonneg.mpr hd) h1.le
  have hn2 := div_nonneg (mul_nonneg hf.le hW) (sq_nonneg (moment s weight gap 1))
  linarith

/-- Saturation requires zero two-step weight and monochromatic active support. -/
theorem floorRatio_eq_neg_one_iff (s : Finset ι) (weight gap : ι → ℝ) (f W : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i)
    (ha : ∃ i ∈ s, 0 < weight i) (hf : 0 < f) (hW : 0 ≤ W)
    (hcert : ∀ i ∈ s, 0 < weight i → f ≤ gap i) :
    floorRatio s weight gap f W = -1 ↔
      W = 0 ∧ ∀ i ∈ s, 0 < weight i → gap i = f := by
  have h1 := moment_pos s weight gap hw hg ha 1
  have h2 := moment_pos s weight gap hw hg ha 2
  have hd := certified_floor_moment_bound s weight gap f hw hg hcert
  have hid := floorRatio_defect s weight gap f W (ne_of_gt h1) (ne_of_gt h2)
  have hn1 := div_nonneg (sub_nonneg.mpr hd) h1.le
  have hn2 := div_nonneg (mul_nonneg hf.le hW) (sq_nonneg (moment s weight gap 1))
  constructor
  · intro h
    have hz1 : (moment s weight gap 1 - f * moment s weight gap 2) /
        moment s weight gap 1 = 0 := by linarith
    have hz2 : f * W / (moment s weight gap 1) ^ 2 = 0 := by linarith
    have heq : f * moment s weight gap 2 = moment s weight gap 1 := by
      have hz := (div_eq_zero_iff.mp hz1).resolve_right (ne_of_gt h1)
      linarith
    have hW0 : W = 0 := by
      have hz := (div_eq_zero_iff.mp hz2).resolve_right (pow_ne_zero _ (ne_of_gt h1))
      exact (mul_eq_zero.mp hz).resolve_left (ne_of_gt hf)
    exact ⟨hW0, (certified_floor_equality_iff s weight gap f hw hg hcert).mp heq⟩
  · rintro ⟨hW0, hm⟩
    have heq := (certified_floor_equality_iff s weight gap f hw hg hcert).mpr hm
    rw [hW0, heq] at hid
    simp only [sub_self, zero_div, mul_zero, add_zero] at hid
    rw [hW0]
    linarith

/-- Expansion of the finite weighted variance of inverse gaps. -/
theorem inverse_gap_variance_identity (s : Finset ι) (weight gap : ι → ℝ) (c : ℝ)
    (hg : ∀ i ∈ s, 0 < gap i) :
    (∑ i ∈ s, (weight i / gap i) * (1 / gap i - c) ^ 2) =
      moment s weight gap 3 - (2 * c) * moment s weight gap 2 +
        c ^ 2 * moment s weight gap 1 := by
  calc
    _ = ∑ i ∈ s, (weight i / gap i ^ 3 - (2 * c) * (weight i / gap i ^ 2) +
        c ^ 2 * (weight i / gap i)) := by
      apply Finset.sum_congr rfl
      intro i hi
      have hn : gap i ≠ 0 := ne_of_gt (hg i hi)
      field_simp
      ring
    _ = _ := by
      simp only [moment, pow_one, Finset.sum_add_distrib, Finset.sum_sub_distrib,
        Finset.mul_sum]

/-- The log-convexity defect is a positive multiple of an actual sum of squares. -/
theorem moment_variance_defect (s : Finset ι) (weight gap : ι → ℝ)
    (hg : ∀ i ∈ s, 0 < gap i) (h1 : moment s weight gap 1 ≠ 0) :
    moment s weight gap 1 *
      (∑ i ∈ s, (weight i / gap i) *
        (1 / gap i - moment s weight gap 2 / moment s weight gap 1) ^ 2) =
      moment s weight gap 1 * moment s weight gap 3 - (moment s weight gap 2) ^ 2 := by
  rw [inverse_gap_variance_identity s weight gap _ hg]
  field_simp
  ring

theorem moment_of_monochromatic_support (s : Finset ι) (weight gap : ι → ℝ)
    (g : ℝ) (hw : ∀ i ∈ s, 0 ≤ weight i)
    (hmono : ∀ i ∈ s, 0 < weight i → gap i = g) (k : ℕ) :
    moment s weight gap k = (∑ i ∈ s, weight i) / g ^ k := by
  rw [Finset.sum_div]
  apply Finset.sum_congr rfl
  intro i hi
  by_cases hz : weight i = 0
  · simp [hz]
  · rw [hmono i hi (lt_of_le_of_ne (hw i hi) (Ne.symm hz))]

/-- Equality in log-convexity is exactly monochromatic positive-weight support. -/
theorem moment_log_convex_equality_iff (s : Finset ι) (weight gap : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i)
    (ha : ∃ i ∈ s, 0 < weight i) :
    (moment s weight gap 2) ^ 2 = moment s weight gap 1 * moment s weight gap 3 ↔
      ∃ g : ℝ, 0 < g ∧ ∀ i ∈ s, 0 < weight i → gap i = g := by
  have h1 := moment_pos s weight gap hw hg ha 1
  constructor
  · intro heq
    have hd := moment_variance_defect s weight gap hg (ne_of_gt h1)
    have hz : (∑ i ∈ s, (weight i / gap i) *
        (1 / gap i - moment s weight gap 2 / moment s weight gap 1) ^ 2) = 0 := by
      rw [← heq, sub_self] at hd
      exact (mul_eq_zero.mp hd).resolve_left (ne_of_gt h1)
    have ht := (Finset.sum_eq_zero_iff_of_nonneg
      (fun i hi => mul_nonneg (div_nonneg (hw i hi) (hg i hi).le) (sq_nonneg _))).mp hz
    have hinv : ∀ i ∈ s, 0 < weight i →
        1 / gap i = moment s weight gap 2 / moment s weight gap 1 := by
      intro i hi hwi
      have hp : weight i / gap i ≠ 0 := ne_of_gt (div_pos hwi (hg i hi))
      have hs := (mul_eq_zero.mp (ht i hi)).resolve_left hp
      exact sub_eq_zero.mp (sq_eq_zero_iff.mp hs)
    obtain ⟨i₀, hi₀, hw₀⟩ := ha
    refine ⟨gap i₀, hg i₀ hi₀, ?_⟩
    intro i hi hwi
    have he : 1 / gap i = 1 / gap i₀ := (hinv i hi hwi).trans (hinv i₀ hi₀ hw₀).symm
    simpa only [one_div, inv_inj] using he
  · rintro ⟨g, hgpos, hm⟩
    rw [moment_of_monochromatic_support s weight gap g hw hm 1,
      moment_of_monochromatic_support s weight gap g hw hm 2,
      moment_of_monochromatic_support s weight gap g hw hm 3]
    have hn : g ≠ 0 := ne_of_gt hgpos
    field_simp
    ring

/-- The algebraic functional appearing in the manuscript's zero-W₂ formula.
Identification with eigenvalue sixth derivatives is an additional analytic bridge. -/
def zeroWeightKurtosis (s : Finset ι) (weight gap : ι → ℝ) : ℝ :=
  (5 / 2 : ℝ) * (1 +
    moment s weight gap 1 * moment s weight gap 3 / (moment s weight gap 2) ^ 2)

theorem zeroWeightKurtosis_lower_bound (s : Finset ι) (weight gap : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i)
    (ha : ∃ i ∈ s, 0 < weight i) :
    5 ≤ zeroWeightKurtosis s weight gap := by
  have h2 := moment_pos s weight gap hw hg ha 2
  have hc := moment_log_convex s weight gap hw hg
  have hr : 1 ≤ moment s weight gap 1 * moment s weight gap 3 /
      (moment s weight gap 2) ^ 2 := by
    apply (le_div_iff₀ (sq_pos_of_pos h2)).mpr
    simpa only [one_mul] using hc
  unfold zeroWeightKurtosis
  linarith

theorem zeroWeightKurtosis_eq_five_iff (s : Finset ι) (weight gap : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i)
    (ha : ∃ i ∈ s, 0 < weight i) :
    zeroWeightKurtosis s weight gap = 5 ↔
      ∃ g : ℝ, 0 < g ∧ ∀ i ∈ s, 0 < weight i → gap i = g := by
  rw [← moment_log_convex_equality_iff s weight gap hw hg ha]
  have h2 := moment_pos s weight gap hw hg ha 2
  unfold zeroWeightKurtosis
  constructor
  · intro h
    have hr : moment s weight gap 1 * moment s weight gap 3 /
        (moment s weight gap 2) ^ 2 = 1 := by linarith
    have he := (div_eq_one_iff_eq (pow_ne_zero _ (ne_of_gt h2))).mp hr
    exact he.symm
  · intro h
    rw [← h, div_self (pow_ne_zero _ (ne_of_gt h2))]
    norm_num

/-- The curvature functional with W₂ constructed from the port and excited block. -/
def spectralCurvatureRatio (s : Finset ι) (gap : ι → ℝ)
    (port : ι → ℂ) (excited : ι → ι → ℂ) : ℝ :=
  curvatureRatio s (fun i => Complex.normSq (port i)) gap
    (resolventWeight s gap (netTwoStep s gap port excited))

def certifiedSpectralFloorRatio (s : Finset ι) (gap : ι → ℝ)
    (port : ι → ℂ) (excited : ι → ι → ℂ) (f : ℝ) : ℝ :=
  floorRatio s (fun i => Complex.normSq (port i)) gap f
    (resolventWeight s gap (netTwoStep s gap port excited))

/-- Here positivity of W₂ is proved from complex spectral coefficients. -/
theorem spectralCurvatureRatio_lower_bound (s : Finset ι) (gap : ι → ℝ)
    (port : ι → ℂ) (excited : ι → ι → ℂ)
    (hg : ∀ i ∈ s, 0 < gap i) (ha : ∃ i ∈ s, port i ≠ 0) :
    -1 ≤ spectralCurvatureRatio s gap port excited := by
  apply curvatureRatio_lower_bound s (fun i => Complex.normSq (port i)) gap _
    (fun i _ => Complex.normSq_nonneg (port i)) hg
  · simpa only [Complex.normSq_pos] using ha
  · exact resolventWeight_nonneg s gap _ hg

theorem spectralCurvatureRatio_eq_neg_one_iff (s : Finset ι) (gap : ι → ℝ)
    (port : ι → ℂ) (excited : ι → ι → ℂ)
    (hg : ∀ i ∈ s, 0 < gap i) (ha : ∃ i ∈ s, port i ≠ 0) :
    spectralCurvatureRatio s gap port excited = -1 ↔
      ∀ i ∈ s, (∑ j ∈ s, excited i j * port j / (gap j : ℂ)) = 0 := by
  have hw := fun (i : ι) (_ : i ∈ s) => Complex.normSq_nonneg (port i)
  have hp : ∃ i ∈ s, 0 < Complex.normSq (port i) := by
    simpa only [Complex.normSq_pos] using ha
  unfold spectralCurvatureRatio
  rw [curvatureRatio_eq_neg_one_iff s _ gap _ hw hg hp,
    twoStepWeight_eq_zero_iff s gap port excited hg]

theorem certifiedSpectralFloorRatio_lower_bound (s : Finset ι) (gap : ι → ℝ)
    (port : ι → ℂ) (excited : ι → ι → ℂ) (f : ℝ)
    (hg : ∀ i ∈ s, 0 < gap i) (ha : ∃ i ∈ s, port i ≠ 0) (hf : 0 < f)
    (hcert : ∀ i ∈ s, port i ≠ 0 → f ≤ gap i) :
    -1 ≤ certifiedSpectralFloorRatio s gap port excited f := by
  apply floorRatio_lower_bound s (fun i => Complex.normSq (port i)) gap f _
    (fun i _ => Complex.normSq_nonneg (port i)) hg
  · simpa only [Complex.normSq_pos] using ha
  · exact hf
  · exact resolventWeight_nonneg s gap _ hg
  · simpa only [Complex.normSq_pos] using hcert

theorem certifiedSpectralFloorRatio_eq_neg_one_iff (s : Finset ι) (gap : ι → ℝ)
    (port : ι → ℂ) (excited : ι → ι → ℂ) (f : ℝ)
    (hg : ∀ i ∈ s, 0 < gap i) (ha : ∃ i ∈ s, port i ≠ 0) (hf : 0 < f)
    (hcert : ∀ i ∈ s, port i ≠ 0 → f ≤ gap i) :
    certifiedSpectralFloorRatio s gap port excited f = -1 ↔
      (∀ i ∈ s, (∑ j ∈ s, excited i j * port j / (gap j : ℂ)) = 0) ∧
      (∀ i ∈ s, port i ≠ 0 → gap i = f) := by
  have hw := fun (i : ι) (_ : i ∈ s) => Complex.normSq_nonneg (port i)
  have hp : ∃ i ∈ s, 0 < Complex.normSq (port i) := by
    simpa only [Complex.normSq_pos] using ha
  have hc : ∀ i ∈ s, 0 < Complex.normSq (port i) → f ≤ gap i := by
    simpa only [Complex.normSq_pos] using hcert
  unfold certifiedSpectralFloorRatio
  rw [floorRatio_eq_neg_one_iff s _ gap f _ hw hg hp hf
    (resolventWeight_nonneg s gap _ hg) hc,
    twoStepWeight_eq_zero_iff s gap port excited hg]
  simp only [Complex.normSq_pos]

/-! Exact finite witnesses. The excited block is real symmetric and every entry
is nonzero; its two net ground→excited→excited sums nevertheless cancel. -/

def cancellationGap : Fin 2 → ℝ := ![1, 2]
def cancellationPort : Fin 2 → ℂ := ![1, 1]
def cancellationBlock : Fin 2 → Fin 2 → ℂ := ![![1, -2], ![-2, 4]]

theorem cancellationBlock_hermitian (i j : Fin 2) :
    star (cancellationBlock i j) = cancellationBlock j i := by
  fin_cases i <;> fin_cases j <;> norm_num [cancellationBlock]

theorem cancellationBlock_every_entry_nonzero (i j : Fin 2) :
    cancellationBlock i j ≠ 0 := by
  fin_cases i <;> fin_cases j <;> norm_num [cancellationBlock]

theorem cancellation_netTwoStep_zero (i : Fin 2) :
    netTwoStep Finset.univ cancellationGap cancellationPort cancellationBlock i = 0 := by
  fin_cases i <;> norm_num [netTwoStep, cancellationGap, cancellationPort,
    cancellationBlock, Fin.sum_univ_two]

theorem cancellation_resolventWeight_zero :
    resolventWeight Finset.univ cancellationGap
      (netTwoStep Finset.univ cancellationGap cancellationPort cancellationBlock) = 0 := by
  simp [resolventWeight, cancellation_netTwoStep_zero]

theorem cancellation_curvature_saturates :
    spectralCurvatureRatio Finset.univ cancellationGap cancellationPort cancellationBlock = -1 := by
  simp [spectralCurvatureRatio, curvatureRatio, cancellation_resolventWeight_zero]

theorem cancellation_kurtosis_exact :
    zeroWeightKurtosis Finset.univ (fun i => Complex.normSq (cancellationPort i))
      cancellationGap = 26 / 5 := by
  norm_num [zeroWeightKurtosis, moment, cancellationPort, cancellationGap,
    Fin.sum_univ_two, Complex.normSq_apply]

theorem cancellation_kurtosis_strict :
    5 < zeroWeightKurtosis Finset.univ (fun i => Complex.normSq (cancellationPort i))
      cancellationGap := by
  rw [cancellation_kurtosis_exact]
  norm_num

/-- Choosing a frequency above a weak but active line destroys the floor bound. -/
def falseFloorWeight : Fin 2 → ℝ := ![1 / 10000, 1]
def falseFloorGap : Fin 2 → ℝ := ![1 / 100, 1]

theorem uncertified_floor_value :
    floorRatio Finset.univ falseFloorWeight falseFloorGap 1 0 = -200 / 101 := by
  norm_num [floorRatio, curvatureRatio, moment, falseFloorWeight, falseFloorGap,
    Fin.sum_univ_two]

theorem uncertified_floor_violates_bound :
    floorRatio Finset.univ falseFloorWeight falseFloorGap 1 0 < -1 := by
  rw [uncertified_floor_value]
  norm_num

theorem falseFloor_not_certified :
    ¬ (∀ i ∈ (Finset.univ : Finset (Fin 2)), 0 < falseFloorWeight i → 1 ≤ falseFloorGap i) := by
  intro h
  have hz := h 0 (Finset.mem_univ _) (by norm_num [falseFloorWeight])
  norm_num [falseFloorGap] at hz

/-- On the nonpositive-curvature branch, lowering a certified floor raises the ratio. -/
theorem floorRatio_antitone_of_curvature_nonpos (s : Finset ι) (weight gap : ι → ℝ)
    (f₁ f₂ W : ℝ) (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i)
    (hfloor : f₁ ≤ f₂) (hS : curvatureRatio s weight gap W ≤ 0) :
    floorRatio s weight gap f₂ W ≤ floorRatio s weight gap f₁ W := by
  have hratio : 0 ≤ moment s weight gap 2 / moment s weight gap 1 :=
    div_nonneg (moment_nonneg s weight gap hw hg 2) (moment_nonneg s weight gap hw hg 1)
  have hcoef := mul_le_mul_of_nonneg_right hfloor hratio
  have hr := mul_le_mul_of_nonpos_right hcoef hS
  simpa only [floorRatio, mul_div_assoc] using hr

/-- On the nonnegative-curvature branch, lowering the floor lowers the ratio. -/
theorem floorRatio_monotone_of_curvature_nonneg (s : Finset ι) (weight gap : ι → ℝ)
    (f₁ f₂ W : ℝ) (hw : ∀ i ∈ s, 0 ≤ weight i) (hg : ∀ i ∈ s, 0 < gap i)
    (hfloor : f₁ ≤ f₂) (hS : 0 ≤ curvatureRatio s weight gap W) :
    floorRatio s weight gap f₁ W ≤ floorRatio s weight gap f₂ W := by
  have hratio : 0 ≤ moment s weight gap 2 / moment s weight gap 1 :=
    div_nonneg (moment_nonneg s weight gap hw hg 2) (moment_nonneg s weight gap hw hg 1)
  have hcoef := mul_le_mul_of_nonneg_right hfloor hratio
  have hr := mul_le_mul_of_nonneg_right hcoef hS
  simpa only [floorRatio, mul_div_assoc] using hr

/-- Both floors 1/2 and 1 are valid for this unit-gap example, yet the order reverses. -/
theorem positive_curvature_floor_order_counterexample :
    floorRatio (Finset.univ : Finset (Fin 1)) (fun _ => 1) (fun _ => 1) (1 / 2) 4 = 3 / 2 ∧
    floorRatio (Finset.univ : Finset (Fin 1)) (fun _ => 1) (fun _ => 1) 1 4 = 3 := by
  norm_num [floorRatio, curvatureRatio, moment]

end StaticResponse

#print axioms StaticResponse.moment_nonneg
#print axioms StaticResponse.moment_pos
#print axioms StaticResponse.floor_term_identity
#print axioms StaticResponse.floor_term_nonneg
#print axioms StaticResponse.floor_defect_identity
#print axioms StaticResponse.certified_floor_moment_bound
#print axioms StaticResponse.certified_floor_equality_iff
#print axioms StaticResponse.moment_log_convex
#print axioms StaticResponse.resolventWeight_nonneg
#print axioms StaticResponse.resolventWeight_eq_zero_iff
#print axioms StaticResponse.twoStepWeight_eq_zero_iff
#print axioms StaticResponse.curvatureRatio_lower_bound
#print axioms StaticResponse.curvatureRatio_eq_neg_one_iff
#print axioms StaticResponse.floorRatio_defect
#print axioms StaticResponse.floorRatio_lower_bound
#print axioms StaticResponse.floorRatio_eq_neg_one_iff
#print axioms StaticResponse.inverse_gap_variance_identity
#print axioms StaticResponse.moment_variance_defect
#print axioms StaticResponse.moment_of_monochromatic_support
#print axioms StaticResponse.moment_log_convex_equality_iff
#print axioms StaticResponse.zeroWeightKurtosis_lower_bound
#print axioms StaticResponse.zeroWeightKurtosis_eq_five_iff
#print axioms StaticResponse.spectralCurvatureRatio_lower_bound
#print axioms StaticResponse.spectralCurvatureRatio_eq_neg_one_iff
#print axioms StaticResponse.certifiedSpectralFloorRatio_lower_bound
#print axioms StaticResponse.certifiedSpectralFloorRatio_eq_neg_one_iff
#print axioms StaticResponse.cancellationBlock_hermitian
#print axioms StaticResponse.cancellationBlock_every_entry_nonzero
#print axioms StaticResponse.cancellation_netTwoStep_zero
#print axioms StaticResponse.cancellation_resolventWeight_zero
#print axioms StaticResponse.cancellation_curvature_saturates
#print axioms StaticResponse.cancellation_kurtosis_exact
#print axioms StaticResponse.cancellation_kurtosis_strict
#print axioms StaticResponse.uncertified_floor_value
#print axioms StaticResponse.uncertified_floor_violates_bound
#print axioms StaticResponse.falseFloor_not_certified
#print axioms StaticResponse.floorRatio_antitone_of_curvature_nonpos
#print axioms StaticResponse.floorRatio_monotone_of_curvature_nonneg
#print axioms StaticResponse.positive_curvature_floor_order_counterexample
