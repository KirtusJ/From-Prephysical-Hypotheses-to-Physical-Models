import Mathlib

namespace ReadClock
open Finset
open scoped InnerProductSpace
variable {E F : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F] {N : ℕ}

-- Pull back the correct-output amplitudes to a measurement on the blank branch.
theorem submeasurement (b : Fin N → E) (hb : Orthonormal ℂ b)
    (L : F →ₗ[ℂ] E) (hL : ∀ x, ‖L x‖ ≤ ‖x‖) (x : F) :
    ∑ i, ‖⟪b i, L x⟫_ℂ‖^2 ≤ ‖x‖^2 :=
  (hb.sum_inner_products_le (s := univ) (L x)).trans
    (pow_le_pow_left₀ (norm_nonneg _) (hL _) _)

theorem bell (x y : E) (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) :
    ‖x+y‖^2 / 4 ≤ (1+‖⟪x,y⟫_ℂ‖)/2 := by
  have u := pow_le_pow_left₀ (norm_nonneg _) hx 2
  have v := pow_le_pow_left₀ (norm_nonneg _) hy 2
  rw [@norm_add_sq ℂ _ _ _ _ x y]
  have h := RCLike.re_le_norm ⟪x,y⟫_ℂ
  linarith

theorem diamondWitness (x y : E) (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1)
    (p err : ℝ) (test : 1 - ‖x+y‖^2/4 ≤ err)
    (timeGuess : ‖⟪x,y⟫_ℂ‖^2 ≤ p) :
    (1-Real.sqrt p)/2 ≤ err := by
  have a := Real.le_sqrt_of_sq_le timeGuess
  linarith [bell x y hx hy]

theorem realize (x : E) (hx : 0 < ‖x‖) :
    let y := (‖x‖ : ℂ)⁻¹ • x
    ‖y‖ = 1 ∧ ⟪x,y⟫_ℂ = (‖x‖ : ℂ) := by
  dsimp
  have hh : (‖x‖ : ℂ) ≠ 0 := by exact_mod_cast hx.ne'
  constructor
  · rw [norm_smul, norm_inv, Complex.norm_real, Real.norm_eq_abs,
        abs_of_pos hx, inv_mul_cancel₀ hx.ne']
  · rw [inner_smul_right, inner_self_eq_norm_sq_to_K]
    change (‖x‖ : ℂ)⁻¹ * (‖x‖ : ℂ)^2 = _
    field_simp
    exact sq _

theorem dephase (v : ℝ) :
    (1+v)/2 + (1-v)/2 = 1 ∧ (1+v)/2 - (1-v)/2 = v := by
  constructor <;> ring

#print axioms submeasurement
#print axioms bell
#print axioms diamondWitness
#print axioms realize
#print axioms dephase
end ReadClock
