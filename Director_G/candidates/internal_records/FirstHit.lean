import Mathlib

namespace FirstHit
open Real

noncomputable def silent : List ℝ → ℝ
  | [] => 1
  | a :: w => cos a ^ 2 * silent w

noncomputable def retained : List ℝ → ℝ
  | [] => 0
  | a :: w => sin a ^ 2 + cos a ^ 2 * retained w

theorem ledger (w : List ℝ) : silent w + retained w = 1 := by
  induction w with
  | nil => simp [silent, retained]
  | cons a w ih =>
    simp only [silent, retained]
    linear_combination cos a ^ 2 * ih + sin_sq_add_cos_sq a

theorem splitCost {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : a+b ≤ π/2) :
    cos (a+b) ^ 2 ≤ cos a ^ 2 * cos b ^ 2 := by
  have g := cos_nonneg_of_mem_Icc (x := a+b) ⟨by linarith [Real.pi_pos], hs⟩
  have a' := sin_nonneg_of_nonneg_of_le_pi ha (by linarith [Real.pi_pos])
  have b' := sin_nonneg_of_nonneg_of_le_pi hb (by linarith [Real.pi_pos])
  have e : cos (a+b) ≤ cos a * cos b := by
    rw [cos_add]
    exact sub_le_self _ (mul_nonneg a' b')
  rw [← mul_pow]
  exact pow_le_pow_left₀ g e _

theorem reflection (c s a b : ℝ) (h : c^2+s^2=1) :
    c*(c*a+s*b) + s*(s*a-c*b) = a ∧
    s*(c*a+s*b) - c*(s*a-c*b) = b := by
  constructor
  · linear_combination a*h
  · linear_combination b*h

theorem repeated (n : ℕ) (t : ℝ) :
    silent (List.replicate n t) = (cos t ^ 2) ^ n := by
  induction n with
  | zero => simp [silent]
  | succ n ih => simp [List.replicate_succ, silent, ih, pow_succ']

theorem newSlot {age used cap : ℕ} (h : age ≤ used) (h' : used < cap) :
    age < cap ∧ age+1 ≤ cap ∧ (0 < age → age+1 ≠ 1) := by omega

theorem packOne {x y a : ℝ} (ha : 0 ≤ a) (hy : a ≤ y)
    (hxy : y ≤ x) (hs : x+a ≤ π/2) :
    cos (x+a) * cos (y-a) ≤ cos x * cos y := by
  have h : cos x * cos y - cos (x+a) * cos (y-a) =
      sin a * sin (x-y+a) := by
    rw [cos_add, cos_sub, sin_add, sin_sub, cos_sub]
    linear_combination -(cos x * cos y) * sin_sq_add_cos_sq a
  have u := sin_nonneg_of_nonneg_of_le_pi ha (by linarith [Real.pi_pos])
  have v := sin_nonneg_of_nonneg_of_le_pi (x := x-y+a) (by linarith)
    (by linarith [Real.pi_pos])
  exact sub_nonneg.mp (h.symm ▸ (mul_nonneg u v) : 0 ≤ cos x * cos y - cos (x+a) * cos (y-a))

#print axioms packOne
#print axioms ledger
#print axioms splitCost
#print axioms reflection
#print axioms repeated
#print axioms newSlot
end FirstHit
