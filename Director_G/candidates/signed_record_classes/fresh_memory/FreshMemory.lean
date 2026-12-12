import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Finite weight bounds for an orthogonal sign experiment

In the target eigenbasis an effect has diagonal entries q. A projector of
rank at most D gives 0 ≤ q ≤ 1 and sum q ≤ D, including when the displayed
orthonormal family spans only a subspace. The scalar theorem below takes
these premises explicitly. The sign-law construction concerns a finite
classical mixture with the same conditional event response for each label.
-/

namespace FreshMemory

open Finset

variable {ι : Type*} [Fintype ι]

/-- With D orthonormal support directions, each column of squared overlaps
with the target eigenvectors has sum at most one (Bessel). These D column
bounds imply the total capacity constraint on the diagonal weights. -/
theorem overlap_budget {D : ℕ} (a : ι → Fin D → ℝ)
    (columns : ∀ j, ∑ i, a i j ≤ 1) :
    (∑ i, ∑ j, a i j) ≤ (D : ℝ) := by
  rw [Finset.sum_comm]
  calc
    (∑ j, ∑ i, a i j) ≤ ∑ _j : Fin D, (1 : ℝ) :=
      Finset.sum_le_sum (fun j _ => columns j)
    _ = (D : ℝ) := by simp

/-- At a separating threshold, moving one unit of the capacity outside the
chosen set cannot increase the weighted sum. -/
theorem threshold_mass (T : Finset ι) (w q : ι → ℝ) (c : ℝ) (hc : 0 ≤ c)
    (qin : ∀ i, 0 ≤ q i) (qcap : ∀ i, q i ≤ 1)
    (budget : ∑ i, q i ≤ (T.card : ℝ))
    (high : ∀ i ∈ T, c ≤ w i) (low : ∀ i ∉ T, w i ≤ c) :
    ∑ i, w i * q i ≤ ∑ i ∈ T, w i := by
  classical
  have inside : ∑ i ∈ T, c*(1-q i) ≤ ∑ i ∈ T, (w i - w i*q i) := by
    apply Finset.sum_le_sum
    intro i hi
    have h := mul_le_mul_of_nonneg_right (high i hi) (sub_nonneg.mpr (qcap i))
    calc c*(1-q i) ≤ w i*(1-q i) := h
      _ = w i-w i*q i := by ring
  have outside : ∑ i ∈ Tᶜ, w i*q i ≤ ∑ i ∈ Tᶜ, c*q i := by
    apply Finset.sum_le_sum
    intro i hi
    exact mul_le_mul_of_nonneg_right (low i (Finset.mem_compl.mp hi)) (qin i)
  simp only [← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_const,
    nsmul_eq_mul, mul_one] at inside
  rw [← Finset.mul_sum] at outside
  rw [← T.sum_add_sum_compl q] at budget
  have remaining : c*(∑ i ∈ Tᶜ, q i) ≤ c*((T.card : ℝ)-∑ i ∈ T, q i) :=
    mul_le_mul_of_nonneg_left (by linarith) hc
  rw [← T.sum_add_sum_compl (fun i => w i*q i)]
  linarith

/-- T may be any set of D heaviest labels, with arbitrary ties. Empty and
full sets are allowed. The weights need not sum to one for this inequality. -/
theorem top_mass (T : Finset ι) (w q : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hq : ∀ i, 0 ≤ q i) (hcap : ∀ i, q i ≤ 1)
    (budget : ∑ i, q i ≤ (T.card : ℝ))
    (top : ∀ i ∈ T, ∀ j ∉ T, w j ≤ w i) :
    ∑ i, w i * q i ≤ ∑ i ∈ T, w i := by
  classical
  by_cases existsOutside : (Tᶜ : Finset ι).Nonempty
  · obtain ⟨j, hj, hmax⟩ := Finset.exists_max_image _ w existsOutside
    exact threshold_mass T w q (w j) (hw j) hq hcap budget
      (fun i hi => top i hi j (Finset.mem_compl.mp hj))
      (fun i hi => hmax i (Finset.mem_compl.mpr hi))
  · apply threshold_mass T w q 0 le_rfl hq hcap budget
    · exact fun i _ => hw i
    · exact fun i hi => (existsOutside ⟨i, Finset.mem_compl.mpr hi⟩).elim

/-- For the rank-support test, the rival assigns event probability one.
Its gap from the target is therefore at least the missing target weight. -/
theorem support_event_gap (T : Finset ι) (w q : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hq : ∀ i, 0 ≤ q i) (hcap : ∀ i, q i ≤ 1)
    (budget : ∑ i, q i ≤ (T.card : ℝ))
    (top : ∀ i ∈ T, ∀ j ∉ T, w j ≤ w i) :
    1 - (∑ i ∈ T, w i) ≤ 1 - ∑ i, w i*q i := by
  exact sub_le_sub_left (top_mass T w q hw hq hcap budget top) 1

