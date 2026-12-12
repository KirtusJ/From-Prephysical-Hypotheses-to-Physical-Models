import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/- An invertible finite exponential recurrence is determined equally by a
   future block. The spectral expansion and positivity step are in the note. -/
namespace FiniteVisibility

theorem zero_before (f : ℤ → ℝ) (n : ℕ)
    (back : ∀ k : ℤ, (∀ j : ℕ, j < n → f (k+1+(j:ℤ)) = 0) → f k = 0)
    (window : ∀ j : ℕ, j < n → f (1+(j:ℤ)) = 0) (s : ℕ) :
    f (-(s:ℤ)) = 0 := by
  have block : ∀ a : ℕ, ∀ j : ℕ, j ≤ n → f (-(a:ℤ)+(j:ℤ)) = 0 := by
    intro a
    induction a with
    | zero =>
      intro j hj
      cases j with
      | zero => simpa using back 0 (by simpa using window)
      | succ j =>
        have h := window j (by omega)
        rwa [show -(↑(0 : ℕ) : ℤ) + ↑(j+1) = 1 + (j:ℤ) by omega]
    | succ a ih =>
      intro j hj
      cases j with
      | zero =>
        apply back
        intro j hj
        rw [show -(↑(a+1) : ℤ) + ↑(0 : ℕ) + 1 + ↑j = -(a:ℤ) + ↑j by omega]
        exact ih j (by omega)
      | succ j =>
        rw [show -(↑(a+1) : ℤ) + ↑(j+1) = -(a:ℤ) + ↑j by omega]
        exact ih j (by omega)
  simpa using block s 0 (Nat.zero_le n)

end FiniteVisibility
