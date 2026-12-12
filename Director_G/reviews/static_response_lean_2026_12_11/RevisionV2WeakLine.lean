import Mathlib

/-!
Exact arithmetic audit of the revised manuscript's Remark 4 weak-line example.
The paper uses gaps (10^-28, 1), amplitudes (10^-13, 1), and zero excited block.
Its finite formula is correct but the stated "exact -100/101" omits a positive
10^-28 term in the numerator. This file is an independent finite calculation;
it does not prove the analytic susceptibility-to-moment bridge.
-/

open scoped BigOperators

noncomputable section

namespace StaticResponse.RevisionV2

def weakGap : Fin 2 → ℝ := ![1 / 10 ^ 28, 1]
def weakWeight : Fin 2 → ℝ := ![1 / 10 ^ 26, 1]

def weakMoment (k : ℕ) : ℝ :=
  ∑ i : Fin 2, weakWeight i / weakGap i ^ k

/-- W₂ is zero for the specified V-system, so the finite floor functional is this. -/
def weakFloorRatio (f : ℝ) : ℝ := -(f * weakMoment 2 / weakMoment 1)

theorem weak_weights_positive (i : Fin 2) : 0 < weakWeight i := by
  fin_cases i <;> norm_num [weakWeight]

theorem weak_gaps_positive (i : Fin 2) : 0 < weakGap i := by
  fin_cases i <;> norm_num [weakGap]

theorem true_floor_certified (i : Fin 2) : (1 / 10 ^ 28 : ℝ) ≤ weakGap i := by
  fin_cases i <;> norm_num [weakGap]

theorem weak_first_moment : weakMoment 1 = 101 := by
  norm_num [weakMoment, weakWeight, weakGap, Fin.sum_univ_two]

theorem weak_second_moment : weakMoment 2 = (10 : ℝ) ^ 30 + 1 := by
  norm_num [weakMoment, weakWeight, weakGap, Fin.sum_univ_two]

theorem true_floor_exact :
    weakFloorRatio (1 / 10 ^ 28) = -((100 + 1 / 10 ^ 28 : ℝ) / 101) := by
  rw [weakFloorRatio, weak_first_moment, weak_second_moment]
  norm_num

theorem true_floor_exact_discrepancy :
    weakFloorRatio (1 / 10 ^ 28) - (-100 / 101) =
      -(1 / (101 * 10 ^ 28) : ℝ) := by
  rw [true_floor_exact]
  norm_num

theorem claimed_exact_value_false : weakFloorRatio (1 / 10 ^ 28) ≠ -100 / 101 := by
  rw [true_floor_exact]
  norm_num

theorem true_floor_bound : -1 < weakFloorRatio (1 / 10 ^ 28) := by
  rw [true_floor_exact]
  norm_num

theorem wrong_floor_exact : weakFloorRatio 1 = -(((10 : ℝ) ^ 30 + 1) / 101) := by
  rw [weakFloorRatio, weak_first_moment, weak_second_moment]
  ring

theorem wrong_floor_violates : weakFloorRatio 1 < -1 := by
  rw [wrong_floor_exact]
  norm_num

theorem wrong_floor_not_certified : ¬ (∀ i : Fin 2, 1 ≤ weakGap i) := by
  intro h
  have hz := h 0
  norm_num [weakGap] at hz

#print axioms weak_weights_positive
#print axioms weak_gaps_positive
#print axioms true_floor_certified
#print axioms weak_first_moment
#print axioms weak_second_moment
#print axioms true_floor_exact
#print axioms true_floor_exact_discrepancy
#print axioms claimed_exact_value_false
#print axioms true_floor_bound
#print axioms wrong_floor_exact
#print axioms wrong_floor_violates
#print axioms wrong_floor_not_certified

end StaticResponse.RevisionV2
