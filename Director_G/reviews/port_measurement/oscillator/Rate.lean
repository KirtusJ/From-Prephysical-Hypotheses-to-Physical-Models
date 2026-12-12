import Mathlib
namespace RateCap
open Finset

/- A finite-set dual comparison. Probability normalization is not needed.
Index 0 has compulsory agreement, so its coefficient need not have either sign. -/
theorem term (a b t g q : ℝ) (hg : 0 ≤ g ∧ g ≤ 1)
    (h : g=q ∨ t*a=(1-t)*b ∨ (q=0 ∧ (1-t)*b ≤ t*a) ∨ (q=1 ∧ t*a ≤ (1-t)*b)) :
    t*(a*q) + (1-t)*(b*(1-q)) ≤ t*(a*g) + (1-t)*(b*(1-g)) := by
  rcases h with h|e|⟨h,d⟩|⟨h,d⟩
  · rw [h]
  · nlinarith [congrArg (fun w : ℝ => w*(g-q)) e]
  · rw [h]
    nlinarith [mul_le_mul_of_nonneg_right d hg.1]
  · rw [h]
    nlinarith [mul_le_mul_of_nonneg_right d (sub_nonneg.mpr hg.2)]

theorem threshold {ι : Type} (I : Finset ι) (a b g q : ι → ℝ) (t : ℝ)
    (hg : ∀ i ∈ I, 0 ≤ g i ∧ g i ≤ 1)
    (h : ∀ i ∈ I, g i=q i ∨ t*a i=(1-t)*b i ∨ (q i=0 ∧ (1-t)*b i ≤ t*a i) ∨
        (q i=1 ∧ t*a i ≤ (1-t)*b i)) :
    t*(∑ i ∈ I, a i*q i) + (1-t)*(∑ i ∈ I, b i*(1-q i)) ≤
    t*(∑ i ∈ I, a i*g i) + (1-t)*(∑ i ∈ I, b i*(1-g i)) := by
  simp only [mul_sum, ← sum_add_distrib]
  exact sum_le_sum fun i hi => term _ _ _ _ _ (hg i hi) (h i hi)

theorem minimax (x y e t : ℝ) (ht : 0 ≤ t ∧ t ≤ 1)
    (h : t*e + (1-t)*e ≤ t*x + (1-t)*y) : e ≤ max x y := by
  nlinarith [mul_le_mul_of_nonneg_left (le_max_left x y) ht.1,
    mul_le_mul_of_nonneg_left (le_max_right x y) (sub_nonneg.mpr ht.2)]

theorem reset_balance (a b u v : ℝ) (hp : 0 < a+b) :
    u+a*((v-u)/(a+b)) = v-b*((v-u)/(a+b)) := by
  field_simp
  ring

#print axioms threshold
#print axioms minimax
#print axioms reset_balance
end RateCap
