import Mathlib

namespace PortTransfer
open Finset
open scoped InnerProductSpace

variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

theorem visibility {N k : ℕ} (a b p : Fin N → E) (e : Fin k → E)
    (ha : ∀ i, ‖a i‖ = 1) (hb : Orthonormal ℂ b) (he : Orthonormal ℂ e)
    (ip : ∀ i, ⟪b i, a i⟫_ℂ = ⟪p i, a i⟫_ℂ)
    (mass : ∀ i, ‖p i‖^2 = ∑ j, ‖⟪b i, e j⟫_ℂ‖^2) :
    ∑ i, ‖⟪b i, a i⟫_ℂ‖^2 ≤ (k:ℝ) := by
  calc
    _ ≤ ∑ i, ∑ j, ‖⟪b i, e j⟫_ℂ‖^2 := by
      apply sum_le_sum
      intro i _
      rw [ip, ← mass]
      have h := norm_inner_le_norm (𝕜 := ℂ) (p i) (a i)
      rw [ha, mul_one] at h
      exact pow_le_pow_left₀ (norm_nonneg _) h _
    _ = ∑ j, ∑ i, ‖⟪b i, e j⟫_ℂ‖^2 := sum_comm
    _ ≤ ∑ _ : Fin k, (1:ℝ) := by
      apply sum_le_sum
      intro j _
      simpa only [he.norm_eq_one j, one_pow] using
        (hb.sum_inner_products_le (s := univ) (e j))
    _ = _ := by simp

theorem cost {N k : ℕ} (x : Fin N → ℝ) (v : ℝ)
    (low : ∀ i, v^2 ≤ x i) (high : ∑ i, x i ≤ k) : N*v^2 ≤ (k:ℝ) := by
  have h : ∑ _ : Fin N, v^2 ≤ ∑ i, x i :=
    sum_le_sum (fun i _ => low i)
  simpa using h.trans high

theorem orthogonalTimes (U : E ≃ₗᵢ[ℂ] E) (x y : E) (N i j : ℕ)
    (le : i < j) (hi : j ≤ N)
    (blank : ∀ t : ℕ, 0 < t → t ≤ N → ⟪x, (U^t) y⟫_ℂ = 0) :
    ⟪(U^i) x, (U^j) y⟫_ℂ = 0 := by
  have h : (U^j) y = (U^i) ((U^(j-i)) y) := by
    change (U^j) y = (U^i * U^(j-i)) y
    rw [← pow_add, Nat.add_sub_of_le le.le]
  rw [h, (U^i).inner_map_map]
  exact blank (j-i) (by omega) (by omega)

theorem floorCount {N q k : ℕ} (hp : 1 ≤ q) :
    (q-1)*N+k + (N-k) = q*N+(k-N) := by
  rw [Nat.sub_mul]
  have high : N ≤ q*N := by simpa using Nat.mul_le_mul_right N hp
  omega

#print axioms visibility
#print axioms cost
#print axioms orthogonalTimes
#print axioms floorCount
end PortTransfer