/-- The retained law keeps the original weights on T and places all deleted
mass on a designated anchor. Taking an anchor in T ensures support within T. -/
noncomputable def retained (T : Finset ι) (w : ι → ℝ) (anchor i : ι) : ℝ := by
  classical
  exact (if i ∈ T then w i else 0) +
    (if i = anchor then 1 - ∑ j ∈ T, w j else 0)

theorem retained_event (T : Finset ι) (w e : ι → ℝ) (anchor : ι) :
    ∑ i, retained T w anchor i * e i =
      (∑ i ∈ T, w i * e i) + (1 - ∑ i ∈ T, w i)*e anchor := by
  classical
  simp [retained, add_mul, ite_mul, Finset.sum_add_distrib, ← Finset.sum_filter]

/-- The omitted mass bounds the difference for every probabilistic event
response, including a complete adaptive transcript conditional on a sign
schedule, provided the same per-label response e is used by the two laws. -/
theorem matching_event_bound (T : Finset ι) (w e : ι → ℝ) (anchor : ι)
    (hw : ∀ i, 0 ≤ w i) (normalized : ∑ i, w i = 1)
    (elo : ∀ i, 0 ≤ e i) (ehi : ∀ i, e i ≤ 1) :
    |(∑ i, w i*e i) - ∑ i, retained T w anchor i*e i| ≤ 1 - ∑ i ∈ T, w i := by
  classical
  have tail : ∑ i ∈ Tᶜ, w i = 1 - ∑ i ∈ T, w i := by
    rw [← T.sum_add_sum_compl w] at normalized
    linarith
  have omitted_nonneg : 0 ≤ 1 - ∑ i ∈ T, w i := by
    rw [← tail]
    exact Finset.sum_nonneg (fun i _ => hw i)
  have lo : 0 ≤ ∑ i ∈ Tᶜ, w i * e i :=
    Finset.sum_nonneg (fun i _ => mul_nonneg (hw i) (elo i))
  have hi : ∑ i ∈ Tᶜ, w i * e i ≤ 1 - ∑ i ∈ T, w i := by
    rw [← tail]
    apply Finset.sum_le_sum
    intro i _
    simpa using mul_le_mul_of_nonneg_left (ehi i) (hw i)
  have anchor_lo := mul_nonneg omitted_nonneg (elo anchor)
  have anchor_hi := mul_le_mul_of_nonneg_left (ehi anchor) omitted_nonneg
  rw [retained_event, ← T.sum_add_sum_compl (fun i => w i*e i)]
  rw [abs_le]
  constructor <;> linarith

/-- The approximating sign law is nonnegative, normalized, and supported on
the chosen T. No positive lower bound on the original mass of T is needed. -/
theorem retained_is_probability (T : Finset ι) (w : ι → ℝ) (anchor : ι)
    (ha : anchor ∈ T) (hw : ∀ i, 0 ≤ w i) (normalized : ∑ i, w i = 1) :
    (∀ i, 0 ≤ retained T w anchor i) ∧ (∑ i, retained T w anchor i) = 1 ∧
      ∀ i ∉ T, retained T w anchor i = 0 := by
  classical
  have tail : 0 ≤ 1 - ∑ i ∈ T, w i := by
    have nonneg : 0 ≤ ∑ i ∈ Tᶜ, w i := Finset.sum_nonneg (fun i _ => hw i)
    rw [← T.sum_add_sum_compl w] at normalized
    linarith
  constructor
  · intro i
    unfold retained
    apply add_nonneg <;> split <;> first | exact hw i | exact tail | exact le_rfl
  constructor
  · have values := retained_event T w (fun _ => 1) anchor
    simpa using values
  · intro i hi
    have ne : i ≠ anchor := fun h => hi (h ▸ ha)
    simp [retained, hi, ne]

/-- The deterministic event "the retained label lies in T" attains the upper
bound whenever these sign labels themselves can be resolved. -/
theorem tight_on_kept (T : Finset ι) (w : ι → ℝ) (anchor : ι)
    (ha : anchor ∈ T) (hw : ∀ i, 0 ≤ w i) (normalized : ∑ i, w i = 1) :
    (∑ i ∈ T, retained T w anchor i) - (∑ i ∈ T, w i) = 1 - ∑ i ∈ T, w i := by
  classical
  obtain ⟨_, total, support⟩ := retained_is_probability T w anchor ha hw normalized
  have outside : (∑ i ∈ Tᶜ, retained T w anchor i) = 0 :=
    Finset.sum_eq_zero (fun i hi => support i (Finset.mem_compl.mp hi))
  rw [← T.sum_add_sum_compl (retained T w anchor), outside, add_zero] at total
  rw [total]

end FreshMemory
