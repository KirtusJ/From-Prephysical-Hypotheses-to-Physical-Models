import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.NormNum

/-!
A comparison lemma for positive sampled energies. The hypotheses on the
coefficient sequence are mathematical obligations, not consequences of Lean.
-/
namespace RankReview
variable (r m : ℕ) (W : ℕ → ℝ)

noncomputable def signal (n : ℕ) : ℝ := ((2:ℝ)^r / 2^m)^n * W n

theorem decay_iff (hW : Antitone W) (c : ℝ) (hc : 0 < c)
    (hw : ∀ n, c ≤ W n) : Antitone (signal r m W) ↔ r ≤ m := by
  have two : (1:ℝ) < 2 := by norm_num
  have pm : (0:ℝ) < 2^m := pow_pos (by norm_num) _
  have pr : (0:ℝ) < 2^r := pow_pos (by norm_num) _
  have hq := div_pos pr pm
  constructor
  · intro h
    by_contra hle
    have hbig := (one_lt_div pm).mpr (pow_lt_pow_right₀ two (lt_of_not_ge hle))
    obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt (W 0 / c) hbig
    have hg : W 0 < signal r m W n :=
      lt_of_lt_of_le ((div_lt_iff₀ hc).mp hn)
        (mul_le_mul_of_nonneg_left (hw n) (pow_pos hq n).le)
    have hu := h (Nat.zero_le n)
    have he : signal r m W 0 = W 0 := by simp [signal]
    exact (not_lt_of_ge (hu.trans he.le)) hg
  · intro h i j hij
    have hsmall := (div_le_one pm).mpr (pow_le_pow_right₀ two.le h)
    exact mul_le_mul (pow_le_pow_of_le_one hq.le hsmall hij)
      (hW hij) (hc.le.trans (hw j)) (pow_pos hq i).le

theorem floor_iff (hW : Antitone W) (c : ℝ) (hc : 0 < c)
    (hw : ∀ n, c ≤ W n) :
    (∃ d : ℝ, 0 < d ∧ ∀ n, d ≤ signal r m W n) ↔ m ≤ r := by
  have two : (1:ℝ) < 2 := by norm_num
  have pm : (0:ℝ) < 2^m := pow_pos (by norm_num) _
  have pr : (0:ℝ) < 2^r := pow_pos (by norm_num) _
  have hq := div_pos pr pm
  constructor
  · rintro ⟨d, hd, lo⟩
    by_contra hle
    have hsmall := (div_lt_one pm).mpr (pow_lt_pow_right₀ two (lt_of_not_ge hle))
    have h0 := hc.trans_le (hw 0)
    obtain ⟨n, hn⟩ := exists_pow_lt_of_lt_one (div_pos hd h0) hsmall
    have hg : signal r m W n < d :=
      lt_of_le_of_lt (mul_le_mul_of_nonneg_left (hW (Nat.zero_le n)) (pow_pos hq n).le)
        ((lt_div_iff₀ h0).mp hn)
    exact (not_lt_of_ge (lo n)) hg
  · intro h
    have hbig := (one_le_div pm).mpr (pow_le_pow_right₀ two.le h)
    refine ⟨c, hc, fun n => ?_⟩
    exact (hw n).trans (le_mul_of_one_le_left (hc.le.trans (hw n)) (one_le_pow₀ hbig))

theorem equal_iff (hW : Antitone W) (c : ℝ) (hc : 0 < c)
    (hw : ∀ n, c ≤ W n) :
    (Antitone (signal r m W) ∧ (∃ d : ℝ, 0 < d ∧ ∀ n, d ≤ signal r m W n)) ↔ r = m := by
  rw [decay_iff r m W hW c hc hw, floor_iff r m W hW c hc hw, le_antisymm_iff]

#print axioms decay_iff
#print axioms floor_iff
#print axioms equal_iff
end RankReview
