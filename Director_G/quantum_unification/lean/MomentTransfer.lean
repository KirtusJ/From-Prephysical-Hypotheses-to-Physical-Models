import Mathlib.Analysis.SpecialFunctions.ImproperIntegrals
import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A threshold bound costs no epsilon at the exponent s.  The two
sides of the cut are integrated before any estimate in the input
variable.  The application takes p=d-1 and E=1+free energy. -/
namespace MomentTransfer
open MeasureTheory Set
noncomputable section

def cost (s M : ℝ) : ℝ :=
  (∫ x in (0:ℝ)..M, x ^ (s-1)) + M * ∫ x in Ioi M, x ^ (s-2)

theorem smallPart {s M : ℝ} (hs : 0 < s) :
    (∫ x in (0:ℝ)..M, x ^ (s-1)) = M^s/s := by
  rw [integral_rpow (.inl (by linarith)), sub_add_cancel,
    Real.zero_rpow hs.ne', sub_zero]

theorem largePart {s M : ℝ} (hs : s < 1) (hM : 0 < M) :
    M * (∫ x in Ioi M, x ^ (s-2)) = M^s/(1-s) := by
  rw [integral_Ioi_rpow_of_lt (by linarith) hM, show s-2+1=s-1 by ring,
    Real.rpow_sub_one hM.ne' s]
  have h₁ : s-1 ≠ 0 := by linarith
  have h₂ : 1-s ≠ 0 := by linarith
  field_simp
  ring

theorem endpoint {s E : ℝ} (hs : 0 < s) (ht : s < 1) (hE : 0 < E) (p : ℕ) :
    cost s (E^p) = E^((p:ℝ)*s)/(s*(1-s)) := by
  rw [cost, smallPart hs, largePart ht (pow_pos hE p),
    Real.rpow_natCast_mul hE.le]
  have h₂ : 1-s ≠ 0 := by linarith
  field_simp
  ring

-- Finite positive spectral measures. No cutoff on the number
-- of terms in the inequality is needed.
theorem mixture {α : Type*} (t : Finset α) (E w : α → ℝ)
    {s r : ℝ} (hs : 0 < s) (ht : s < 1) (p : ℕ) (h : ↑p*s ≤ r)
    (hw : ∀ j ∈ t, 0 ≤ w j) (he : ∀ j ∈ t, 1 ≤ E j) :
    (∑ j ∈ t, w j * cost s (E j ^ p)) ≤
      (∑ j ∈ t, w j * E j ^ r) / (s*(1-s)) := by
  rw [Finset.sum_div]
  apply Finset.sum_le_sum
  intro j hj
  rw [endpoint hs ht (lt_of_lt_of_le zero_lt_one (he j hj)) p, ← mul_div_assoc]
  exact div_le_div_of_nonneg_right
    (mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_le (he j hj) h) (hw j hj))
    (mul_nonneg hs.le (sub_nonneg.mpr ht.le))

#print axioms smallPart
#print axioms largePart
#print axioms endpoint
#print axioms mixture
end
end MomentTransfer
