import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OccupiedVertex.SourceMixtures

open scoped BigOperators

/-- Four times the probabilities in outcome order ++, +−, −+, −−. -/
def nonnegativeTable (x y c : ℝ) : Prop :=
  0 ≤ 1+x+y+c ∧ 0 ≤ 1+x-y-c ∧ 0 ≤ 1-x+y-c ∧ 0 ≤ 1-x-y+c

theorem table_interval (x y c : ℝ) :
    nonnegativeTable x y c ↔ |x+y|-1 ≤ c ∧ c ≤ 1-|x-y| := by
  constructor
  · rintro ⟨pp, pm, mp, mm⟩
    have plus : |x+y| ≤ 1+c := abs_le.mpr ⟨by linarith, by linarith⟩
    have minus : |x-y| ≤ 1-c := abs_le.mpr ⟨by linarith, by linarith⟩
    exact ⟨by linarith, by linarith⟩
  · rintro ⟨lower, upper⟩
    obtain ⟨p, q⟩ := abs_le.mp (show |x+y| ≤ 1+c by linarith)
    obtain ⟨r, s⟩ := abs_le.mp (show |x-y| ≤ 1-c by linarith)
    exact ⟨by linarith, by linarith, by linarith, by linarith⟩

/-- One choice works at every state, even when the intervals are disjoint
across different states. U and V are bounds on the two marginal combinations. -/
def selected (x y V : ℝ) := max (1-V) (|x+y|-1)

theorem selected_bounds (x y U V : ℝ) (hx : |x| ≤ 1) (hy : |y| ≤ 1)
    (plus : |x+y| ≤ U) (minus : |x-y| ≤ V) :
    nonnegativeTable x y (selected x y V) ∧
    selected x y V ∈ Set.Icc (1-V) (max (1-V) (U-1)) := by
  have feasible : |x+y| + |x-y| ≤ 2 := by
    obtain ⟨xlo, xhi⟩ := abs_le.mp hx
    obtain ⟨ylo, yhi⟩ := abs_le.mp hy
    rcases le_total 0 (x+y) with hp | hp <;> rcases le_total 0 (x-y) with hm | hm <;>
      simp only [abs_of_nonneg, abs_of_nonpos, hp, hm] <;> linarith
  constructor
  · apply (table_interval ..).mpr
    exact ⟨le_max_right _ _, max_le (by linarith) (by linarith)⟩
  · exact ⟨le_max_left _ _, max_le_max_left _ (by linarith)⟩

/-- A finite ensemble with arbitrary nonnegative normalized weights preserves
the interval that contains every selected correlation. -/
theorem ensemble_interval {ι : Type*} [Fintype ι] (p c : ι → ℝ) (lo hi : ℝ)
    (prob : ∀ i, 0 ≤ p i) (mass : ∑ i, p i = 1)
    (bounds : ∀ i, c i ∈ Set.Icc lo hi) :
    (∑ i, p i*c i) ∈ Set.Icc lo hi := by
  have lower := Finset.sum_le_sum (s := Finset.univ) fun i _ =>
    mul_le_mul_of_nonneg_left (bounds i).1 (prob i)
  have upper := Finset.sum_le_sum (s := Finset.univ) fun i _ =>
    mul_le_mul_of_nonneg_left (bounds i).2 (prob i)
  rw [← Finset.sum_mul, mass, one_mul] at lower upper
  exact ⟨lower, upper⟩

/-- For fixed marginals, the four probability differences are d,-d,-d,d
where d=(c−k)/4. Their total variation equals half the correlation change. -/
theorem correlation_tv (c k : ℝ) :
    (|(c-k)/4| + |-(c-k)/4| + |-(c-k)/4| + |(c-k)/4|)/2 = |c-k|/2 := by
  simp only [abs_div, abs_neg, abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 4)]
  ring

/-- Upper bound for any two ensemble correlations in the selected interval. -/
theorem selected_diameter (c k U V : ℝ)
    (hc : c ∈ Set.Icc (1-V) (max (1-V) (U-1)))
    (hk : k ∈ Set.Icc (1-V) (max (1-V) (U-1))) :
    |c-k|/2 ≤ max 0 (U+V-2)/2 := by
  have diameter : max (1-V) (U-1) - (1-V) = max 0 (U+V-2) := by
    rcases le_total (1-V) (U-1) with pos | neg
    · rw [max_eq_right pos, max_eq_right (by linarith)]
      ring
    · rw [max_eq_left neg, max_eq_left (by linarith)]
      ring
  have bound : |c-k| ≤ max 0 (U+V-2) := by
    rw [← diameter]
    exact abs_le.mpr ⟨by linarith [hc.1, hk.2], by linarith [hc.2, hk.1]⟩
  linarith

/-- On the two antipodal preparations giving the common mixed state, the
first pair has lower endpoint U−1 and the second pair upper endpoint 1−V.
This bound applies to every choice of their four correlations. -/
theorem antipodal_lower (p q r s U V : ℝ)
    (hp : U-1 ≤ p) (hq : U-1 ≤ q) (hr : r ≤ 1-V) (hs : s ≤ 1-V) :
    max 0 (U+V-2)/2 ≤ |(p+q)/2 - (r+s)/2|/2 := by
  have upper := le_abs_self ((p+q)/2 - (r+s)/2)
  have both := max_le (abs_nonneg ((p+q)/2 - (r+s)/2))
    (show U+V-2 ≤ |(p+q)/2 - (r+s)/2| by linarith)
  linarith


/-- No three trine projections can all be positive. The remaining detector
weight on each hidden state is a valid no-click probability. -/
theorem trine_no_click_nonnegative (a b c : ℝ) (trine : a+b+c = 0) :
    0 ≤ 1 - ((if 0 < a then (1/2 : ℝ) else 0) +
      (if 0 < b then (1/2 : ℝ) else 0) + (if 0 < c then (1/2 : ℝ) else 0)) := by
  by_cases ha : 0 < a <;> by_cases hb : 0 < b <;> by_cases hc : 0 < c <;>
    simp only [ha, hb, hc, if_true, if_false] <;> linarith

/-- With a common yield η, assigning every miss to port zero mixes the quantum
trine score with the constant-port score. The four-preparation lower bound is
then equivalent to η ≤ 3/4. The angular lower bound itself is an input here. -/
theorem trine_uniform_yield (η : ℝ) :
    (2-Real.sqrt 3)/2 ≤ η*((2-Real.sqrt 3)/3) + (1-η)*(2-Real.sqrt 3) ↔
    η ≤ 3/4 := by
  have gap : 0 < 2-Real.sqrt 3 := by
    nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3), Real.sqrt_nonneg 3]
  constructor
  · intro filled
    by_contra! excess
    nlinarith only [filled, mul_pos gap (sub_pos.mpr excess)]
  · intro bound
    nlinarith only [mul_nonneg gap.le (sub_nonneg.mpr bound)]

end OccupiedVertex.SourceMixtures
