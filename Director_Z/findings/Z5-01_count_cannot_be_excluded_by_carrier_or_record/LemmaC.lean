import Mathlib

open Finset

theorem lemmaC {n d : ℕ} (hn : 0 < n) (A : Fin n → Fin n → ℕ)
    (h01 : ∀ i j, A i j ≤ 1)
    (hcol : ∀ j, ∑ i, A i j = d)
    (horth : ∀ j k, j ≠ k → ∑ i, A i j * A i k = 0) : d ≤ 1 := by
  have hz : ∀ i j k, j ≠ k → A i j * A i k = 0 := by
    intro i j k hjk
    have := horth j k hjk
    rw [Finset.sum_eq_zero_iff] at this
    exact this i (Finset.mem_univ i)
  have hrow : ∀ i, ∑ j, A i j ≤ 1 := by
    intro i
    by_cases h : ∃ j, A i j ≠ 0
    · obtain ⟨j, hj⟩ := h
      rw [Finset.sum_eq_single j]
      · exact h01 i j
      · intro k _ hkj
        rcases Nat.mul_eq_zero.mp (hz i j k (Ne.symm hkj)) with h | h
        · exact absurd h hj
        · exact h
      · intro h; exact absurd (Finset.mem_univ j) h
    · push_neg at h
      simp [h]
  have h1 : ∑ j : Fin n, ∑ i, A i j = n * d := by
    simp [hcol]
  have h2 : ∑ i : Fin n, ∑ j, A i j ≤ n := by
    calc _ ≤ ∑ _i : Fin n, 1 := Finset.sum_le_sum (fun i _ => hrow i)
      _ = n := by simp
  rw [Finset.sum_comm] at h1
  have h3 : n * d ≤ n * 1 := by rw [mul_one, ← h1]; exact h2
  exact Nat.le_of_mul_le_mul_left h3 hn

#print axioms lemmaC
