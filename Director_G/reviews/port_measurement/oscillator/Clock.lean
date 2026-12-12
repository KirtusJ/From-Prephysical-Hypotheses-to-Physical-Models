import Mathlib

/-! Algebraic checks for spin-resolved images. No claims about integrators. -/
namespace SpinFrame
open Finset

theorem pixel (a b c d : ℝ) :
    (a^2+b^2+c^2+d^2)^2 =
    (2*(a*c+b*d))^2 + (2*(a*d-b*c))^2 + (a^2+b^2-(c^2+d^2))^2 := by
  ring

theorem pair (x z s u v t : ℝ) (hs : 0 ≤ s) (ht : 0 ≤ t)
    (h : x^2+z^2 ≤ s^2) (k : u^2+v^2 ≤ t^2) :
    x*u + z*v ≤ s*t := by
  have a := mul_le_mul h k (by positivity) (sq_nonneg s)
  have b : (x*u+z*v)^2 ≤ (s*t)^2 := by
    nlinarith [sq_nonneg (x*v-z*u)]
  nlinarith [mul_nonneg hs ht]

theorem integrated {ι : Type} (F : Finset ι) (x z s : ι → ℝ)
    (h : ∀ i ∈ F, 0 ≤ s i ∧ (x i)^2 + (z i)^2 ≤ (s i)^2) :
    (∑ i ∈ F, |x i|)^2 + (∑ i ∈ F, |z i|)^2 ≤ (∑ i ∈ F, s i)^2 := by
  simp only [pow_two, sum_mul, mul_sum, ← sum_add_distrib]
  refine sum_le_sum fun j hj => sum_le_sum fun i hi => ?_
  exact pair _ _ _ _ _ _ (h i hi).1 (h j hj).1
    (by simpa only [sq_abs] using (h i hi).2)
    (by simpa only [sq_abs] using (h j hj).2)

theorem dephased (a b c d : ℝ) :
    ((a^2+b^2-(c^2+d^2))+(c^2+d^2-(a^2+b^2)))/2 = 0 ∧
    (2*(a*c+b*d)+2*(c*a+d*b))/2 = 2*(a*c+b*d) := by
  constructor <;> ring

theorem two_settings {ι : Type} (F : Finset ι) (w x z a b : ι → ℝ)
    (prob : ∑ i ∈ F, w i = 1)
    (localModel : ∀ i ∈ F, 0 ≤ w i ∧ (x i)^2 + (z i)^2 ≤ 1 ∧
        |a i| ≤ 1 ∧ |b i| ≤ 1) :
    (∑ i ∈ F, w i * a i * x i)^2 + (∑ i ∈ F, w i * b i * z i)^2 ≤ 1 := by
  have bound : ∀ i ∈ F, 0 ≤ w i ∧
      (w i * a i * x i)^2 + (w i * b i * z i)^2 ≤ (w i)^2 := by
    intro i hi
    obtain ⟨hw,h,h₁,h₂⟩ := localModel i hi
    have ha : (a i)^2 ≤ 1 := by nlinarith [sq_abs (a i), abs_nonneg (a i)]
    have hb : (b i)^2 ≤ 1 := by nlinarith [sq_abs (b i), abs_nonneg (b i)]
    refine ⟨hw, ?_⟩
    simp only [mul_pow, mul_assoc, ← mul_add]
    apply mul_le_of_le_one_right (sq_nonneg _)
    nlinarith [mul_le_mul_of_nonneg_right ha (sq_nonneg (x i)),
      mul_le_mul_of_nonneg_right hb (sq_nonneg (z i))]
  have aux (f : ι → ℝ) : (∑ i ∈ F, f i)^2 ≤ (∑ i ∈ F, |f i|)^2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) (abs_sum_le_sum_abs _ _) 2
  have bnd := integrated F (fun i => w i * a i * x i) (fun i => w i * b i * z i) w bound
  rw [prob, one_pow] at bnd
  exact le_trans (add_le_add (aux _) (aux _)) bnd

#print axioms two_settings
#print axioms pixel
#print axioms integrated
#print axioms dephased
end SpinFrame
