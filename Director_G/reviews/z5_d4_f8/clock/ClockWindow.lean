import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! A pulse on clock state k acts from tick k to k+1. A future read at
k+h includes the effect of the repeat only when k+L+1 ≤ k+h.
The real-sequence lemma propagates an error bound through a backward
recurrence; the spectral construction of that recurrence is in README.md. -/
namespace ClockWindow

theorem pulse_isolation (k L h : ℕ) :
    (k < L ∧ k+h < k+L+1) ↔ max (k+1) h ≤ L := by
  rw [max_le_iff]
  omega

/-- If a block of n consecutive future values bounded by b controls its
predecessor by C*b, a window beginning at zero controls the lag -k.
The lag-zero bound may be free when a tag preserves the launch diagonal. -/
theorem backward_budget (f : ℤ → ℝ) {n : ℕ} (hn : 0<n) {C B : ℝ}
    (hC : 1 ≤ C) (hB : 0 ≤ B)
    (back : ∀ (t : ℤ) (b : ℝ), 0 ≤ b →
      (∀ j : ℕ, j<n → |f (t+1+(j:ℤ))| ≤ b) → |f t| ≤ C*b)
    (read : ∀ j : ℕ, j<n → |f (j:ℤ)| ≤ B) (k : ℕ) :
    |f (-(k:ℤ))| ≤ C^k*B := by
  have hc₀ : 0 ≤ C := le_trans (by norm_num) hC
  have block : ∀ d : ℕ, ∀ j : ℕ, j<n → |f (-(d:ℤ)+(j:ℤ))| ≤ C^d*B := by
    intro d
    induction d with
    | zero => simpa using read
    | succ d ih =>
      have hbudget : 0 ≤ C^d*B := mul_nonneg (pow_nonneg hc₀ _) hB
      have next : C^d*B ≤ C*(C^d*B) := by
        simpa using mul_le_mul_of_nonneg_right hC hbudget
      intro j hj
      cases j with
      | zero =>
        simp only [Nat.cast_zero, add_zero]
        have h := back (-(↑(d+1):ℤ)) (C^d*B) hbudget (by
          intro i hi
          rw [show -(↑(d+1):ℤ)+1+(i:ℤ) = -(d:ℤ)+(i:ℤ) by omega]
          exact ih i hi)
        simpa [pow_succ', mul_assoc] using h
      | succ j =>
        rw [show -(↑(d+1):ℤ)+(↑(j+1):ℤ) = -(d:ℤ)+(j:ℤ) by omega]
        simpa [pow_succ', mul_assoc] using (ih j (by omega)).trans next
  simpa using block k 0 hn

theorem positive_read {f : ℤ → ℝ} {n k : ℕ} (hn : 0<n) {C : ℝ} (hC : 1≤C)
    (back : ∀ (t : ℤ) (b : ℝ), 0 ≤ b →
      (∀ j : ℕ, j<n → |f (t+1+(j:ℤ))| ≤ b) → |f t| ≤ C*b)
    (hz : f 0 = 0) (witness : f (-(k:ℤ)) ≠ 0) :
    ∃ j : ℕ, 0<j ∧ j<n ∧ f (j:ℤ) ≠ 0 := by
  by_contra! hide
  have reads : ∀ j : ℕ, j<n → |f (j:ℤ)| ≤ 0 := by
    intro j hj
    cases j with
    | zero => simp [hz]
    | succ j =>
      rw [hide (j+1) (by omega) hj]
      simp
  have h := backward_budget f hn hC (le_refl 0) back reads k
  simp [witness] at h

end ClockWindow
