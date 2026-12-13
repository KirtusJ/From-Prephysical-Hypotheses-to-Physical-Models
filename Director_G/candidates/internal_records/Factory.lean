import Mathlib

namespace Factory
open Finset

variable {E : Type} [AddCommGroup E] [Module ℝ E] {d : ℕ}

def Expands (A : ℕ → E) (r : ℕ) : Prop :=
  ∀ n, ∃ c : Fin r → ℝ, (∑ i, c i) = 1 ∧ A n = ∑ i, c i • A i

theorem fullGrid {A : ℕ → E} (exp : Expands A d)
    (eval : E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (value : ℝ)
    (cal : ∀ i j : Fin d, eval (A i) (A j) = value)
    (n m : ℕ) : eval (A n) (A m) = value := by
  obtain ⟨c,hc,eqc⟩ := exp n
  obtain ⟨b,hb,eqb⟩ := exp m
  have first (i : Fin d) : eval (A i) (A m) = value := by
    rw [eqb, map_sum]
    simp only [map_smul, smul_eq_mul, cal]
    rw [← sum_mul, hb, one_mul]
  rw [eqc, map_sum, LinearMap.sum_apply]
  simp only [map_smul, LinearMap.smul_apply, smul_eq_mul, first]
  rw [← sum_mul, hc, one_mul]

theorem block (h L c p q : ℝ) (hl : 0 < L) (hh : 0 < h)
    (hc : 0 < c) (bad : p*(L*h)^2 ≤ q) (bound : c*q ≤ L*(1-h^2))
    (length : 4*(1-h^2) ≤ c*L*h^2) : p ≤ 1/4 := by
  apply le_of_mul_le_mul_left _ (show 0 < c*(L*h)^2 by positivity)
  nlinarith only [mul_le_mul_of_nonneg_left bad hc.le, bound,
    mul_le_mul_of_nonneg_left length hl.le]

theorem corner (a b x y : ℝ) (ha : a^2+x^2=1) (hb : b^2+y^2=1)
    (h : 1/2 ≤ a*y-x*b) :
    (a*b+x*y)^2 ≤ 3/4 := by
  have id : (a*b+x*y)^2 + (a*y-x*b)^2 = 1 := by
    calc
      _ = (a^2+x^2)*(b^2+y^2) := by ring
      _ = 1 := by rw [ha,hb,one_mul]
  nlinarith [sq_nonneg (a*y-x*b-1/2)]

theorem gapFromCalibration (a b x y : ℝ) (ha : 3/4 ≤ a*y)
    (hb : x*b ≤ 1/4) : 1/2 ≤ a*y-x*b := by linarith

#print axioms fullGrid
#print axioms block
#print axioms corner
#print axioms gapFromCalibration
end Factory
