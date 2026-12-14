import SmallReadout
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Positivity

namespace CommonProfile
open Finset SmallReadout Set Topology

variable {A B C : Type} [Fintype A] [Fintype B] [Fintype C]

private theorem zero_of_total {p : A → ℝ} (hp : ∀ a, 0 ≤ p a)
    (h : ∑ a, p a = 0) (a : A) : p a = 0 := by
  apply le_antisymm _ (hp a)
  exact (single_le_sum (s := univ) (f := p) (fun i _ => hp i) (mem_univ a)).trans h.le

omit [Fintype C] in
theorem glue (p : A → C → ℝ) (q : B → C → ℝ)
    (hp : ∀ a c, 0 ≤ p a c) (hq : ∀ b c, 0 ≤ q b c)
    (matchZ : ∀ c, ∑ a, p a c = ∑ b, q b c) :
    ∃ r : A → B → C → ℝ, (∀ a b c, 0 ≤ r a b c) ∧
      (∀ a c, ∑ b, r a b c = p a c) ∧ (∀ b c, ∑ a, r a b c = q b c) := by
  refine ⟨fun a b c => (p a c * q b c)/(∑ i, p i c), ?_,?_,?_⟩
  · intro a b c
    exact div_nonneg (mul_nonneg (hp a c) (hq b c)) (sum_nonneg fun i _ => hp i c)
  · intro a c
    rw [← sum_div, ← mul_sum, ← matchZ c]
    by_cases h : ∑ i, p i c = 0
    · rw [zero_of_total (p := fun i => p i c) (fun i => hp i c) h a, zero_mul,zero_div]
    exact mul_div_cancel_right₀ _ h
  · intro b c
    rw [← sum_div, ← sum_mul, matchZ c]
    by_cases h : ∑ i, q i c = 0
    · rw [zero_of_total (p := fun i => q i c) (fun i => hq i c) h b, mul_zero,zero_div]
    rw [mul_comm]
    exact mul_div_cancel_right₀ _ h

variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]

theorem realize {f : E → Triple} {d : E →L[ℝ] Triple}
    {x y z : E} {s t : ℝ} (neq : s ≠ t)
    (hx : d x = (s,t,1)) (hy : d y = (1,1,0)) (hz : d z = (0,0,1))
    (hd : HasStrictFDerivAt f d 0) (base : f 0 = 0)
    (U : Set E) (nbhd : U ∈ 𝓝 (0 : E)) {M : ℝ} (pos : 0 < M)
    (α : A → ℝ) (β : B → ℝ) (γ : C → ℝ)
    (bound : ∀ a b c, ‖(α a, β b, γ c)‖ ≤ M)
    (p : A → C → ℝ) (q : B → C → ℝ)
    (hp : ∀ a c, 0 ≤ p a c) (hq : ∀ b c, 0 ≤ q b c)
    (matchZ : ∀ c, ∑ a, p a c = ∑ b, q b c)
    (mass : ∑ c, ∑ a, p a c = 1) :
    ∃ r : A → B → C → ℝ, (∀ a b c, 0 ≤ r a b c) ∧
      (∑ c, ∑ a, ∑ b, r a b c = 1) ∧
      (∀ a c, ∑ b, r a b c = p a c) ∧ (∀ b c, ∑ a, r a b c = q b c) ∧
      ∃ ε > 0, ∀ δ : ℝ, 0 < δ → δ < ε →
      ∃ coeff : A → B → C → E, ∀ a b c, coeff a b c ∈ U ∧
        f (coeff a b c) = δ • (α a, β b, γ c) := by
  obtain ⟨r, hr, ra, rb⟩ := glue p q hp hq matchZ
  obtain ⟨ε,he,real⟩ := scaled neq hx hy hz hd base U nbhd pos
  refine ⟨r,hr,by simpa only [ra] using mass,ra,rb,ε,he,?_⟩
  intro δ hδ small
  have h := fun a b c => real δ hδ small _ (bound a b c)
  choose F hf eq using h
  exact ⟨F,fun a b c => ⟨hf a b c,eq a b c⟩⟩

#print axioms glue
#print axioms realize
end CommonProfile
