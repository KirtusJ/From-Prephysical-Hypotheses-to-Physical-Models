import Mathlib

namespace Tolerance

-- P projects to the bright block, S to the prepared one.
theorem uniformLeak {A : Type} [NormedRing A] [NormedSpace ℝ A] (P S D U V : A)
    (hp : P*D = -P) (hs : D*S = S) (hc : U*V = V*U)
    (bp : ‖P‖ ≤ 1) (bs : ‖S‖ ≤ 1) (bv : ‖V‖ ≤ 1) :
    ‖P*V*S‖ ≤ ‖D-U‖ := by
  have id : P*(D-U)*V*S - P*V*(D-U)*S = -(P*V*S) - P*V*S := by
    rw [mul_sub, mul_sub, hp, sub_mul, sub_mul, sub_mul,
      mul_assoc (P * V) D S, hs, mul_assoc P U V, hc, ← mul_assoc P V U]
    noncomm_ring
  have prod : ∀ (a b : A), ‖a‖ ≤ 1 → ‖a*b‖ ≤ ‖b‖ := by
    intro a b ha
    exact (norm_mul_le a b).trans (mul_le_of_le_one_left (norm_nonneg b) ha)
  have endProd : ∀ (a b : A), ‖b‖ ≤ 1 → ‖a*b‖ ≤ ‖a‖ := by
    intro a b hb
    exact (norm_mul_le a b).trans (mul_le_of_le_one_right (norm_nonneg a) hb)
  have h₁ : ‖P*(D-U)*V*S‖ ≤ ‖D-U‖ := (endProd _ S bs).trans
    ((endProd _ V bv).trans (prod _ _ bp))
  have h₂ : ‖P*V*(D-U)*S‖ ≤ ‖D-U‖ :=
    (endProd _ S bs).trans (prod _ _ ((prod P V bp).trans bv))
  have b := (norm_sub_le (P*(D-U)*V*S) (P*V*(D-U)*S)).trans (add_le_add h₁ h₂)
  rw [id, sub_eq_add_neg, ← neg_add, norm_neg, ← two_smul ℝ, norm_smul] at b
  norm_num at b
  linarith

theorem uniformOccupation {X : Type} [Fintype X] (move : X → Equiv.Perm X)
    (w : X → ℝ) (mass : ∑ x, w x = 1) (region : Finset X) :
    (∑ j, ∑ x ∈ region, w (move x j)) = (region.card : ℝ) := by
  rw [Finset.sum_comm]
  simp only [Equiv.sum_comp, mass, Finset.sum_const, nsmul_eq_mul, mul_one]

theorem floorCost {eps h : ℝ} (s : eps < 1)
    (h0 : 0 ≤ h) (h1 : h ≤ eps) :
    let b := (eps-h)/(1-h)
    0 ≤ b ∧ b ≤ eps ∧ b+(1-b)*h = eps ∧ eps-b ≤ h := by
  dsimp
  have pos : 0 < 1-h := by linarith
  refine ⟨div_nonneg (by linarith) pos.le, ?_, ?_, ?_⟩
  · rw [div_le_iff₀ pos]
    nlinarith
  · field_simp
    ring
  · rw [sub_le_comm, le_div_iff₀ pos]
    nlinarith

theorem discontinuity {q r : ℝ} (hq : 0 < q) :
    (1-r/q) - (1-(r+1)/q) = 1/q ∧
    (1-r/q) - (1-(r+1/2)/q) = 1/(2*q) := by
  constructor
  · field_simp
  · field_simp
    ring

theorem finiteCost {T e d y : ℝ} (he : 0 ≤ e) (hd : 0 ≤ d)
    (ht : 0 ≤ T) (cap : y^2 ≤ (e + T * (e+d))^2)
    (deficit : d ≤ 2*e) :
    y ≤ (1 + 3*T) * e := by
  have bound : y ≤ e + T*(e+d) := by
    exact le_of_sq_le_sq cap (by positivity)
  nlinarith

#print axioms finiteCost
#print axioms uniformLeak
#print axioms uniformOccupation
#print axioms floorCost
#print axioms discontinuity
end Tolerance
