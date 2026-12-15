import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/- Energy above the hidden vacuum. The survival sums count ordered
pairs of centered charges. An endpoint of the even interval occurs
once on the cycle. Each coordinate has 2m possibilities. -/
namespace SpinBudget
open Finset
noncomputable section

def even (m : ℕ) : ℝ :=
  4 * ∑ i ∈ range m, ((2*(m:ℝ))^2 - (2*(i:ℝ)+1)^2)
def odd (m : ℕ) : ℝ :=
  4 * ∑ i ∈ range m, ((2*(m:ℝ))^2 - (2*(i:ℝ))^2) - 2*(2*(m:ℝ))^2

theorem evenSquares (m : ℕ) :
    3 * ∑ i ∈ range m, (2*(i:ℝ))^2 = 2*(m:ℝ)*(m-1)*(2*m-1) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, mul_add,ih]
    push_cast
    ring

theorem oddSquares (m : ℕ) :
    3 * ∑ i ∈ range m, (2*(i:ℝ)+1)^2 = (m:ℝ)*(4*m^2-1) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, mul_add,ih]
    push_cast
    ring

theorem oddTotal (m : ℕ) :
    3 * odd m = 4*(m:ℝ)*(8*m^2-2) := by
  unfold odd
  rw [sum_sub_distrib,sum_const,card_range,nsmul_eq_mul]
  linear_combination -4 * evenSquares m

theorem evenTotal (m : ℕ) :
    3 * even m = 4*(m:ℝ)*(8*m^2+1) := by
  unfold even
  rw [sum_sub_distrib,sum_const,card_range,nsmul_eq_mul]
  linear_combination -4 * oddSquares m

def mean (m : ℕ) (p : ℝ) :=
  (p*even m+(1-p)*odd m)/(2*(m:ℝ))^2

theorem price {m : ℕ} (hm : 0 < m) (p : ℝ) :
    mean m p = (8*(m:ℝ)^2-2)/(3*m)+p/m := by
  unfold mean
  have h : (m:ℝ) ≠ 0 := by positivity
  have e := evenTotal m
  have o := oddTotal m
  have t : even m = 4*(m:ℝ)*(8*m^2+1)/3 := by linarith
  have u : odd m = 4*(m:ℝ)*(8*m^2-2)/3 := by linarith
  rw [t,u]
  field_simp
  ring

theorem sharp {m : ℕ} (hm : 0 < m) {p : ℝ} (hp : 0 ≤ p) :
    mean m 0 ≤ mean m p ∧ (mean m 0 = mean m p ↔ p = 0) := by
  rw [price hm,price hm,zero_div,add_zero]
  have h : (m:ℝ) ≠ 0 := by positivity
  constructor
  · exact le_add_of_nonneg_right (by positivity)
  · simp [eq_comm,div_eq_zero_iff,h]

#print axioms evenSquares
#print axioms oddSquares
#print axioms oddTotal
#print axioms evenTotal
#print axioms price
#print axioms sharp
end
end SpinBudget
