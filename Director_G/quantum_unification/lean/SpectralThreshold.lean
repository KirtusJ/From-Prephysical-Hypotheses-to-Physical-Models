import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.PSeries
import Mathlib.Tactic.Positivity

namespace SpectralThreshold

/- A derivative weight D_n = (n!)^σ has ratio n^σ at n ≥ 1.
   The term with n = 0 plays no role in convergence. -/
theorem root (σ : ℝ) (n : ℕ) :
    ((n : ℝ)^σ)^((1:ℝ)/3) = (n:ℝ)^(σ/3) := by
  rw [← Real.rpow_mul (Nat.cast_nonneg n)]
  ring_nf

theorem summability (σ : ℝ) :
    Summable (fun n : ℕ => 1/(((n:ℝ)^σ)^((1:ℝ)/3))) ↔ 3 < σ := by
  simp_rw [root]
  rw [Real.summable_one_div_nat_rpow]
  constructor <;> intro h <;> linarith

theorem boundary :
    ¬ Summable (fun n : ℕ => 1/(((n:ℝ)^(3:ℝ))^((1:ℝ)/3))) := by
  rw [summability]
  norm_num

/- For a scale bump with derivative weight W, the chain rule at order n
   uses W_(2n+j+2), j ≤ n. The exponential losses are kept explicit.
   C is a moderate growth constant; quotients are rescaled to ≥ n. -/
theorem bump {W : ℕ → ℝ}
    (hq : ∀ k, ((k+1:ℕ):ℝ)*W k ≤ W (k+1)) {j n : ℕ} (hj : j ≤ n) :
    (n.factorial:ℝ)*W j ≤ (j.factorial:ℝ)*W n := by
  induction n, hj using Nat.le_induction with
  | base => exact le_rfl
  | succ n _ ih =>
    rw [Nat.factorial_succ, Nat.cast_mul, mul_assoc]
    apply le_trans (mul_le_mul_of_nonneg_left ih (Nat.cast_nonneg _))
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (hq n) (Nat.cast_nonneg _)

theorem weight {W : ℕ → ℝ} (hw : ∀ k, 0 < W k)
    (hq : ∀ k, ((k+1:ℕ):ℝ)*W k ≤ W (k+1)) {C : ℝ} (hc : 1 ≤ C)
    (hg : ∀ u v, W (u+v) ≤ C^(u+v)*W u*W v) {j n : ℕ} (hj : j ≤ n) :
    (n.factorial:ℝ)*W (n+n+j+2) ≤
       (j.factorial:ℝ) * C^(8*n+2) * W 2 * (W n)^3 := by
  have cp := lt_of_lt_of_le (by norm_num : (0:ℝ)<1) hc
  have h1 := mul_le_mul_of_nonneg_left (hg (n+n+j) 2) (Nat.cast_nonneg n.factorial)
  have h3 : W (n+n+j) ≤ C^(n+n+j)*(C^(n+n)*W n*W n)*W j := by
    apply le_trans (hg (n+n) j)
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left
      (hg n n) (by positivity)) (hw j).le
  have h4 := mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left h3
      (show 0 ≤ C^(n+n+j+2) by positivity)) (hw 2).le
  refine le_trans h1 (le_trans (mul_le_mul_of_nonneg_left h4 (Nat.cast_nonneg _)) ?_)
  have lhs :
      (n.factorial:ℝ)*(C^(n+n+j+2)*(C^(n+n+j)*(C^(n+n)*W n*W n)*W j)*W 2) =
      ((n.factorial:ℝ)*W j)*C^(n+n+j+2+(n+n+j)+(n+n))*W 2*(W n)^2 := by
    simp only [pow_add]
    ring
  rw [lhs]
  have hpow := pow_le_pow_right₀ hc (show n+n+j+2+(n+n+j)+(n+n) ≤ 8*n+2 by omega)
  have h5 := mul_le_mul (bump hq hj) hpow (by positivity)
    (mul_nonneg (Nat.cast_nonneg _) (hw n).le)
  apply le_trans (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right h5 (hw 2).le) (sq_nonneg (W n)))
  exact le_of_eq (by ring)

#print axioms root
#print axioms summability
#print axioms boundary
#print axioms bump
#print axioms weight
end SpectralThreshold
