import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OccupiedVertex.ParityWeights

/-- Uniform stability of a binary weight. An exact complement and an error of
at most ε in equal splitting force the same error bound at every real weight. -/
theorem equal_split_stability (f : ℝ → ℝ) (ε : ℝ)
    (range01 : ∀ x ∈ Set.Icc (0 : ℝ) 1, f x ∈ Set.Icc (0 : ℝ) 1)
    (complement : ∀ x ∈ Set.Icc (0 : ℝ) 1, f (1 - x) = 1 - f x)
    (split : ∀ y : ℝ, 0 ≤ y → y ≤ 1 / 2 → |f (2*y) - 2*f y| ≤ ε)
    (x : ℝ) (hx : x ∈ Set.Icc (0 : ℝ) 1) : |f x - x| ≤ ε := by
  let errors := (fun z : ℝ => |f z - z|) '' Set.Icc (0 : ℝ) 1
  have bounded : BddAbove errors := by
    refine ⟨1, ?_⟩
    rintro _ ⟨z, hz, rfl⟩
    obtain ⟨h₀, h₁⟩ := range01 z hz
    exact abs_le.mpr ⟨by linarith [hz.2], by linarith [hz.1]⟩
  have error_le_sup (z : ℝ) (hz : z ∈ Set.Icc (0 : ℝ) 1) :
      |f z - z| ≤ sSup errors :=
    le_csSup bounded ⟨z, hz, rfl⟩
  have lower_half (y : ℝ) (hy : 0 ≤ y) (half : y ≤ 1 / 2) :
      2 * |f y - y| ≤ sSup errors + ε := by
    have twice : 2*y ∈ Set.Icc (0 : ℝ) 1 := ⟨by linarith, by linarith⟩
    calc
      2 * |f y - y| = |2 * (f y - y)| := by rw [abs_mul, abs_of_nonneg (by norm_num : (0:ℝ) ≤ 2)]
      _ = |(f (2*y) - 2*y) + (2*f y - f (2*y))| := by
        congr 1
        ring
      _ ≤ |f (2*y) - 2*y| + |2*f y - f (2*y)| := abs_add_le _ _
      _ ≤ sSup errors + ε := by
        rw [abs_sub_comm (2*f y)]
        exact add_le_add (error_le_sup _ twice) (split y hy half)
  have nonempty : errors.Nonempty := ⟨|f 0 - 0|, 0, ⟨le_rfl, zero_le_one⟩, rfl⟩
  have upper : sSup errors ≤ (sSup errors + ε) / 2 := by
    apply csSup_le nonempty
    rintro _ ⟨z, hz, rfl⟩
    by_cases half : z ≤ 1 / 2
    · linarith [lower_half z hz.1 half]
    · have reflect := lower_half (1-z) (sub_nonneg.mpr hz.2) (by linarith)
      rw [complement z hz] at reflect
      have neg_error : 1 - f z - (1-z) = -(f z - z) := by ring
      rw [neg_error, abs_neg] at reflect
      linarith
  exact (error_le_sup x hx).trans (by linarith)

/-- Positive normalized restricted additivity determines the continuum weight.
All assumptions on f refer only to arguments in the closed unit interval. -/
theorem restricted_additive_eq_input (f : ℝ → ℝ)
    (nonneg : ∀ x ∈ Set.Icc (0 : ℝ) 1, 0 ≤ f x)
    (normalized : f 1 = 1)
    (additive : ∀ a b : ℝ, 0 ≤ a → 0 ≤ b → a+b ≤ 1 → f (a+b) = f a + f b)
    (x : ℝ) (hx : x ∈ Set.Icc (0 : ℝ) 1) : f x = x := by
  have complement (z : ℝ) (hz : z ∈ Set.Icc (0 : ℝ) 1) :
      f (1-z) = 1 - f z := by
    have eq := additive z (1-z) hz.1 (sub_nonneg.mpr hz.2) (by linarith)
    rw [show z + (1-z) = 1 by ring, normalized] at eq
    linarith
  have range01 (z : ℝ) (hz : z ∈ Set.Icc (0 : ℝ) 1) :
      f z ∈ Set.Icc (0 : ℝ) 1 := by
    have h := nonneg (1-z) ⟨sub_nonneg.mpr hz.2, by linarith [hz.1]⟩
    rw [complement z hz] at h
    exact ⟨nonneg z hz, by linarith⟩
  have split (y : ℝ) (hy : 0 ≤ y) (half : y ≤ 1 / 2) :
      |f (2*y) - 2*f y| ≤ 0 := by
    have eq := additive y y hy hy (by linarith)
    rw [← two_mul, ← two_mul] at eq
    simp [eq]
  exact sub_eq_zero.mp (abs_eq_zero.mp
    (le_antisymm (equal_split_stability f 0 range01 complement split x hx) (abs_nonneg _)))

end OccupiedVertex.ParityWeights
