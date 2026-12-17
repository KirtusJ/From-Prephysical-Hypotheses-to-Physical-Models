import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.FieldSimp

/- Fixed-horizon measures have finite support. A large atom may cross
   several bands. This proof estimates only the open interval in log
   depth, with a separate strip removed before using a local kernel. -/
namespace OpenBand
noncomputable section

variable {ι : Type} [Fintype ι]

def Z (base : ℝ) (y mass : ι → ℝ) (s : ℝ) : ℝ :=
  base + ∑ i, if y i ≤ s then mass i else 0

def inside (lo hi : ℝ) (y : ι → ℝ) : Finset ι :=
  Finset.univ.filter (fun i => lo < y i ∧ y i < hi)

theorem counted {lo hi : ℝ} (y : ι → ℝ) (i : ι) :
    i ∈ inside lo hi y ↔ lo < y i ∧ y i < hi := by
  simp [inside]

theorem bracket {lo hi : ℝ} {y : ι → ℝ} (ne : (inside lo hi y).Nonempty) :
    ∃ a b, lo < a ∧ a < b ∧ b < hi ∧
          ∀ i, i ∈ inside lo hi y ↔ (a < y i ∧ y i ≤ b) := by
  obtain ⟨i, hi₁, hmin⟩ := Finset.exists_min_image (inside lo hi y) y ne
  obtain ⟨j, hj₁, hmax⟩ := Finset.exists_max_image (inside lo hi y) y ne
  have h := (counted y i).mp hi₁
  have h' := (counted y j).mp hj₁
  have ij := hmin j hj₁
  refine ⟨(lo + y i) / 2, y j, by linarith, by linarith, h'.2, ?_⟩
  intro k
  constructor
  · intro hk
    exact ⟨by linarith [hmin k hk], hmax k hk⟩
  · intro p
    exact (counted y k).mpr ⟨by linarith, by linarith⟩

theorem interval_mass {lo hi low high : ℝ} {base : ℝ} {y m : ι → ℝ}
    (order : low ≤ high)
    (bounds : ∀ s, lo < s → s < hi → low ≤ Z base y m s ∧ Z base y m s ≤ high) :
    ∑ i ∈ inside lo hi y, m i ≤ high - low := by
  rcases (inside lo hi y).eq_empty_or_nonempty with h|h
  · simpa [h] using sub_nonneg.mpr order
  obtain ⟨a, b, ha, hab, hb, eq⟩ := bracket h
  have ht : ∑ i ∈ inside lo hi y, m i = Z base y m b - Z base y m a := by
    simp only [inside, Finset.sum_filter, Z, add_sub_add_left_eq_sub,
      ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    have eql : (lo < y i ∧ y i < hi) ↔ (a < y i ∧ y i ≤ b) :=
      (counted y i).symm.trans (eq i)
    simp only [eql]
    by_cases hi : y i ≤ a
    · simp [hi, le_trans hi hab.le, not_lt.mpr hi]
    · simp [hi, lt_of_not_ge hi]
  rw [ht]
  exact sub_le_sub (bounds b (ha.trans hab) hb).2 (bounds a ha (hab.trans hb)).1

theorem trim {s x lo hi b : ℝ}
    (p : lo + b < s) (q : s < hi - b) (close : |s - x| ≤ b) :
    lo < x ∧ x < hi := by
  exact ⟨by linarith [(abs_le.mp close).2], by linarith [(abs_le.mp close).1]⟩

theorem inverse_width {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    (a + b) * (1 / a - 1 / (a + b)) = b / a := by
  have : 0 < a+b := add_pos ha hb
  field_simp
  ring

theorem budget_at_edge {j z : ℝ} (hj : 0 < j) (hz : 1 / j ≤ z) :
    1 / j ≤ z * (j + 3/2 - 1/2) - 1 := by
  have h : 1 ≤ z * j := (div_le_iff₀ hj).mp hz
  linarith

/-- One entry atom invalidates the estimate if included. -/
theorem jump_example :
    let y : Unit → ℝ := fun _ => 0
    let m : Unit → ℝ := fun _ => 1/3
    (∀ s : ℝ, 0 ≤ s → (1:ℝ)/3 ≤ Z (1/12) y m s ∧ Z (1/12) y m s ≤ 1/2)
    ∧ (∑ i, m i) > 1/2 - 1/3 := by
  dsimp
  constructor
  · intro s hs
    norm_num [Z, hs]
  · norm_num

end

#print axioms counted
#print axioms bracket
#print axioms interval_mass
#print axioms trim
#print axioms inverse_width
#print axioms budget_at_edge
#print axioms jump_example

end OpenBand
