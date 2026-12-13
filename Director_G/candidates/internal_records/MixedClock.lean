import Mathlib

namespace MixedClock
open Finset
open scoped InnerProductSpace

theorem secondMoment {N : ℕ} {E : Type} [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] (x : E) (m : Fin N → E)
    (mass : ∑ i, m i = x)
    (eff : ∀ i, ‖m i‖ ^ 2 ≤ (⟪x, m i⟫_ℂ).re) :
    ∑ i, ‖m i‖ ^ 2 ≤ ‖x‖ ^ 2 := by
  calc
    _ ≤ ∑ i, (⟪x, m i⟫_ℂ).re := sum_le_sum fun i _ => eff i
    _ = _ := by
      rw [← Complex.re_sum, ← inner_sum, mass, inner_self_eq_norm_sq_to_K]
      change ((‖x‖ : ℂ)^2).re = _
      rw [← Complex.ofReal_pow, Complex.ofReal_re]

theorem shiftedBudget {N : ℕ} (w : Fin N → ℝ)
    (u v r : ℝ) (mass : ∑ i, w i ≤ r) :
    (N:ℝ)*v^2*r + 2*v*(u-v)*r + (u-v)^2 * (∑ i, w i)
      ≤ (u^2+((N:ℝ)-1)*v^2)*r := by
  nlinarith only [mul_le_mul_of_nonneg_left mass (sq_nonneg (u-v))]

theorem optimalWeights (n p g : ℝ) (hn : 0 < n) (hg : 0 < g)
    (hp : 1 ≤ (n+1)*p) (hp' : p ≤ 1)
    (h : g^2 = p^2+(1-p)^2/n) :
    let u := p/g
    let v := (1-p)/(n*g)
    0 ≤ v ∧ v ≤ u ∧ u^2+n*v^2 = 1 ∧ u*p+v*(1-p)=g := by
  dsimp
  have a := div_nonneg (sub_nonneg.mpr hp') (mul_pos hn hg).le
  have b : g^2*n = p^2*n+(1-p)^2 := by
    rw [h, add_mul, div_mul_cancel₀ _ hn.ne']
  refine ⟨a, ?_, ?_, ?_⟩
  · rw [← div_div, div_le_div_iff_of_pos_right hg, div_le_iff₀ hn]
    linarith
  · field_simp
    linear_combination -n*g^2*b
  · field_simp
    linear_combination -g*b

theorem lowerEndpoint (n a : ℝ) (hn : 0 < n) :
    let H := a^2+n
    (a^2/H)^2 + (1-a^2/H)^2/n = (a^4+n)/H^2 := by
  dsimp
  have hp : 0 < a^2+n := by positivity
  field_simp
  ring

theorem comparison (n p : ℝ) (hn : 0 < n) (hp : 1 ≤ (n+1)*p) (h : p ≤ 1) :
    p^2+(1-p)^2/n ≤ p := by
  rw [← le_sub_iff_add_le', div_le_iff₀ hn]
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr h)]

#print axioms secondMoment
#print axioms shiftedBudget
#print axioms optimalWeights
#print axioms lowerEndpoint
#print axioms comparison
end MixedClock
