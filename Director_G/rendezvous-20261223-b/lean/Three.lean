import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/- Check exactly the scalar comparison after the two-mode reduction.
   The Markov dynamics and uniform bounds are separate mathematical arguments. -/
namespace ThreeState

noncomputable def gap (s : ℝ) : ℝ :=
  ((|2-s| + |-1+2*s| + |-1-s|) - 5/8 * (|2+s| + |-1-2*s| + |-1+s|))/2

theorem cell0 (s : ℝ) (lo : 0 ≤ s) (hi : s ≤ 1/2) :
    gap s = 3/4 - 13*s/8 := by
  unfold gap
  rw [abs_of_nonneg (show 0 ≤ 2-s by linarith),
      abs_of_nonpos (show -1+2*s ≤ 0 by linarith),
      abs_of_nonpos (show -1-s ≤ 0 by linarith),
      abs_of_nonneg (show 0 ≤ 2+s by linarith),
      abs_of_nonpos (show -1-2*s ≤ 0 by linarith),
      abs_of_nonpos (show -1+s ≤ 0 by linarith)]
  ring

theorem cell1 (s : ℝ) (lo : 1/2 ≤ s) (hi : s ≤ 1) :
    gap s = -1/4 + 3*s/8 := by
  unfold gap
  rw [abs_of_nonneg (show 0 ≤ 2-s by linarith),
      abs_of_nonneg (show 0 ≤ -1+2*s by linarith),
      abs_of_nonpos (show -1-s ≤ 0 by linarith),
      abs_of_nonneg (show 0 ≤ 2+s by linarith),
      abs_of_nonpos (show -1-2*s ≤ 0 by linarith),
      abs_of_nonpos (show -1+s ≤ 0 by linarith)]
  ring

theorem cell2 (s : ℝ) (lo : 1 ≤ s) (hi : s ≤ 2) :
    gap s = 3/8 - s/4 := by
  unfold gap
  rw [abs_of_nonneg (show 0 ≤ 2-s by linarith),
      abs_of_nonneg (show 0 ≤ -1+2*s by linarith),
      abs_of_nonpos (show -1-s ≤ 0 by linarith),
      abs_of_nonneg (show 0 ≤ 2+s by linarith),
      abs_of_nonpos (show -1-2*s ≤ 0 by linarith),
      abs_of_nonneg (show 0 ≤ -1+s by linarith)]
  ring

theorem cell3 (s : ℝ) (lo : 2 ≤ s) (_hi : s ≤ 4) :
    gap s = 3*s/4 - 13/8 := by
  unfold gap
  rw [abs_of_nonpos (show 2-s ≤ 0 by linarith),
      abs_of_nonneg (show 0 ≤ -1+2*s by linarith),
      abs_of_nonpos (show -1-s ≤ 0 by linarith),
      abs_of_nonneg (show 0 ≤ 2+s by linarith),
      abs_of_nonpos (show -1-2*s ≤ 0 by linarith),
      abs_of_nonneg (show 0 ≤ -1+s by linarith)]
  ring

theorem exactRoots (s : ℝ) (lo : 0 ≤ s) (hi : s ≤ 4) :
    gap s = 0 ↔ s = 6/13 ∨ s = 2/3 ∨ s = 3/2 ∨ s = 13/6 := by
  constructor
  · intro h
    rcases le_total s (1/2) with h₁ | h₁
    · rw [cell0 s lo h₁] at h
      left
      linarith
    right
    rcases le_total s 1 with h₂ | h₂
    · rw [cell1 s h₁ h₂] at h
      left
      linarith
    right
    rcases le_total s 2 with h₃ | h₃
    · rw [cell2 s h₂ h₃] at h
      left
      linarith
    rw [cell3 s h₃ hi] at h
    right
    linarith
  · rintro (rfl | rfl | rfl | rfl) <;> norm_num [gap, abs_eq_max_neg, max_def]

/-- The two opposite small-s margins cannot both exceed the product AB. -/
theorem bottleneck (x c z : ℝ) (hx : 0 < x) (hz : z < 1) :
    min (1-c) ((1+z)*x - (1-c)) < x := by
  have h : (1+z)*x < (1+1)*x := mul_lt_mul_of_pos_right (by linarith) hx
  rcases lt_or_ge (1-c) x with hl | hl
  · exact lt_of_le_of_lt (min_le_left _ _) hl
  · exact lt_of_le_of_lt (min_le_right _ _) (by linarith)

#print axioms ThreeState.bottleneck
#print axioms ThreeState.exactRoots
end ThreeState
