import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace BankComparison

/-- The two preparation words end in one frame, where two equal children can
be swapped. The left and right transfer equations are operational premises. -/
theorem common_child (k a b left right : ℝ)
    (hl : a = k * left) (hr : b = k * right) (hs : left = right) : a = b := by
  rw [hl, hr, hs]

/-- Dark blanks have already been removed from the three normalization rows.
Equal magnitudes in a given row are related by signed permutations. -/
theorem eight_port_panel (small medium large : ℝ)
    (hc : 4 * medium = 1) (h : 4 * small + 3 * medium = 1)
    (hf : 3 * small + medium + large = 1) :
    small = 1/16 ∧ medium = 1/4 ∧ large = 9/16 := by
  constructor
  · linarith
  constructor <;> linarith

end BankComparison
