import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-!
The last implication in the power-sum test. The analytic zero decomposition
and the estimate on the remainder are hypotheses supplied separately.
-/
namespace RankReview

theorem pair_test (v b : ℝ) (err : ℕ → ℝ) (K : ℕ)
    (hv : 0 ≤ v) (hb : 1 < b)
    (he : ∀ n ≥ K, -1 < err n ∧ err n < 1) :
    (∀ n ≥ K, 1 < 2 + 2 * (v^n - 1) * b^n + err n ∧
                2 + 2 * (v^n - 1) * b^n + err n < 3) ↔ v = 1 := by
  constructor
  · intro h
    rcases lt_trichotomy v 1 with hl | eq | hg
    · obtain ⟨i, hi⟩ := exists_pow_lt_of_lt_one (show (0:ℝ) < 1/2 by norm_num) hl
      obtain ⟨j, hj⟩ := pow_unbounded_of_one_lt 2 hb
      let n := max K (max i j)
      have hn : K ≤ n := le_max_left _ _
      have hin : i ≤ n := le_trans (le_max_left i j) (le_max_right _ _)
      have hjn : j ≤ n := le_trans (le_max_right i j) (le_max_right _ _)
      have hva := (pow_le_pow_of_le_one hv hl.le hin).trans_lt hi
      have hba := hj.trans_le (pow_le_pow_right₀ hb.le hjn)
      have hmul := mul_le_mul_of_nonneg_right
        (show 2 * (v^n - 1) ≤ -1 by linarith only [hva]) (show 0 ≤ b^n by linarith only [hba])
      linarith only [hmul,hba,(h n hn).1,(he n hn).2]
    · exact eq
    · obtain ⟨i, hi⟩ := pow_unbounded_of_one_lt 2 hg
      let n := max K i
      have hn : K ≤ n := le_max_left _ _
      have hva := hi.trans_le (pow_le_pow_right₀ hg.le (show i ≤ n from le_max_right _ _))
      have hmul := le_mul_of_one_le_right (show 0 ≤ 2 * (v^n - 1) by linarith only [hva])
        (one_le_pow₀ hb.le (n:=n))
      linarith only [hmul,hva,(h n hn).2,(he n hn).1]
  · rintro rfl n hn
    simp only [one_pow,sub_self,mul_zero,zero_mul,add_zero]
    constructor <;> linarith only [(he n hn).1,(he n hn).2]

#print axioms pair_test
end RankReview
